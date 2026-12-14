import json
import platform
import socket
from datetime import datetime, timezone
from pathlib import Path


STATUS_FILE = Path(__file__).with_name("status.json")


def create_status():
    status = {
        "ok": True,
        "message": "PC Agent ishga tushdi",
        "computer": socket.gethostname(),
        "system": platform.system(),
        "system_version": platform.version(),
        "started_at": datetime.now(timezone.utc).isoformat(),
    }

    STATUS_FILE.write_text(
        json.dumps(status, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    return status


if __name__ == "__main__":
    result = create_status()

    print("PC Agent ishga tushdi.")
    print(json.dumps(result, indent=2, ensure_ascii=False))
