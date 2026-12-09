from langchain_openai import ChatOpenAI
#from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os

load_dotenv(override=True)

# def get_groq_llm():
#     return ChatOpenAI(
#         model= "openai/gpt-oss-120b",
#         base_url= "https://api.groq.com/openai/v1",
#         api_key= os.getenv("GROQ_API_KEY"),
#         max_tokens= 1000
#     )

# llm = get_groq_llm()

llm = ChatOpenAI(
    model="euri-auto",
    api_key=os.getenv("EURI_API_KEY"),
    base_url=os.getenv("EURI_URL")
)

result= llm.invoke("Write a 5 line poem on cricket")
# result= llm.invoke("do you remeber my last query ?")
print(result)
print(result.content)