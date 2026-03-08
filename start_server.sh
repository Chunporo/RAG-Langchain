#!/bin/bash
# Start FastAPI Server Script

HOST="0.0.0.0"
PORT="8000"
RELOAD=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --host)
      HOST="$2"
      shift 2
      ;;
    --port)
      PORT="$2"
      shift 2
      ;;
    --reload)
      RELOAD="--reload"
      shift
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

echo "Starting FastAPI Server..."
echo "Host: $HOST"
echo "Port: $PORT"
echo ""
echo "API Documentation: http://localhost:$PORT/docs"
echo ""

python -m src.app --host "$HOST" --port "$PORT" $RELOAD
