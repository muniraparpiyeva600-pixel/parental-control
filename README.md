# Parental Control

A consent-based local-network screen-sharing prototype.

## Windows PC agent
1. Install Python 3.11+ on Windows.
2. Open Command Prompt in `windows-agent`.
3. Run `py -m pip install -r requirements.txt`.
4. Run `py agent.py`.
5. Note the LAN IP address and one-time access code printed in the visible console.
6. Type `SHARE` at the PC to approve screen sharing. Keep the console visible.
7. Press Ctrl+C to stop sharing.

A Windows executable can be built locally by running `windows-agent/build-exe.bat`. The GitHub Actions workflow also builds a Windows EXE artifact.

## Android viewer
Install the latest APK from the successful **Build Android APK** workflow artifact. Join the same trusted Wi-Fi network as the PC. Enter the PC IP address and one-time access code, then tap **Ulanish**.

## Safety and limitations
- Sharing does not start until someone physically approves it by typing `SHARE` on the PC.
- The PC console stays visible; Ctrl+C stops the server.
- The access code changes each time the agent starts.
- This prototype uses plain HTTP on a local network. Use only a trusted private Wi-Fi network. Do not expose port 8765 to the internet or configure router port forwarding.
- No camera capture, hidden monitoring, remote control, or unattended internet access is included.
