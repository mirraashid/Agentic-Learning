from langchain_openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

llm = OpenAI(model_name="gpt-6-luna")

results = llm.invoke("What are the latest models of OpenAI?")

print(results)