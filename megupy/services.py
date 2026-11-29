import os
import platform
import plistlib
import shutil
import subprocess
import sys

from pathlib import Path

from .colors import *

APP_NAME = "MeguPy Cron Wizard"
SERVICE_NAME = "megupy-cron-job"

BASE_DIR = Path(__file__).resolve().parent
RUNNER_FILE = BASE_DIR / "service_runner.py"

LOG_DIR = BASE_DIR / "logs"


def run(command, check=True):
    print(f"\n{DIM}$ {"".join(command)}{RESET}")
    return subprocess.run(command, check=check, text=True)


def ensure_app(jobs_file):
    if not RUNNER_FILE.is_file():
        raise FileNotFoundError(f"MeguPy service runner not found: {RUNNER_FILE}")
    jobs_file = Path(jobs_file).expanduser().resolve(strict=True)
    if not jobs_file.is_file():
        raise FileNotFoundError(f"Jobs configuration not found: {jobs_file}")

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    return jobs_file


def get_os():
    return platform.system()


# LINUX


def linux_service_path():
    return Path.home() / ".config/systemd/user" / f"{SERVICE_NAME}.service"


def linux_install(jobs_file):
    print(f"\n{GREEN}Starting to install {SERVICE_NAME} on Linux{RESET}")

    jobs_file = ensure_app(jobs_file)
    python = Path(sys.executable).resolve(strict=True)
    RUNNER_FILE.resolve(strict=True)

    service_dir = linux_service_path().parent
    service_dir.mkdir(parents=True, exist_ok=True)

    def quote(value):
        return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'

    content = f"""[Unit]
Description={APP_NAME}
After=network.target

[Service]
Type=simple
WorkingDirectory={BASE_DIR}
ExecStart={quote(python)} -m megupy.service_runner --config {quote(jobs_file)}
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
"""

    linux_service_path().write_text(content, encoding="utf-8")

    run(["systemctl", "--user", "daemon-reload"])
    run(["systemctl", "--user", "enable", "--now", SERVICE_NAME])

    print(f"\n{GREEN}{SERVICE_NAME}:Linux installed and started.{RESET}")


def linux_start():
    print(f"\n{GREEN}Restarting {SERVICE_NAME}{RESET} {DIM}(Make sure you installed it first){RESET}")
    run(["systemctl", "--user", "start", SERVICE_NAME])


def linux_stop():
    print(f"\n{RED}Stopping {SERVICE_NAME}{RESET}")
    run(["systemctl", "--user", "stop", SERVICE_NAME])


def linux_status():
    print(f"\n{GREEN}{BOLD}{SERVICE_NAME}{WHITE} status{RESET}")
    run(["systemctl", "--user", "status", SERVICE_NAME], check=False)


def linux_uninstall():
    print(f"\n{RED}Unistalling {SERVICE_NAME}{RESET}")
    run(["systemctl", "--user", "disable", "--now", SERVICE_NAME], check=False)

    linux_service_path().unlink(missing_ok=True)

    run(["systemctl", "--user", "daemon-reload"])
    print(f"{GREEN}Linux {SERVICE_NAME} removed.{RESET}")


# WINDOWS


def get_nssm():
    return shutil.which("nssm")


def windows_install(jobs_file):
    print(f"\n{GREEN}Starting to install {SERVICE_NAME} on Windows{RESET}")

    jobs_file = ensure_app(jobs_file)

    nssm = get_nssm()

    if not nssm:
        raise RuntimeError(
            "NSSM not found. Install it and add nssm.exe to PATH: " "https://nssm.cc/"
        )

    # Register service
    run(
        [
            nssm,
            "install",
            SERVICE_NAME,
            sys.executable,
            "-m",
            "megupy.service_runner",
            "--config",
            str(jobs_file),
        ]
    )

    run([nssm, "set", SERVICE_NAME, "AppDirectory", str(BASE_DIR)])
    run([nssm, "set", SERVICE_NAME, "Start", "SERVICE_AUTO_START"])
    run([nssm, "set", SERVICE_NAME, "AppStdout", str(LOG_DIR / "stdout.log")])
    run([nssm, "set", SERVICE_NAME, "AppStderr", str(LOG_DIR / "stderr.log")])

    run([nssm, "start", SERVICE_NAME])

    print(f"\n{GREEN}{SERVICE_NAME}:Windows installed and started.{RESET}")


def windows_start():
    print(f"\n{GREEN}Restarting {SERVICE_NAME}{RESET} {DIM}(Make sure you installed it first){RESET}")
    run([get_nssm(), "start", SERVICE_NAME])


def windows_stop():
    print(f"\n{RED}Stopping {SERVICE_NAME}{RESET}")
    run([get_nssm(), "stop", SERVICE_NAME])


def windows_status():
    print(f"\n{GREEN}{BOLD}{SERVICE_NAME}{WHITE} status{RESET}")
    run([get_nssm(), "status", SERVICE_NAME], check=False)


def windows_uninstall():
    print(f"\n{RED}Unistalling {SERVICE_NAME}{RESET}")
    nssm = get_nssm()

    run([nssm, "stop", SERVICE_NAME], check=False)
    run([nssm, "remove", SERVICE_NAME, "confirm"])

    print(f"{GREEN}Windows {SERVICE_NAME} removed.{RESET}")


# MACOS


def mac_service_path():
    return Path.home() / "Library/LaunchAgents" / f"com.kml.{SERVICE_NAME}.plist"


def mac_domain():
    return f"gui/{os.getuid()}"


def mac_install(jobs_file):
    print(f"\n{GREEN}Starting to install {SERVICE_NAME} on MacOS{RESET}")

    jobs_file = ensure_app(jobs_file)

    service_dir = mac_service_path().parent
    service_dir.mkdir(parents=True, exist_ok=True)

    config = {
        "Label": f"com.kml.{SERVICE_NAME}",
        "ProgramArguments": [
            sys.executable,
            "-m",
            "megupy.service_runner",
            "--config",
            str(jobs_file),
        ],
        "WorkingDirectory": str(BASE_DIR),
        "RunAtLoad": True,
        "KeepAlive": True,
        "StandardOutPath": str(LOG_DIR / "stdout.log"),
        "StandardErrorPath": str(LOG_DIR / "stderr.log"),
    }

    with mac_service_path().open("wb") as file:
        plistlib.dump(config, file)

    run(["launchctl", "bootstrap", mac_domain(), str(mac_service_path())])

    print(f"\n{GREEN}{SERVICE_NAME}:MacOS installed and started.{RESET}")


def mac_start():
    print(f"\n{GREEN}Restarting {SERVICE_NAME}{RESET} {DIM}(Make sure you installed it first){RESET}")
    run(["launchctl", "bootstrap", mac_domain(), str(mac_service_path())])


def mac_stop():
    print(f"\n{RED}Stopping {SERVICE_NAME}{RESET}")
    run(["launchctl", "bootout", f"{mac_domain()}/com.kml.{SERVICE_NAME}"])


def mac_status():
    print(f"\n{GREEN}{BOLD}{SERVICE_NAME}{WHITE} status{RESET}")
    run(["launchctl", "print", f"{mac_domain()}/com.kml.{SERVICE_NAME}"], check=False)


def mac_uninstall():
    print(f"\n{RED}Unistalling {SERVICE_NAME}{RESET}")
    mac_stop_safely()
    mac_service_path().unlink(missing_ok=True)

    print(f"{GREEN}MacOS {SERVICE_NAME} removed.{RESET}")


def mac_stop_safely():
    print(f"\n{RED}Stopping {SERVICE_NAME}{RESET}")
    run(["launchctl", "bootout", f"{mac_domain()}/com.kml.{SERVICE_NAME}"], check=False)


# SERVICE CONTROLLER

OPERATIONS = {
    "Linux": {
        "install": linux_install,
        "start": linux_start,
        "stop": linux_stop,
        "status": linux_status,
        "uninstall": linux_uninstall,
    },
    "Windows": {
        "install": windows_install,
        "start": windows_start,
        "stop": windows_stop,
        "status": windows_status,
        "uninstall": windows_uninstall,
    },
    "Darwin": {
        "install": mac_install,
        "start": mac_start,
        "stop": mac_stop,
        "status": mac_status,
        "uninstall": mac_uninstall,
    },
}


def manage(action, jobs_file=None):
    os_name = get_os()

    print(f"\n- OS: {GREEN}{os_name}{RESET}")
    if os_name not in OPERATIONS:
        raise OSError(f"Unsupported OS: {os_name}")

    if action not in OPERATIONS[os_name]:
        raise ValueError(f"Invalid service action: {action}")

    operation = OPERATIONS[os_name][action]

    if action == "install":
        if jobs_file is None:
            raise ValueError("A jobs JSON file is required to install the service")
        operation(Path(jobs_file).expanduser().resolve())
    else:
        operation()
