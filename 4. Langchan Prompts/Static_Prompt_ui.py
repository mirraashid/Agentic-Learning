from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st


load_dotenv()

st.header('Good Research Tool')

user_input = st.text_input('Enter your prompt')

chatmodel = ChatOpenAI(model_name="gpt-6-luna") 


if st.button('Summarize'):
    result = chatmodel.invoke(user_input) # What are the latest models of OpenAI?
    st.text(result.content)





