from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import streamlit as st


load_dotenv()
chatmodel = ChatOpenAI(model_name="gpt-6-luna") 


st.header('Personal Hindi Translator')
user_input = st.text_input('Enter the  word you need translation for')

template = PromptTemplate(
    template='Translate {word} in hindi',
    input_variables=['word']
)

prompt = template.invoke({'word': user_input})


if st.button('Summarize'):
    result = chatmodel.invoke(prompt)
    st.text(result.content)





