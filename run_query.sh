#!/bin/bash
# Run RAG Query Script

PERSIST_DIR="./vectorstore"
LLM_MODEL="meta-llama/Llama-3.2-3B-Instruct"
EMBEDDING_MODEL="sentence-transformers/all-MiniLM-L6-v2"
DEVICE="cuda"

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --persist-dir)
      PERSIST_DIR="$2"
      shift 2
      ;;
    --llm-model)
      LLM_MODEL="$2"
      shift 2
      ;;
    --device)
      DEVICE="$2"
      shift 2
      ;;
    --question)
      QUESTION="$2"
      shift 2
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Check if vector store exists
if [ ! -d "$PERSIST_DIR" ]; then
  echo "Error: Vector store not found at $PERSIST_DIR"
  echo "Build it first with: ./build_vectorstore.sh"
  exit 1
fi

echo "Starting RAG Query Engine..."
echo "Persist directory: $PERSIST_DIR"
echo "LLM model: $LLM_MODEL"
echo "Device: $DEVICE"
echo ""

if [ -n "$QUESTION" ]; then
  # Single question mode
  python -m src.rag.main \
    --persist-dir "$PERSIST_DIR" \
    --llm-model "$LLM_MODEL" \
    --embedding-model "$EMBEDDING_MODEL" \
    --device "$DEVICE" \
    --question "$QUESTION"
else
  # Interactive mode
  python -m src.rag.main \
    --persist-dir "$PERSIST_DIR" \
    --llm-model "$LLM_MODEL" \
    --embedding-model "$EMBEDDING_MODEL" \
    --device "$DEVICE"
fi
