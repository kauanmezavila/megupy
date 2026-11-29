import json
import uuid

from pathlib import Path
from datetime import datetime


def save(
    data,
    origin="",
    home=Path.home(),
    save_uuid=None,
):
    if save_uuid is None:
        save_uuid = uuid.uuid4()

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    save_dir = Path(
        home,
        "registers",
        *origin.replace("http://", "").replace("https://", "").split("/"),
    )
    save_dir.mkdir(parents=True, exist_ok=True)

    saved_file = Path(save_dir, f"{save_uuid}<{timestamp}>.json")
    with open(saved_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    return saved_file
