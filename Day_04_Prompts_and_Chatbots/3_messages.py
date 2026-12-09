import os

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# def get_groq_llm():
#     return ChatOpenAI(
#         model= "openai/gpt-oss-120b",
#         base_url= "https://api.groq.com/openai/v1",
#         api_key= os.getenv("GROQ_API_KEY"),
#         max_tokens= 1000
#     )

# model = get_groq_llm()

model = ChatOpenAI(
    model="euri-auto",
    api_key=os.getenv("EURI_API_KEY"),
    base_url=os.getenv("EURI_URL"),
    temperature=0.7
) 

messages=[
    SystemMessage(content='You are a helpful assistant'),
    HumanMessage(content='Tell me about LangChain')
]

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))

print(messages)

