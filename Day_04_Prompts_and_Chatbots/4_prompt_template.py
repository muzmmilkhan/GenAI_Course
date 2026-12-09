import os

from langchain_core.prompts import PromptTemplate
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

# detailed way
template2 = PromptTemplate(
    template='Greet this person in 5 languages. The name of the person is {name}',
    input_variables=['name']
)

# fill the values of the placeholders
prompt = template2.invoke({'name':'Muzammil'})

result = model.invoke(prompt)

print(result.content)

