# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

# llm = HuggingFaceEndpoint(
#     repo_id="Qwen/Qwen3.5-4B",
#     task="text-generation"
# )

# model = ChatHuggingFace(llm=llm)

model = ChatOpenAI(
    model="Qwen/Qwen3.8-Max",
    api_key=os.getenv("EURI_API_KEY"),
    base_url=os.getenv("EURI_URL")
)

result = model.invoke("What is the capital of India")

print(result.content)