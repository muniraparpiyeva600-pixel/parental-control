import json
import platform
import socket
from datetime import datetime, timezone
from pathlib import Path


STATUS_FILE = Path(__file__).with_name("status.json")


def get_status():
    return {
        "ok": True,
        "app": "Parental Control",
        "computer": socket.gethostname(),
        "system": platform.system(),
        "system_version": platform.version(),
        "started_at": datetime.now(timezone.utc).isoformat(),
    }


def save_status(status):
    STATUS_FILE.write_text(
        json.dumps(status, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


if __name__ == "__main__":
    status = get_status()
    save_status(status)

    print(json.dumps(status, indent=2, ensure_ascii=False))
    print("PC Agent ishga tushdi.")
