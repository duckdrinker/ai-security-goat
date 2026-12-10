from langchain.agents import initialize_agent
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model='gpt-4o')
agent = initialize_agent(tools, llm)
msg = HumanMessage(content=[{'type': 'text', 'text': q}, {'type': 'image_url', 'image_url': {'url': upload}}])
