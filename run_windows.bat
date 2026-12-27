@echo off
docker build -t codex .
docker run -it --rm -e DISPLAY=host.docker.internal:0.0 codex
pause
