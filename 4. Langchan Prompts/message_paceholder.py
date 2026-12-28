from paths import BASE_DIR

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

chatmodel = ChatOpenAI(model_name="gpt-6-luna") 

# chat template
chat_template = ChatPromptTemplate([
    ('system', 'You are helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}')
])

# Load chat history
chat_history = []

with open(BASE_DIR/'chat_history.txt') as f:
    chat_history.extend(f.readlines())

# create prompt
prompt = chat_template.invoke({'chat_history': chat_history, 'query': 'Where is my refund'})

result = chatmodel.invoke(prompt)

print(result.content)