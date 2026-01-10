#!/bin/bash

set -e

# === Validate argument ===
if [[ -z "$1" ]]; then
  echo "Usage: $0 <username>"
  exit 1
fi

USERNAME="$1"
CONTEXT_NAME="docker-$USERNAME"
SERVICE_NAME="docker@$USERNAME"
SOCKET_PATH="/var/run/docker-$USERNAME.sock"
PIDFILE="/var/run/docker-$USERNAME.pid"
DATA_ROOT="/var/lib/docker-data-$USERNAME"
EXEC_ROOT="/var/run/docker-runtime-metadata-$USERNAME"

echo "Cleaning up Docker instance for user: $USERNAME"

# === Step 1: Stop and disable systemd service ===
if systemctl list-units --full -all | grep -q "$SERVICE_NAME"; then
  echo "1- Stopping and disabling $SERVICE_NAME"
  sudo systemctl stop "$SERVICE_NAME" || true
  sudo systemctl disable "$SERVICE_NAME" || true
else
  echo "1- Service $SERVICE_NAME not found, skipping stop/disable"
fi

# === Step 2: Remove Docker context ===
if docker context inspect "$CONTEXT_NAME" &>/dev/null; then
  echo "2- Removing Docker context: $CONTEXT_NAME"
  docker context rm -f "$CONTEXT_NAME"
else
  echo "2- Docker context $CONTEXT_NAME does not exist, skipping"
fi

# === Step 3: Remove socket, pidfile, and directories ===
echo "3- Removing runtime files and directories..."
sudo rm -f "$SOCKET_PATH" "$PIDFILE"
sudo rm -rf "$DATA_ROOT" "$EXEC_ROOT"

echo "-- Cleanup completed for user: $USERNAME --"
