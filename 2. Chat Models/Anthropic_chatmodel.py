from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

chatmodel = ChatAnthropic(model_name="claude-3", temperature=0.3)

result = chatmodel.invoke("What are the latest models of Anthropic?")

print(result)