from huggingface_hub import snapshot_download

# This requires prior `hf auth login`
model_id = "meta-llama/Llama-3.1-8B-Instruct"

snapshot_download(
    repo_id=model_id,
    local_dir="models/llama3-8b",
    local_dir_use_symlinks=False,
    token=True  # Use auth token for gated model
)
