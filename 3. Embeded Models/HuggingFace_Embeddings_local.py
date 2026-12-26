from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

vector = embedding.embed_query("What are the latest models of OpenAI?")

print("Single String: " + str(vector))

documents = [
    "OpenAI has GPT",
    "Anthropic has Calude",
    "xAI has Grok"
]

vector_documents = embedding.embed_documents(documents)


print("Documents: " + str(vector))
