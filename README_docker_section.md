## Running with Docker (optional)

CODEX has a Tkinter graphical interface, so the container needs access to an X server.

**Build the image**

```bash
docker build -t codex .
```

**Windows** – install VcXsrv, start XLaunch with "Disable access control" enabled, then:

```bash
docker run -it --rm -e DISPLAY=host.docker.internal:0.0 codex
```

**Linux**

```bash
xhost +local:docker
docker run -it --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix codex
```

**macOS** – install XQuartz, allow network clients, then:

```bash
xhost + 127.0.0.1
docker run -it --rm -e DISPLAY=host.docker.internal:0 codex
```

Without Docker, the application still runs with `python main.py`.
