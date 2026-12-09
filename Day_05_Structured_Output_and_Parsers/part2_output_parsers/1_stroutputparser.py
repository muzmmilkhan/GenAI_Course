# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os
from langchain_openai import ChatOpenAI

load_dotenv()

# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-3-4b-it",
#     task="text-generation"
# )


# model = ChatHuggingFace(llm=llm)

model = ChatOpenAI(
    model="google/gemma-3-4b-it",
    api_key=os.environ["EURI_API_KEY"],
    base_url="https://api.euron.one/api/v1/euri",
    temperature=0.7,
)

# 1st prompt -> detailed report
template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

# 2nd prompt -> summary
template2 = PromptTemplate(
    template='Write a 5 line summary on the following report. /n {report}',
    input_variables=['report']
)

prompt1 = template1.invoke({'topic':'black hole'})

result = model.invoke(prompt1)

prompt2 = template2.invoke({'report':result.content})

result1 = model.invoke(prompt2)

print(result1.content)

