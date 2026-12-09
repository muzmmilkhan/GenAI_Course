import os
from pathlib import Path

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.load import loads
from langchain_core.prompts import PromptTemplate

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

st.header('Reasearch Tool')

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template_path = Path(__file__).parent / 'template.json'
template = loads(template_path.read_text(encoding='utf-8'), allowed_objects=[PromptTemplate])



if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)