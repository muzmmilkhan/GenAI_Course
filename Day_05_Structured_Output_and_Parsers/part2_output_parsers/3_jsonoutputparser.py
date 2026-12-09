# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_openai import ChatOpenAI

load_dotenv()

# Define the model
# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-3-4b-it",
#     task="text-generation"
# )

# model = ChatHuggingFace(llm=llm)

model = ChatOpenAI(
    model="google/gemma-3-4b-it",
    api_key=os.getenv("EURI_API_KEY"),
    base_url=os.getenv("EURI_URL"),
)

parser = JsonOutputParser() # this parser will not enforce the schema, & that's why pydantic output parsers exits with schema enforcement & data validation.

template = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

chain = template | model | parser

result = chain.invoke({'topic':'black hole'})

print(result)

