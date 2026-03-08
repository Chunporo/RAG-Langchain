from langchain_community.embeddings import HuggingFaceEmbeddings
from typing import Optional


def get_embedding_model(
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
    device: str = "cuda",
    normalize_embeddings: bool = True,
    **kwargs
) -> HuggingFaceEmbeddings:
    """
    Get a HuggingFace embedding model for RAG.
    
    Args:
        model_name: Name of the sentence transformer model
        device: Device to run on ('cuda' or 'cpu')
        normalize_embeddings: Whether to normalize embeddings
        **kwargs: Additional arguments for HuggingFaceEmbeddings
    
    Returns:
        HuggingFaceEmbeddings instance
    
    Popular models:
        - sentence-transformers/all-MiniLM-L6-v2 (fast, 384 dim)
        - sentence-transformers/all-mpnet-base-v2 (best quality, 768 dim)
        - BAAI/bge-small-en-v1.5 (good balance, 384 dim)
        - BAAI/bge-base-en-v1.5 (better quality, 768 dim)
    """
    model_kwargs = {"device": device}
    encode_kwargs = {"normalize_embeddings": normalize_embeddings}
    
    # Merge any additional kwargs
    if "model_kwargs" in kwargs:
        model_kwargs.update(kwargs.pop("model_kwargs"))
    if "encode_kwargs" in kwargs:
        encode_kwargs.update(kwargs.pop("encode_kwargs"))
    
    embeddings = HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs=model_kwargs,
        encode_kwargs=encode_kwargs,
        **kwargs
    )
    
    return embeddings
