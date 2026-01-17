import json
import os
from datetime import datetime

def save_locally(data, base_path):
    now = datetime.utcnow()
    path = os.path.join(
        base_path,
        f"year={now.year}",
        f"month={now.month:02}",
        f"day={now.day:02}",
        f"hour={now.hour:02}"
    )

    os.makedirs(path, exist_ok=True)

    file_path = os.path.join(path, "data.json")
    with open(file_path, "w") as f:
        json.dump(data, f)

    return file_path
