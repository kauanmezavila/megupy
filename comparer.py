import json
import re

from pathlib import Path
from datetime import datetime

from Packages.colors import *

def get_files(origin="", home=Path.home()):
    save_dir = Path(
        home,
        "registers",
        *origin.replace("http://", "").replace("https://", "").split("/")
    )

    files = list(save_dir.rglob("*.json"))

    if not files:
        return Path(""), Path("")

    def get_date(file):
        timestamp = file.stem.split("<")[1].rstrip(">")
        return datetime.strptime(timestamp, "%Y-%m-%d_%H-%M-%S")

    latest_file = max(files, key=get_date)
    oldest_file = min(files, key=get_date)

    return latest_file, oldest_file

def compare(latest, oldest):
    data_latest_raw = json.load(open(latest))
    data_oldest_raw = json.load(open(oldest))

    data_latest = []
    data_oldest = []

    for item in data_oldest_raw:
        sub_item = item.split("&%!=!%&")
        for itens in sub_item:
            data_oldest.append(itens)

    for item in data_latest_raw:
        sub_item = item.split("&%!=!%&")
        for itens in sub_item:
            data_latest.append(itens)

    excluded = []
    modified = []
    added = []

    # For excludeds
    for item in data_oldest[::2]:
        if item not in data_latest[::2]:
            excluded.append([item, data_oldest[data_oldest.index(item) + 1].split(":")[0].strip()])

    for item in data_latest[::2]:
        if item not in data_oldest[::2]:
            added.append([item, data_latest[data_latest.index(item) + 1].split(":")[0].strip()])

    # For modifieds
    for i, item in enumerate(data_oldest[::2]):
        if item in data_latest[::2]:
            after_oldest = data_oldest[(i * 2) + 1].strip()
            data_latest_indx = data_latest.index(item)
            after_latest = data_latest[data_latest_indx + 1].strip()

            if after_oldest != after_latest:
                modified.append([item.strip(), after_oldest.split(":")[0], after_latest.split(":")[0]])


    return excluded, added, modified

def print_compared(excluded, added, modified):
    if excluded:
        for line in excluded:
            print(f"{BRIGHT_RED}-{RESET} {re.sub(r'\[\d+\]', "", line[0].strip())} {resolve_type(line[1])}")
    if added:
        for line in added:
            print("")
            print(f"{BRIGHT_GREEN}+{RESET} {re.sub(r'\[\d+\]', "", line[0].strip())} {resolve_type(line[1])}")
    if modified:
        for line in modified:
            print("")
            print(f"{BRIGHT_YELLOW}~{RESET} {re.sub(r'\[\d+\]', "", line[0])}: {resolve_type(line[1])} -> {resolve_type(line[2])}")

    if not excluded and not added and not modified:
        print("")
        print(f"{BRIGHT_GREEN}Nothing new on the API structure.{RESET}")