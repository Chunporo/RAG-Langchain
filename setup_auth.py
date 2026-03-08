#!/usr/bin/env python3
"""
HuggingFace Authentication Helper
"""

import os
import sys


def check_token():
    """Check if HuggingFace token is set."""
    token = os.getenv("HF_TOKEN") or os.getenv("HUGGINGFACE_TOKEN")
    if token:
        masked = token[:8] + "..." + token[-4:] if len(token) > 12 else "***"
        print(f"✓ HuggingFace token found: {masked}")
        return True
    else:
        print("✗ No HuggingFace token found")
        return False


def setup_token():
    """Guide user through token setup."""
    print("\n" + "="*80)
    print("HuggingFace Token Setup")
    print("="*80)
    
    print("\nStep 1: Get your HuggingFace token")
    print("  1. Visit: https://huggingface.co/settings/tokens")
    print("  2. Click 'New token' or use an existing one")
    print("  3. Name it (e.g., 'RAG Project')")
    print("  4. Select 'Read' access")
    print("  5. Copy the token")
    
    print("\nStep 2: Request access to Llama models (if needed)")
    print("  1. Visit: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct")
    print("  2. Click 'Request Access' and agree to terms")
    print("  3. Wait for approval (usually instant)")
    
    print("\nStep 3: Set your token")
    print("  Option A - Environment variable (temporary):")
    print("    export HF_TOKEN=your_token_here")
    
    print("\n  Option B - .env file (recommended):")
    print("    echo 'HF_TOKEN=your_token_here' >> .env")
    
    print("\n  Option C - Login via CLI:")
    token = input("\n  Enter your token now (or press Enter to skip): ").strip()
    
    if token:
        try:
            from huggingface_hub import login
            login(token=token, add_to_git_credential=True)
            print("\n✓ Successfully logged in!")
            
            # Also save to .env
            save_to_env = input("\nSave to .env file? (y/n): ").lower().strip()
            if save_to_env == 'y':
                with open('.env', 'a') as f:
                    f.write(f'\nHF_TOKEN={token}\n')
                print("✓ Token saved to .env")
            
            return True
        except Exception as e:
            print(f"\n✗ Login failed: {e}")
            return False
    else:
        print("\nSkipped token setup.")
        return False


def suggest_alternatives():
    """Suggest non-gated model alternatives."""
    print("\n" + "="*80)
    print("Non-Gated Model Alternatives")
    print("="*80)
    
    models = [
        ("TinyLlama/TinyLlama-1.1B-Chat-v1.0", "1.1B", "Fast, small model"),
        ("microsoft/phi-2", "2.7B", "High quality, efficient"),
        ("stabilityai/stablelm-2-zephyr-1_6b", "1.6B", "Stable, good performance"),
        ("HuggingFaceH4/zephyr-7b-beta", "7B", "Best quality (larger)"),
    ]
    
    print("\nThese models don't require authentication:\n")
    for model_name, size, description in models:
        print(f"  • {model_name}")
        print(f"    Size: {size} | {description}")
        print(f"    Usage: python -m src.rag.main --llm-model {model_name}\n")
    
    print("Recommendation: Start with microsoft/phi-2 for good balance of quality and speed")


def main():
    """Main function."""
    print("\n" + "="*80)
    print("RAG LangChain - HuggingFace Authentication Helper")
    print("="*80)
    
    # Check current status
    print("\nCurrent Status:")
    has_token = check_token()
    
    if has_token:
        print("\n✓ You're all set! You can use Llama models.")
        print("\nTo verify access, try:")
        print("  python -m src.rag.main --question 'Hello'")
    else:
        print("\nYou can either:")
        print("  1. Set up HuggingFace authentication (for Llama models)")
        print("  2. Use non-gated models (no authentication needed)")
        
        choice = input("\nEnter 1 or 2 (or q to quit): ").strip()
        
        if choice == '1':
            setup_token()
        elif choice == '2':
            suggest_alternatives()
        else:
            print("Exiting...")
    
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
