from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint;
from dotenv import load_dotenv;
import os

load_dotenv();

hf_token = os.getenv("HF_API_KEY")

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3-8b-chat-hf",
    #repo_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0", 
    task="text-generation",
    huggingfacehub_api_token=hf_token
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India?")

print(result.content)