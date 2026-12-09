# from langchain_google_genai import ChatGoogleGenerativeAI
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

# model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0)
model = ChatOpenAI(
    model="gemini-3.1-flash-lite",
    api_key=os.getenv("EURI_API_KEY"),
    base_url=os.getenv("EURI_URL"),
    temperature=0.7
)

result = model.invoke('What is the capital of India')

# print(result.content[0]["text"])
print(result.content)