from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate #to create custom prompts for the agents
from langchain_core.output_parsers import StrOutputParser #to parse the output of the agents in string format
from tools import web_search, scrape_url # import the tools we created in tools.py
import os 

from dotenv import load_dotenv
load_dotenv()

# model setup
llm_heavy = ChatOpenAI(
    model="openai/gpt-oss-20b:free",  # writer + critic
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

llm_light = ChatOpenAI(
    model="openai/gpt-oss-20b:free",   # search + reader agents
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# 1st agent: Search Agent : it takes a query as input and returns the url from the web through web_search tool
def build_search_agent():
    return create_agent(
        model=llm_light,
        tools=[web_search],
    )

#2nd agent : Reader Agent : it fetches the content of the url through scrape_url tool and summarize it
def build_reader_agent():
    return create_agent(
        model=llm_light,
        tools=[scrape_url],
    )
    
# create 2 chains 
# 1st : writer chain : take all the research  and write full report 
#2nd : critic chain : read the report and give a scire and feedback


## writer chain ##
# there are different types of messages in the prompt template, system message is used to set the behavior of the agent, human message is used to provide the input to the agent and assistant message is used to provide the output of the agent.
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.


Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])
# given 2 inputs topic and research to the writer chain
#invoke the  writer chain to create a structured report based on the research gathered by the search and reader agents. The output of the writer chain will be in string format, which is why we use StrOutputParser to parse it.
writer_chain=writer_prompt |  llm_heavy | StrOutputParser() # we use StrOutputParser to parse the output of the writer agent in string format

## Critic Chain
critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])
## pipeline
critic_chain = critic_prompt | llm_heavy | StrOutputParser() # we use StrOutputParser to parse the output of the critic agent in string format