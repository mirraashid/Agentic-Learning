from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field

from typing import Literal

load_dotenv()

# we will have 1 prompt and give that to the mode. It will return the sentiment for that model - Then based on the postivie/negative sentiment - we will feed these to different models

model = ChatOpenAI(model_name="gpt-6-luna")

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="Return sentiment of the review either negative, positive or neutral")

string_parser = StrOutputParser()

feedback_parser = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template='Classify the sentiment of the following feedback text into postive or negative \n {feedback} \n {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction':feedback_parser.get_format_instructions()}
)

classifier_chain = prompt1 | model | feedback_parser

prompt2 = PromptTemplate(
    template='Write an appropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template='Write an appropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

branch_chain = RunnableBranch(
    (lambda x:x.sentiment == 'positive', prompt2 | model | string_parser),
    (lambda x:x.sentiment == 'negative', prompt3 | model | string_parser),
    RunnableLambda(lambda x: "could not find sentiment")
)

chain = classifier_chain | branch_chain

print(chain.invoke({'feedback': 'This is a worst phone'}))