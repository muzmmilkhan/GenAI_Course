from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# chat template
chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])


from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
from pathlib import Path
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

parent_path = Path(__file__).parent
file_path = parent_path / 'chat_history.txt'



chat_history = []
# load chat history
with open(file_path) as f:
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt
prompt = chat_template.invoke({'chat_history':chat_history, 'query':'Where is my refund'})

print(prompt)

result= model.invoke(prompt)

print(result.content)


