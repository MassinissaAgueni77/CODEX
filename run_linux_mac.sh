#!/bin/sh
docker build -t codex .
if [ "$(uname)" = "Darwin" ]; then
  xhost + 127.0.0.1
  docker run -it --rm -e DISPLAY=host.docker.internal:0 codex
else
  xhost +local:docker
  docker run -it --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix codex
fi
