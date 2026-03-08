#!/bin/bash
# Build Vector Store Script

echo "Building Vector Store for RAG..."

# Default values
DATA_DIR="./data_source/generative_ai"
PERSIST_DIR="./vectorstore"
VECTOR_STORE="chroma"
EMBEDDING_MODEL="sentence-transformers/all-MiniLM-L6-v2"
DEVICE="cuda"

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --data-dir)
      DATA_DIR="$2"
      shift 2
      ;;
    --persist-dir)
      PERSIST_DIR="$2"
      shift 2
      ;;
    --vector-store)
      VECTOR_STORE="$2"
      shift 2
      ;;
    --device)
      DEVICE="$2"
      shift 2
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Check if data directory exists
if [ ! -d "$DATA_DIR" ]; then
  echo "Error: Data directory not found: $DATA_DIR"
  exit 1
fi

# Check if PDFs exist
PDF_COUNT=$(find "$DATA_DIR" -name "*.pdf" | wc -l)
if [ $PDF_COUNT -eq 0 ]; then
  echo "No PDF files found in $DATA_DIR"
  echo "Run the download script first:"
  echo "  cd data_source/generative_ai && python download.py"
  exit 1
fi

echo "Found $PDF_COUNT PDF files"
echo "Data directory: $DATA_DIR"
echo "Persist directory: $PERSIST_DIR"
echo "Vector store: $VECTOR_STORE"
echo "Device: $DEVICE"
echo ""

# Run the build script
python -m src.rag.offline_rag \
  --data-dir "$DATA_DIR" \
  --persist-dir "$PERSIST_DIR" \
  --vector-store "$VECTOR_STORE" \
  --embedding-model "$EMBEDDING_MODEL" \
  --device "$DEVICE"

if [ $? -eq 0 ]; then
  echo ""
  echo "✓ Vector store built successfully!"
  echo "You can now run queries with:"
  echo "  python -m src.rag.main --persist-dir $PERSIST_DIR"
else
  echo ""
  echo "✗ Failed to build vector store"
  exit 1
fi
