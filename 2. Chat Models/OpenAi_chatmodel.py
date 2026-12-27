from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()

"""
temperature -> lower value means more deterministic output (also almost same output every time), higher value means more creative output. 
0.0 - 0.3 -> Factual/determenistic answers (like math, code)
0.4 - 0.7 -> Balanced answers
0.8 - 1.0 -> Creative answers  (Storytelling, brainstorming, etc.)
"""

chatmodel = ChatOpenAI(model_name="gpt-6-luna", temperature=0.3, max_completion_tokens=100) 

result = chatmodel.invoke("What are the latest models of OpenAI?")

print(result)