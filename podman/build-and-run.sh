#!/bin/bash

set -e

IMAGE_NAME="container-tech-decision-lab"
CONTAINER_NAME="container-tech-decision-api-podman"

echo "Building image with Podman..."
podman build -t $IMAGE_NAME -f docker/Dockerfile .

echo "Removing old container if it exists..."
podman rm -f $CONTAINER_NAME 2>/dev/null || true

echo "Running container with Podman..."
podman run -d \
  --name $CONTAINER_NAME \
  -p 8000:8000 \
  --read-only \
  --tmpfs /tmp \
  --security-opt no-new-privileges \
  --memory 256m \
  --cpus 0.5 \
  $IMAGE_NAME

echo "Container started."
echo "Open: http://127.0.0.1:8000"
echo "Health: http://127.0.0.1:8000/health"