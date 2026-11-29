import json
import logging
from pathlib import Path
from urllib.parse import urlparse

import requests
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger

from .comparer import compare, get_files, print_compared
from .reader import load_request
from .resolver import walk
from .saver import save
from .notify import send_change_notification


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_JOBS_FILE = BASE_DIR / "jobs.json"
HOME = Path.home() / ".MeguPy"
LOGGER = logging.getLogger(__name__)

WEEKDAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


def _positive_integer(value, field, job_name):
    try:
        result = int(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"Job '{job_name}': {field} must be an integer") from error
    if result <= 0:
        raise ValueError(f"Job '{job_name}': {field} must be greater than zero")
    return result


def _make_trigger(time_spec, job_name):
    if not isinstance(time_spec, str):
        raise ValueError(f"Job '{job_name}': time must be a string")

    parts = time_spec.split(":")
    kind = parts[0]

    if kind in {"seconds", "minutes", "hours"}:
        if len(parts) != 2:
            raise ValueError(f"Job '{job_name}': expected {kind}:<positive integer>")
        value = _positive_integer(parts[1], kind, job_name)
        return IntervalTrigger(**{kind: value})

    if kind == "time":
        if len(parts) != 3:
            raise ValueError(f"Job '{job_name}': expected time:HH:MM")
        try:
            hour, minute = int(parts[1]), int(parts[2])
        except ValueError as error:
            raise ValueError(f"Job '{job_name}': time must use time:HH:MM") from error
        if not 0 <= hour <= 23 or not 0 <= minute <= 59:
            raise ValueError(f"Job '{job_name}': hour must be 0-23 and minute 0-59")
        return CronTrigger(hour=hour, minute=minute)

    if kind == "day":
        if len(parts) != 2:
            raise ValueError(f"Job '{job_name}': expected day:<1-31>")
        day = _positive_integer(parts[1], "day", job_name)
        if day > 31:
            raise ValueError(f"Job '{job_name}': day must be between 1 and 31")
        return CronTrigger(day=day)

    if kind == "week":
        if len(parts) != 2:
            raise ValueError(f"Job '{job_name}': expected week:<1-7>")
        weekday = _positive_integer(parts[1], "weekday", job_name)
        if weekday > 7:
            raise ValueError(f"Job '{job_name}': weekday must be between 1 (Mon) and 7 (Sun)")
        return CronTrigger(day_of_week=WEEKDAYS[weekday - 1])

    raise ValueError(f"Job '{job_name}': unsupported time kind '{kind}'")


def load_jobs(file_path):
    path = Path(file_path).expanduser().resolve()
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid jobs JSON in {path}: {error}") from error

    if not isinstance(data, dict):
        raise ValueError("Jobs configuration must be a JSON object")
    jobs = data.get("jobs")
    if not isinstance(jobs, dict):
        raise ValueError("Jobs configuration must contain a 'jobs' object")
    if not jobs:
        raise ValueError("Jobs configuration contains no jobs")

    parsed_jobs = {}
    for name, config in jobs.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each job must have a non-empty string name")
        if not isinstance(config, dict):
            raise ValueError(f"Job '{name}' must be a JSON object")

        url = config.get("url")
        if not isinstance(url, str) or urlparse(url).scheme not in {"http", "https"} or not urlparse(url).netloc:
            raise ValueError(f"Job '{name}': url must be an absolute HTTP or HTTPS URL")

        structure = config.get("structure")
        if not isinstance(structure, str) or not structure.strip():
            raise ValueError(f"Job '{name}': structure must be a file path")
        structure_path = Path(structure).expanduser()
        if not structure_path.is_absolute():
            structure_path = path.parent / structure_path
        structure_path = structure_path.resolve()
        if not structure_path.is_file():
            raise ValueError(f"Job '{name}': structure file does not exist: {structure_path}")
        try:
            request_config = load_request(structure_path)
        except (OSError, ValueError, TypeError, AttributeError) as error:
            raise ValueError(f"Job '{name}': could not read structure file {structure_path}: {error}") from error
        if not isinstance(request_config["headers"], dict) or not isinstance(request_config["params"], dict):
            raise ValueError(f"Job '{name}': structure headers and params must be JSON objects")

        if "time" not in config:
            raise ValueError(f"Job '{name}': missing required field 'time'")

        parsed_jobs[name] = {
            "name": name,
            "url": url,
            "structure": str(structure_path),
            "request_config": request_config,
            "trigger": _make_trigger(config["time"], name),
        }

    return parsed_jobs


def execute_job(job):
    try:
        response = requests.get(job["url"], **job["request_config"])
        response.raise_for_status()
        data = response.json()
        latest_register = get_files(job["url"], HOME, closest=True)[0]
        new_register = save(walk(data), job["url"], HOME)
        if latest_register.is_file():
            excluded, added, modified = compare(new_register, latest_register)
            print_compared(excluded, added, modified, url=job["url"])

            if excluded or added or modified:
                LOGGER.warning(
                    "Job '%s' detected API structure changes for %s "
                    "(removed: %d, added: %d, modified: %d)",
                    job["name"],
                    job["url"],
                    len(excluded),
                    len(added),
                    len(modified),
                )
                try:
                    send_change_notification(
                        job["name"], job["url"], excluded, added, modified
                    )
                except Exception:
                    LOGGER.exception(
                        "Could not send change notification for job '%s'",
                        job["name"],
                    )

        LOGGER.info("Job '%s' registered a response from %s", job["name"], job["url"])
        return True
    except Exception:
        LOGGER.exception("Job '%s' failed for %s", job.get("name", "<unknown>"), job.get("url", "<unknown>"))
        return False


def register_jobs(scheduler, jobs):
    for name, job in jobs.items():
        scheduler.add_job(
            execute_job,
            job["trigger"],
            args=[job],
            id=name,
            name=name,
            replace_existing=True,
        )


def run_scheduler(config_file=DEFAULT_JOBS_FILE):
    jobs = load_jobs(config_file)
    scheduler = BlockingScheduler()
    register_jobs(scheduler, jobs)
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        LOGGER.info("Stopping MeguPy scheduler")
    finally:
        if scheduler.running:
            scheduler.shutdown(wait=True)
