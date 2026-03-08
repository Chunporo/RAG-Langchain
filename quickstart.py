"""
Quick Start Tutorial for RAG LangChain
"""

def print_tutorial():
    """Print a quick start tutorial."""
    tutorial = """
    ╔══════════════════════════════════════════════════════════════════════════╗
    ║                   RAG LangChain Quick Start Tutorial                     ║
    ╚══════════════════════════════════════════════════════════════════════════╝
    
    Follow these steps to get started with the RAG system:
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Step 1: Download Research Papers                                         │
    └──────────────────────────────────────────────────────────────────────────┘
    
    Run this command to download AI research papers:
    
        cd data_source/generative_ai
        python download.py
        cd ../..
    
    This will download 18 foundational AI/ML papers including:
    - Attention Is All You Need (Transformer)
    - BERT, GPT-3, GPT-4
    - Llama 2, RAG paper, and more
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Step 2: Build Vector Store                                               │
    └──────────────────────────────────────────────────────────────────────────┘
    
    Process the papers and create a searchable vector store:
    
        python -m src.rag.offline_rag
    
    Or use the convenience script:
    
        ./build_vectorstore.sh
    
    This will:
    - Load all PDF files
    - Split them into chunks
    - Create embeddings
    - Store in ChromaDB (default) or FAISS
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Step 3: Query the System                                                 │
    └──────────────────────────────────────────────────────────────────────────┘
    
    Interactive mode (recommended for exploration):
    
        python -m src.rag.main
    
    Or:
    
        ./run_query.sh
    
    Single question mode:
    
        python -m src.rag.main --question "What is the transformer architecture?"
    
    Or:
    
        ./run_query.sh --question "Explain the attention mechanism"
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Step 4: Run the API Server (Optional)                                    │
    └──────────────────────────────────────────────────────────────────────────┘
    
    Start the FastAPI server:
    
        python -m src.app
    
    Or:
    
        ./start_server.sh
    
    Then visit: http://localhost:8000/docs
    
    Test the API:
    
        curl -X POST http://localhost:8000/query \\
          -H "Content-Type: application/json" \\
          -d '{"question": "What is BERT?"}'
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Example Questions to Try                                                 │
    └──────────────────────────────────────────────────────────────────────────┘
    
    - What is the transformer architecture?
    - Explain the attention mechanism
    - How does BERT differ from GPT?
    - What is retrieval-augmented generation?
    - Describe the chain-of-thought prompting technique
    - What are the key innovations in Llama 2?
    - How do diffusion models work?
    - What is LoRA and why is it useful?
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Advanced Options                                                          │
    └──────────────────────────────────────────────────────────────────────────┘
    
    Use FAISS instead of ChromaDB:
    
        python -m src.rag.offline_rag --vector-store faiss
    
    Use a different embedding model:
    
        python -m src.rag.offline_rag \\
          --embedding-model BAAI/bge-base-en-v1.5
    
    Adjust chunk size for better results:
    
        python -m src.rag.offline_rag \\
          --chunk-size 1500 \\
          --chunk-overlap 300
    
    Retrieve more documents per query:
    
        python -m src.rag.main --retrieval-k 8
    
    Use CPU instead of GPU:
    
        python -m src.rag.main --device cpu
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Troubleshooting                                                           │
    └──────────────────────────────────────────────────────────────────────────┘
    
    CUDA Out of Memory:
    - Use --device cpu
    - Reduce --max-new-tokens
    - Use a smaller model: meta-llama/Llama-3.2-1B-Instruct
    
    ModuleNotFoundError:
    - Make sure you're in the project root directory
    - Activate your virtual environment
    
    HuggingFace Token Error:
    - Create .env file: cp .env.example .env
    - Get token from: https://huggingface.co/settings/tokens
    - Add to .env: HF_TOKEN=your_token_here
    
    ┌──────────────────────────────────────────────────────────────────────────┐
    │ Need Help?                                                                │
    └──────────────────────────────────────────────────────────────────────────┘
    
    - Read the README.md for detailed documentation
    - Check the API docs at /docs endpoint
    - Review the code in src/ for implementation details
    
    Happy querying! 🚀
    """
    
    print(tutorial)


if __name__ == "__main__":
    print_tutorial()
