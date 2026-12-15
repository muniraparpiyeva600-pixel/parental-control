import secrets
import socket
import sys
import threading
import time
from flask import Flask, Response, abort, request
import mss
from PIL import Image
import io

app = Flask(__name__)
TOKEN = secrets.token_urlsafe(18)
APPROVED = threading.Event()
STOP = threading.Event()

def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()

def authorized():
    supplied = request.args.get("token", "")
    return secrets.compare_digest(supplied, TOKEN)

@app.get("/health")
def health():
    if not authorized():
        abort(401)
    return {"status": "ready" if APPROVED.is_set() else "waiting_for_local_consent"}

@app.get("/viewer")
def viewer():
    if not authorized():
        abort(401)
    if not APPROVED.is_set():
        return "Screen sharing is not approved on the PC.", 403
    return """<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>PC Screen</title><style>body{margin:0;background:#111;color:white;font:16px sans-serif;text-align:center}
    img{width:100%;height:auto}p{padding:12px}</style></head>
    <body><p>LIVE SCREEN — sharing is active on the PC</p>
    <img src="/stream?token=""" + TOKEN + """"></body></html>"""

@app.get("/stream")
def stream():
    if not authorized():
        abort(401)
    if not APPROVED.is_set():
        abort(403)

    def frames():
        with mss.mss() as capture:
            monitor = capture.monitors[1]
            while APPROVED.is_set() and not STOP.is_set():
                shot = capture.grab(monitor)
                image = Image.frombytes("RGB", shot.size, shot.rgb)
                image.thumbnail((1600, 1000))
                output = io.BytesIO()
                image.save(output, format="JPEG", quality=65)
                yield (b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" +
                       output.getvalue() + b"\r\n")
                time.sleep(0.25)
    return Response(frames(), mimetype="multipart/x-mixed-replace; boundary=frame")

def main():
    ip = local_ip()
    print("\nParental Control — Windows screen sharing")
    print("LAN address:", ip)
    print("One-time access code:", TOKEN)
    print("\nKeep this window visible while sharing.")
    print("Only share on a trusted Wi-Fi network.")
    answer = input("\nType SHARE to approve screen sharing on THIS PC: ").strip()
    if answer != "SHARE":
        print("Not approved. Exiting.")
        return
    APPROVED.set()
    print("\nSCREEN SHARING ACTIVE. Type Ctrl+C here to stop.")
    try:
        app.run(host="0.0.0.0", port=8765, threaded=True, use_reloader=False)
    finally:
        APPROVED.clear()
        STOP.set()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        APPROVED.clear()
        STOP.set()
        print("\nScreen sharing stopped.")
