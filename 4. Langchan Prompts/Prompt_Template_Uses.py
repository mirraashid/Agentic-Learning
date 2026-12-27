from pathlib import Path

from langchain_openai import ChatOpenAI
from langchain_core.prompts import load_prompt
from dotenv import load_dotenv
import streamlit as st


load_dotenv()
chatmodel = ChatOpenAI(model_name="gpt-6-luna") 



"""
We use PromptTemplate instead of f string because - 
1. Inbuilt validation for missing/extra inputs (Check Prompt_Template_Generator.py)
2. Re-Usability - Create Prompt Templates and then save them as JSON and them use them (Check Prompt_Template_Generator.py)
3. Coupled with chain logic in Langchain (Check Line 32 -  chain = template | chatmodel)
"""

st.header('Reasearch Tool')

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )


script_dir = Path(__file__).resolve().parent
template = load_prompt(script_dir / 'template.json')

if st.button('Summarize'):
    chain = template | chatmodel # Using PromptTemplate gives us access to chains
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)