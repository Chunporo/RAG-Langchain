import os
import wget

file_links = [
    {
        "title": "Attention Is All You Need",
        "url": "https://arxiv.org/pdf/1706.03762"
    },
    {
        "title": "BERT - Pre-training of Deep Bidirectional Transformers for Language Understanding",
        "url": "https://arxiv.org/pdf/1810.04805"
    },
    {
        "title": "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models",
        "url": "https://arxiv.org/pdf/2201.11903"
    },
    {
        "title": "Denoising Diffusion Probabilistic Models",
        "url": "https://arxiv.org/pdf/2006.11239"
    },
    {
        "title": "Instruction Tuning for Large Language Models - A Survey",
        "url": "https://arxiv.org/pdf/2308.10792"
    },
    {
        "title": "Llama 2- Open Foundation and Fine-Tuned Chat Models",
        "url": "https://arxiv.org/pdf/2307.09288"
    },
    {
        "title": "GPT-4 Technical Report",
        "url": "https://arxiv.org/pdf/2303.08774"
    },
    {
        "title": "Language Models are Few-Shot Learners (GPT-3)",
        "url": "https://arxiv.org/pdf/2005.14165"
    },
    {
        "title": "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
        "url": "https://arxiv.org/pdf/2005.11401"
    },
    {
        "title": "Training language models to follow instructions with human feedback (InstructGPT)",
        "url": "https://arxiv.org/pdf/2203.02155"
    },
    {
        "title": "An Image is Worth 16x16 Words - Transformers for Image Recognition at Scale (ViT)",
        "url": "https://arxiv.org/pdf/2010.11929"
    },
    {
        "title": "Learning Transferable Visual Models From Natural Language Supervision (CLIP)",
        "url": "https://arxiv.org/pdf/2103.00020"
    },
    {
        "title": "High-Resolution Image Synthesis with Latent Diffusion Models (Stable Diffusion)",
        "url": "https://arxiv.org/pdf/2112.10752"
    },
    {
        "title": "LLaMA - Open and Efficient Foundation Language Models",
        "url": "https://arxiv.org/pdf/2302.13971"
    },
    {
        "title": "Constitutional AI - Harmlessness from AI Feedback",
        "url": "https://arxiv.org/pdf/2212.08073"
    },
    {
        "title": "Self-Instruct - Aligning Language Models with Self-Generated Instructions",
        "url": "https://arxiv.org/pdf/2212.10560"
    },
    {
        "title": "LoRA - Low-Rank Adaptation of Large Language Models",
        "url": "https://arxiv.org/pdf/2106.09685"
    },
    {
        "title": "Improving Language Understanding by Generative Pre-Training (GPT-1)",
        "url": "https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf"
    }
]

def is_exist(file_link):
    return os.path.exists(f"./{file_link['title']}.pdf")

for file_link in file_links:
    if not is_exist(file_link):
        wget.download(file_link["url"], out=f"./{file_link['title']}.pdf")