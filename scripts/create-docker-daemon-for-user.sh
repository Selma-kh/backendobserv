#!/bin/bash

set -e

# === CONFIGURATION ===
USERNAME=$(whoami)
CONTEXT_NAME="docker-$USERNAME"
SOCKET_PATH="/var/run/docker-$USERNAME.sock"

# Check if the Docker context already exists
if docker context inspect "$CONTEXT_NAME" &>/dev/null; then
  echo "Docker context '$CONTEXT_NAME' already exists for user '$USERNAME'."
  echo "Use it with: docker context use $CONTEXT_NAME"
  exit 1
fi

# Check if the custom socket is already in use
if [[ -S "$SOCKET_PATH" ]]; then
  echo "Socket '$SOCKET_PATH' already exists. A Docker daemon might already be running."
  echo "Aborting to prevent conflicts."
  exit 1
fi

# Set Docker daemon paths
DATA_ROOT="/var/lib/docker-data-$USERNAME"
EXEC_ROOT="/var/run/docker-runtime-metadata-$USERNAME"
PIDFILE="/var/run/docker-$USERNAME.pid"
SERVICE_NAME="docker@$USERNAME"

echo "Setting up Docker daemon for user: $USERNAME"

# === Step 1: Create data directory ===
echo "1- Creating data directory at $DATA_ROOT"
sudo mkdir -p "$DATA_ROOT"

# === Step 2: Reload systemd ===
echo "2- Reloading systemd..."
sudo systemctl daemon-reload

# === Step 3: Start the Docker instance ===
echo "3- Starting Docker service: $SERVICE_NAME"
sudo systemctl start "$SERVICE_NAME"

# === Step 4: Create Docker context ===
echo "4- Creating Docker context: $CONTEXT_NAME"
docker context create "$CONTEXT_NAME" \
  --description "Docker daemon for user $USERNAME" \
  --docker "host=unix://$SOCKET_PATH"

# === Step 5: Switch to Docker context ===
echo "5- Switching to Docker context: $CONTEXT_NAME"
docker context use "$CONTEXT_NAME"

echo "-- Done --"
