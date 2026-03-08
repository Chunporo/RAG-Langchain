"""
Configuration settings for RAG Application
"""

import os
from pathlib import Path
from typing import Optional
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    """Application settings."""
    
    # Paths
    project_root: Path = Field(default_factory=lambda: Path(__file__).parent)
    data_directory: str = Field(default="./data_source/generative_ai")
    persist_directory: str = Field(default="./vectorstore")
    
    # Vector Store
    vector_store_type: str = Field(default="chroma")
    collection_name: str = Field(default="rag_documents")
    
    # Models
    embedding_model: str = Field(default="sentence-transformers/all-MiniLM-L6-v2")
    llm_model: str = Field(default="meta-llama/Llama-3.2-3B-Instruct")
    
    # Retrieval
    retrieval_k: int = Field(default=4, ge=1, le=20)
    chunk_size: int = Field(default=1000, ge=100, le=2000)
    chunk_overlap: int = Field(default=200, ge=0, le=500)
    
    # Generation
    max_new_tokens: int = Field(default=2048, ge=128, le=4096)
    
    # Device
    device: str = Field(default="cuda")
    
    # HuggingFace
    hf_token: Optional[str] = Field(default=None)
    
    # API
    api_host: str = Field(default="0.0.0.0")
    api_port: int = Field(default=8000, ge=1024, le=65535)
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Get application settings."""
    return settings
