"""
FastAPI Application for RAG System
"""

import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uvicorn

from src.rag.main import load_rag_engine

# Initialize FastAPI app
app = FastAPI(
	title="RAG LangChain API",
	description="Retrieval-Augmented Generation API for document question answering",
	version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)

# Global RAG engine instance
rag_engine = None


# Pydantic models
class QueryRequest(BaseModel):
	"""Request model for queries."""
	question: str = Field(..., description="Question to ask", min_length=1)
	retrieval_k: Optional[int] = Field(None, description="Number of documents to retrieve", ge=1, le=20)


class DocumentMetadata(BaseModel):
	"""Document metadata model."""
	source: str
	page: Optional[int] = None


class SourceDocument(BaseModel):
	"""Source document model."""
	content: str
	metadata: Dict[str, Any]


class QueryResponse(BaseModel):
	"""Response model for queries."""
	question: str
	answer: str
	source_documents: List[SourceDocument]


class HealthResponse(BaseModel):
	"""Health check response."""
	status: str
	rag_engine_loaded: bool


class ConfigRequest(BaseModel):
	"""Configuration request model."""
	persist_directory: str = Field(default="./vectorstore", description="Vector store directory")
	embedding_model_name: str = Field(default="sentence-transformers/all-MiniLM-L6-v2", description="Embedding model")
	llm_model_name: str = Field(default="meta-llama/Llama-3.2-3B-Instruct", description="LLM model")
	vector_store_type: str = Field(default="chroma", description="Vector store type")
	collection_name: str = Field(default="rag_documents", description="Collection name")
	retrieval_k: int = Field(default=4, description="Default number of documents to retrieve", ge=1, le=20)
	max_new_tokens: int = Field(default=2048, description="Maximum tokens to generate", ge=128, le=4096)
	device: str = Field(default="cuda", description="Device (cuda or cpu)")


@app.on_event("startup")
async def startup_event():
	"""Load RAG engine on startup."""
	global rag_engine
    
	# Get configuration from environment or use defaults
	persist_dir = os.getenv("PERSIST_DIRECTORY", "./vectorstore")
	embedding_model = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
	llm_model = os.getenv("LLM_MODEL", "meta-llama/Llama-3.2-3B-Instruct")
	vector_store_type = os.getenv("VECTOR_STORE_TYPE", "chroma")
	collection_name = os.getenv("COLLECTION_NAME", "rag_documents")
	retrieval_k = int(os.getenv("RETRIEVAL_K", "4"))
	max_new_tokens = int(os.getenv("MAX_NEW_TOKENS", "2048"))
	device = os.getenv("DEVICE", "cuda")
    
	try:
		print("Initializing RAG engine...")
		rag_engine = load_rag_engine(
			persist_directory=persist_dir,
			embedding_model_name=embedding_model,
			llm_model_name=llm_model,
			vector_store_type=vector_store_type,
			collection_name=collection_name,
			retrieval_k=retrieval_k,
			max_new_tokens=max_new_tokens,
			device=device
		)
		print("RAG engine initialized successfully!")
	except Exception as e:
		print(f"Warning: Failed to initialize RAG engine: {e}")
		print("RAG engine can be initialized later via /initialize endpoint")


@app.get("/", response_model=Dict[str, str])
async def root():
	"""Root endpoint."""
	return {
		"message": "RAG LangChain API",
		"version": "1.0.0",
		"docs": "/docs"
	}


@app.get("/health", response_model=HealthResponse)
async def health():
	"""Health check endpoint."""
	return HealthResponse(
		status="healthy",
		rag_engine_loaded=rag_engine is not None
	)


@app.post("/initialize", response_model=Dict[str, str])
async def initialize_engine(config: ConfigRequest):
	"""Initialize or reinitialize the RAG engine."""
	global rag_engine
    
	try:
		rag_engine = load_rag_engine(
			persist_directory=config.persist_directory,
			embedding_model_name=config.embedding_model_name,
			llm_model_name=config.llm_model_name,
			vector_store_type=config.vector_store_type,
			collection_name=config.collection_name,
			retrieval_k=config.retrieval_k,
			max_new_tokens=config.max_new_tokens,
			device=config.device
		)
		return {"status": "success", "message": "RAG engine initialized successfully"}
	except Exception as e:
		raise HTTPException(status_code=500, detail=f"Failed to initialize RAG engine: {str(e)}")


@app.post("/query", response_model=QueryResponse)
async def query(request: QueryRequest):
	"""Query the RAG system."""
	if rag_engine is None:
		raise HTTPException(
			status_code=503,
			detail="RAG engine not initialized. Please initialize it first via /initialize endpoint."
		)
    
	try:
		# Override retrieval_k if specified
		if request.retrieval_k:
			original_k = rag_engine.retrieval_k
			rag_engine.retrieval_k = request.retrieval_k
			result = rag_engine.query(request.question, verbose=False)
			rag_engine.retrieval_k = original_k
		else:
			result = rag_engine.query(request.question, verbose=False)
        
		# Format response
		source_docs = [
			SourceDocument(
				content=doc.page_content,
				metadata=doc.metadata
			)
			for doc in result["source_documents"]
		]
        
		return QueryResponse(
			question=result["question"],
			answer=result["answer"],
			source_documents=source_docs
		)
	except Exception as e:
		raise HTTPException(status_code=500, detail=f"Query failed: {str(e)}")


@app.post("/retrieve", response_model=List[SourceDocument])
async def retrieve_documents(request: QueryRequest):
	"""Retrieve relevant documents without generation."""
	if rag_engine is None:
		raise HTTPException(
			status_code=503,
			detail="RAG engine not initialized. Please initialize it first via /initialize endpoint."
		)
    
	try:
		k = request.retrieval_k or rag_engine.retrieval_k
		documents = rag_engine.retrieve_documents(request.question, k=k)
        
		return [
			SourceDocument(
				content=doc.page_content,
				metadata=doc.metadata
			)
			for doc in documents
		]
	except Exception as e:
		raise HTTPException(status_code=500, detail=f"Retrieval failed: {str(e)}")


def run_server(
	host: str = "0.0.0.0",
	port: int = 8000,
	reload: bool = False
):
	"""Run the FastAPI server."""
	uvicorn.run(
		"src.app:app",
		host=host,
		port=port,
		reload=reload
	)


if __name__ == "__main__":
	import argparse
    
	parser = argparse.ArgumentParser(description="RAG FastAPI Server")
	parser.add_argument("--host", type=str, default="0.0.0.0", help="Host to bind to")
	parser.add_argument("--port", type=int, default=8000, help="Port to bind to")
	parser.add_argument("--reload", action="store_true", help="Enable auto-reload")
    
	args = parser.parse_args()
    
	run_server(host=args.host, port=args.port, reload=args.reload)
