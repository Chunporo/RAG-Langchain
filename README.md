# RAG LangChain Project

A complete Retrieval-Augmented Generation (RAG) system built with LangChain, featuring document processing, vector storage, and question answering capabilities.

## Features

- 📄 **Document Processing**: Load and process PDFs, Markdown, and text files
- 🔍 **Vector Search**: Support for ChromaDB and FAISS vector stores
- 🤖 **LLM Integration**: Quantized Llama models with 4-bit precision
- 🔗 **RAG Pipeline**: Complete retrieval-augmented generation workflow
- 🚀 **FastAPI Server**: REST API for easy integration
- 💬 **Interactive Mode**: Command-line interface for Q&A

## Project Structure

```
RAG_LangChain/
├── data_source/
│   └── generative_ai/          # PDF documents storage
│       └── download.py          # Script to download research papers
├── src/
│   ├── base/
│   │   ├── llm_model.py        # LLM model loading
│   │   └── embedding_model.py   # Embedding model loading
│   ├── rag/
│   │   ├── file_loader.py      # Document loading and chunking
│   │   ├── vectorstore.py      # Vector store management
│   │   ├── offline_rag.py      # Build vector store from documents
│   │   ├── main.py             # RAG query engine
│   │   └── utils.py            # Utility functions
│   └── app.py                   # FastAPI application
├── requirements.txt             # Python dependencies
├── config.py                    # Configuration settings
└── .env.example                 # Environment variables template

```

## Installation

### 1. Clone the repository

```bash
cd /home/aoi/Projects/RAG_LangChain
```

### 2. Create virtual environment

```bash
uv venv
source .venv/bin/activate  # On Linux/Mac
# or
.venv\Scripts\activate  # On Windows
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Configure environment

```bash
cp .env.example .env
# Edit .env and add your HuggingFace token if using gated models
```

## Usage

### Step 1: Download Documents

Download research papers to the data source:

```bash
cd data_source/generative_ai
python download.py
cd ../..
```

### Step 2: Build Vector Store

Process documents and create a vector store:

```bash
# Using ChromaDB (default)
python -m src.rag.offline_rag \
    --data-dir ./data_source/generative_ai \
    --persist-dir ./vectorstore \
    --vector-store chroma \
    --embedding-model sentence-transformers/all-MiniLM-L6-v2

# Or using FAISS
python -m src.rag.offline_rag \
    --vector-store faiss
```

### Step 3: Query the RAG System

#### Interactive Mode

```bash
python -m src.rag.main \
    --persist-dir ./vectorstore \
    --llm-model meta-llama/Llama-3.2-3B-Instruct
```

#### Single Question

```bash
python -m src.rag.main \
    --persist-dir ./vectorstore \
    --question "What is the transformer architecture?"
```

### Step 4: Run FastAPI Server

```bash
# Start the server
python -m src.app --host 0.0.0.0 --port 8000

# Or with auto-reload for development
python -m src.app --reload
```

Access the API documentation at: `http://localhost:8000/docs`

## API Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

### Query (with generation)
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is attention mechanism?", "retrieval_k": 4}'
```

### Retrieve (without generation)
```bash
curl -X POST http://localhost:8000/retrieve \
  -H "Content-Type: application/json" \
  -d '{"question": "What is BERT?", "retrieval_k": 3}'
```

### Initialize/Reinitialize Engine
```bash
curl -X POST http://localhost:8000/initialize \
  -H "Content-Type: application/json" \
  -d '{
    "persist_directory": "./vectorstore",
    "embedding_model_name": "sentence-transformers/all-MiniLM-L6-v2",
    "llm_model_name": "meta-llama/Llama-3.2-3B-Instruct",
    "retrieval_k": 5
  }'
```

## Configuration

### Command Line Arguments

#### offline_rag.py
- `--data-dir`: Directory containing documents
- `--persist-dir`: Directory to save vector store
- `--vector-store`: Type of vector store (chroma/faiss)
- `--embedding-model`: Embedding model name
- `--chunk-size`: Size of text chunks
- `--chunk-overlap`: Overlap between chunks
- `--device`: Device (cuda/cpu)

#### main.py
- `--persist-dir`: Vector store directory
- `--llm-model`: LLM model name
- `--embedding-model`: Embedding model name
- `--retrieval-k`: Number of documents to retrieve
- `--max-new-tokens`: Maximum tokens to generate
- `--question`: Single question (omit for interactive mode)

### Environment Variables

See `.env.example` for all available environment variables.

## Models

### Embedding Models
- `sentence-transformers/all-MiniLM-L6-v2` (fast, 384 dim)
- `sentence-transformers/all-mpnet-base-v2` (best quality, 768 dim)
- `BAAI/bge-small-en-v1.5` (good balance, 384 dim)
- `BAAI/bge-base-en-v1.5` (better quality, 768 dim)

### LLM Models
- `meta-llama/Llama-3.2-3B-Instruct` (default, requires HF token)
- `meta-llama/Llama-3.2-1B-Instruct` (smaller, faster)
- Other HuggingFace causal LM models

## Requirements

- Python 3.8+
- CUDA-capable GPU (recommended)
- 8GB+ GPU memory for Llama-3.2-3B
- HuggingFace account and token (for gated models)

## Tips

1. **Memory Management**: Use smaller models or CPU if GPU memory is limited
2. **Performance**: FAISS is faster for large datasets, ChromaDB is easier to use
3. **Chunk Size**: Adjust based on your documents (1000-1500 works well for research papers)
4. **Retrieval K**: Start with 4-5 documents, adjust based on answer quality

## Troubleshooting

### CUDA Out of Memory
- Use a smaller model (Llama-3.2-1B)
- Reduce `max_new_tokens`
- Use CPU instead: `--device cpu`

### Slow Generation
- Reduce `max_new_tokens`
- Use a smaller model
- Adjust chunk size to reduce context length

### Empty Results
- Check if vector store was built correctly
- Try increasing `retrieval_k`
- Verify documents were loaded properly

## License

MIT License

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.
