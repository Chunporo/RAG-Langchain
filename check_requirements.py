"""
Check if all requirements are properly installed.
"""

import sys
from importlib import import_module


def check_package(package_name, import_name=None):
    """Check if a package is installed and importable."""
    if import_name is None:
        import_name = package_name
    
    try:
        import_module(import_name)
        print(f"✓ {package_name:30s} - installed")
        return True
    except ImportError:
        print(f"✗ {package_name:30s} - NOT FOUND")
        return False


def check_torch_cuda():
    """Check if CUDA is available with PyTorch."""
    try:
        import torch
        if torch.cuda.is_available():
            device_name = torch.cuda.get_device_name(0)
            print(f"✓ CUDA                          - available ({device_name})")
            return True
        else:
            print(f"⚠ CUDA                          - not available (CPU only)")
            return False
    except ImportError:
        print(f"✗ PyTorch                       - NOT FOUND")
        return False


def main():
    """Check all requirements."""
    print("\n" + "="*80)
    print("RAG LangChain Requirements Check")
    print("="*80 + "\n")
    
    # Core packages
    packages = [
        ("torch", "torch"),
        ("transformers", "transformers"),
        ("accelerate", "accelerate"),
        ("bitsandbytes", "bitsandbytes"),
        ("huggingface-hub", "huggingface_hub"),
        ("langchain", "langchain"),
        ("langchain-core", "langchain_core"),
        ("langchain-community", "langchain_community"),
        ("pypdf", "pypdf"),
        ("sentence-transformers", "sentence_transformers"),
        ("beautifulsoup4", "bs4"),
        ("chromadb", "chromadb"),
        ("langchain-chroma", "langchain_chroma"),
        ("faiss-cpu", "faiss"),
        ("unstructured", "unstructured"),
        ("fastapi", "fastapi"),
        ("uvicorn", "uvicorn"),
        ("pydantic", "pydantic"),
        ("python-dotenv", "dotenv"),
        ("wget", "wget"),
    ]
    
    results = []
    for package_name, import_name in packages:
        results.append(check_package(package_name, import_name))
    
    print()
    cuda_available = check_torch_cuda()
    
    print("\n" + "="*80)
    
    installed = sum(results)
    total = len(results)
    
    if installed == total:
        print(f"✓ All {total} required packages are installed!")
    else:
        print(f"⚠ {total - installed} package(s) missing out of {total}")
        print("\nTo install missing packages, run:")
        print("  pip install -r requirements.txt")
    
    if not cuda_available:
        print("\n⚠ CUDA not available. You can still run on CPU by using --device cpu")
    
    print("="*80 + "\n")
    
    if installed < total:
        sys.exit(1)


if __name__ == "__main__":
    main()
