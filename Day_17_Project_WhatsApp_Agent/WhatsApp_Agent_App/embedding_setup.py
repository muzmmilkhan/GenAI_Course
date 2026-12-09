"""Embedding model used by the WhatsApp agent's long-term memory."""
import os
from dotenv import load_dotenv
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_openai import OpenAIEmbeddings

load_dotenv(override=True)


def get_euri_embedding_model():
    """Return Google's Gemini embedding model (needs GOOGLE_API_KEY in .env)."""
    # return GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    return OpenAIEmbeddings(model="euri-embedding", api_key=os.getenv("EURI_API_KEY"), base_url=os.getenv("EURI_URL"))
