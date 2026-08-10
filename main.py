# from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()


def main():
    print("Hello from langchain-course!")
    llm = ChatAnthropic(model="claude-sonnet-4-6")
    agent = create_agent(model=llm, tools=[TavilySearch()])
    response = agent.invoke({"messages": HumanMessage(
        content="Search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details?")})
    print(response)


if __name__ == "__main__":
    main()
