from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate
# from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

@tool
def search(query: str) -> str:
    """Tool that searches over internet.
    Args:
        query (str): The search query.
    Returns:
        str: The search result.
    """
    return "Tokyo weather is sunny"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

agent = create_agent(model=llm, tools=[search])

def main():
    print("Hello from langchain-course - main1!")

    result = agent.invoke({"messages": [HumanMessage(content="What is the weather in Tokyo?")]})
    print(result)


    # I want to create a search agent
    # create a tool named search which takes a query and returns a search result
    # create llm instance using model "gemini-2.5-flash" and temperature 0
    # create agent and pass the tool to it
    # for now moch the current search result return("Tokyo weather is sunny")


if __name__ == "__main__":
    main()