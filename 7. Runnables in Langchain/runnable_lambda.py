from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnableLambda, RunnablePassthrough

load_dotenv()

# Print joke and lenghth of joke - For custom logic, we can use RunnableLambda - to convert normal fuctions into runnables

def word_counter(text):
    return len(text.split())

prompt = PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=['topic']
)


model = ChatOpenAI(model_name="gpt-6-luna")

parser = StrOutputParser()

joke_chain = RunnableSequence(prompt, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_counter)
})

final_chain = RunnableSequence(joke_chain, parallel_chain)

print(final_chain.invoke({'topic': 'AI'}))