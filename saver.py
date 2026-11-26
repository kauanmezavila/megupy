import json
import uuid

from pathlib import Path
from datetime import datetime

def save(data, origin="", home=Path.home(), save_uuid=None,):
    if save_uuid is None:
        save_uuid = uuid.uuid4()

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    save_dir = Path(home, "registers",*origin.replace("http://", "").replace("https://", "").split("/"))
    save_dir.mkdir(parents=True, exist_ok=True)

    with open(Path(save_dir, f"{save_uuid}<{timestamp}>.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)