from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence

load_dotenv()

prompt = PromptTemplate(
    template="Wrte a joke about {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Explain the {joke} to me',
    input_variables=['joke']
)

model = ChatOpenAI(model_name="gpt-6-luna")

parser = StrOutputParser()

chain = RunnableSequence(prompt, model, parser, prompt2, model, parser)

# chain = prompt | model | parser

print(chain.invoke({'topic': 'AI'}))