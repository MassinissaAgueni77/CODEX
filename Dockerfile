FROM python:3.12-slim

# Tk library and fonts required by the Tkinter interface
RUN apt-get update && apt-get install -y --no-install-recommends \
    libtk8.6 fontconfig fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .

ENV PYTHONPATH=/app
CMD ["python", "main.py"]
