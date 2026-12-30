from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnableLambda, RunnablePassthrough, RunnableBranch

load_dotenv()

topic = input("Enter the topic you want to generate the report on. \n")

prompt = PromptTemplate(
    template="Generate a 100 word report on {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="Generate a summary on this report \n {report}",
    input_variables=['report']
)


model = ChatOpenAI(model_name="gpt-6-luna")

parser = StrOutputParser()

report_chain = RunnableSequence(prompt, model, parser)

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 500, RunnableSequence(prompt2, model, parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_chain, branch_chain)

print(final_chain.invoke({'topic': topic}))