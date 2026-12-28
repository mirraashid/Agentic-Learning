from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv

load_dotenv()



prompt = PromptTemplate(
    template='Generate 3 interesting fact about {topic}',
    input_variables=['topic']
)

model = ChatOpenAI(model_name="gpt-6-luna")

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic': 'Cricket'})

print(result)
