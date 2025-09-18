from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

def generator_rag(query, resultados, model_name="mistralai/Mistral-7B-Instruct-v0.2"):
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16, device_map="auto")

    context = "\n\n".join(resultados["documents"][0])
    prompt = f"Você é um assistente de RAG corporativo.\n\nContexto:\n{context}\n\nPergunta: {query}"

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(**inputs, max_new_tokens=300)

    return tokenizer.decode(outputs[0], skip_special_tokens=True)
