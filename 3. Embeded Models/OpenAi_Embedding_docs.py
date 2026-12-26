from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv


load_dotenv()


embedding = OpenAIEmbeddings(model='text-embedding-3-small', dimensions=32)

documents = [
    "OpenAI has GPT",
    "Anthropic has Calude",
    "xAI has Grok"
]
result = embedding.embed_documnets(documents)

print(str(result))