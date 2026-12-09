##########################################

from langchain_openai import AzureOpenAIEmbeddings
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_openai import OpenAIEmbeddings

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

# def get_azure_embedding_model():
#     return AzureOpenAIEmbeddings(
#         azure_deployment=os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
#         azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
#         api_key=os.getenv("AZURE_OPENAI_API_KEY"),
#         api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
#     )

def get_euri_embedding_model():
    # return GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    return OpenAIEmbeddings(model="euri-embedding", api_key=os.getenv("EURI_API_KEY"), base_url=os.getenv("EURI_URL"))