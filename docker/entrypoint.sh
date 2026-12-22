#!/usr/bin/env bash
# 仮想ディスプレイ(Xvfb) → ウィンドウマネージャ → VNC → noVNC を起動してから、渡されたコマンドを実行する
set -e

RESOLUTION="${RESOLUTION:-1600x900x24}"

Xvfb "${DISPLAY}" -screen 0 "${RESOLUTION}" >/tmp/xvfb.log 2>&1 &
# Xvfb の起動待ち
for _ in $(seq 1 50); do
  [ -e "/tmp/.X11-unix/X${DISPLAY#:}" ] && break
  sleep 0.1
done

openbox >/tmp/openbox.log 2>&1 &
x11vnc -display "${DISPLAY}" -forever -shared -nopw -rfbport 5900 -quiet >/tmp/x11vnc.log 2>&1 &
websockify --web /usr/share/novnc 6080 localhost:5900 >/tmp/novnc.log 2>&1 &

source /opt/ros/jazzy/setup.bash
exec "$@"
