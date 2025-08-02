# LLaMA3 API

This project loads the Meta LLaMA 3.1 8B model locally using Hugging Face and provides a FastAPI HTTP interface.

## Steps
1. Log in to Hugging Face using `huggingface-cli login` or `hf auth login`.
2. Run `download_model.py` to download the model.
3. Run the API server using `uvicorn app:app --reload`.
    