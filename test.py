from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_path = "D:/llama3_api/models/llama3-8b"

tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path, torch_dtype=torch.float16)

# 不用.cuda()，直接生成
prompt = "请写一段赞美科学的文字"
inputs = tokenizer(prompt, return_tensors="pt")  # 不需要转GPU
outputs = model.generate(**inputs, max_new_tokens=50)

print(tokenizer.decode(outputs[0], skip_special_tokens=True))
