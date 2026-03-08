import os
import torch
from transformers import BitsAndBytesConfig, AutoTokenizer, AutoModelForCausalLM, pipeline
from langchain_community.llms.huggingface_pipeline import HuggingFacePipeline
from huggingface_hub import login

nf4_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.float16,
)

# Non-gated model alternatives
NON_GATED_MODELS = [
    "HuggingFaceH4/zephyr-7b-beta",
    "microsoft/phi-2",
    "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    "stabilityai/stablelm-2-zephyr-1_6b",
]

def get_hf_token():
    """Get HuggingFace token from environment."""
    return os.getenv("HF_TOKEN") or os.getenv("HUGGINGFACE_TOKEN")

def get_hf_model(model_name="meta-llama/Llama-3.2-3B-Instruct", max_new_tokens=2048, use_auth_token=None, **kwargs):
    """
    Load a HuggingFace model for text generation.
    
    Args:
        model_name: Name of the model to load
        max_new_tokens: Maximum tokens to generate
        use_auth_token: HuggingFace token (if None, will check environment)
        **kwargs: Additional arguments for HuggingFacePipeline
        
    Returns:
        HuggingFacePipeline instance
    """
    # Get token from parameter or environment
    if use_auth_token is None:
        use_auth_token = get_hf_token()
    
    # Login if token is available
    if use_auth_token:
        try:
            login(token=use_auth_token, add_to_git_credential=False)
            print("✓ Authenticated with HuggingFace")
        except Exception as e:
            print(f"Warning: HuggingFace login failed: {e}")
    
    # Check if this is a gated model and we don't have a token
    is_llama = "llama" in model_name.lower()
    if is_llama and not use_auth_token:
        print("\n⚠ WARNING: Llama models require authentication!")
        print("\nOptions:")
        print("1. Set your HuggingFace token:")
        print("   export HF_TOKEN=your_token_here")
        print("   Get token from: https://huggingface.co/settings/tokens")
        print("   Request access: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct")
        print("\n2. Use a non-gated model instead:")
        for alt_model in NON_GATED_MODELS:
            print(f"   --llm-model {alt_model}")
        print("\nAttempting to load anyway...\n")
    
    try:
        # Load model with authentication
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            quantization_config=nf4_config,
            low_cpu_mem_usage=True,
            token=use_auth_token
        )
        tokenizer = AutoTokenizer.from_pretrained(
            model_name,
            token=use_auth_token
        )
        
        # Set pad token if not set
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
        
        model_pipeline = pipeline(
            "text-generation",
            model=model,
            tokenizer=tokenizer,
            max_new_tokens=max_new_tokens,
            pad_token_id=tokenizer.eos_token_id,
            device_map="auto"
        )
        
        llm = HuggingFacePipeline(pipeline=model_pipeline, model_kwargs=kwargs)
        return llm
        
    except OSError as e:
        if "gated repo" in str(e) or "authentication" in str(e).lower():
            print("\n" + "="*80)
            print("ERROR: Cannot access gated model without authentication")
            print("="*80)
            print("\nThis model requires HuggingFace authentication.")
            print("\nTo fix this:")
            print("\n1. Get a HuggingFace token:")
            print("   - Visit: https://huggingface.co/settings/tokens")
            print("   - Create a token with 'Read' access")
            print("\n2. Request access to the model:")
            print(f"   - Visit: https://huggingface.co/{model_name}")
            print("   - Click 'Request Access' and wait for approval")
            print("\n3. Set your token:")
            print("   export HF_TOKEN=your_token_here")
            print("   # Or add to .env file: HF_TOKEN=your_token_here")
            print("\n4. OR use a non-gated model:")
            for alt_model in NON_GATED_MODELS:
                print(f"   python -m src.rag.main --llm-model {alt_model}")
            print("\n" + "="*80)
            raise
        else:
            raise
    
