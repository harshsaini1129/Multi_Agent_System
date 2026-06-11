# ResearchFlow

ResearchFlow is a Streamlit-based multi-agent research assistant built with LangChain. It combines a search agent, a scraping reader agent, a report writer chain, and a critic chain to generate a structured research report from recent web content.

## Project Overview

- **Search Agent**: Queries the web using the Tavily tool and returns titles, URLs, and snippets.
- **Reader Agent**: Scrapes the selected web page and extracts the main content.
- **Writer Chain**: Uses an LLM prompt to turn gathered research into a structured report with introduction, key findings, conclusion, and sources.
- **Critic Chain**: Reviews the generated report and returns a score, strengths, improvement areas, and a verdict.
- **UI**: Streamlit front-end in `app.py` displays the agent pipeline, raw search and scrape results, the final report, and critic feedback.

## Repository Files

- `app.py` - Streamlit application for ResearchFlow.
- `pipeline.py` - Console pipeline that runs the search, reader, writer, and critic agents sequentially.
- `agents.py` - Builds LangChain agents and prompt chains for writer and critic.
- `tools.py` - Defines the `web_search` and `scrape_url` tools used by the agents.
- `requirements.txt` - Python dependencies required to run the app.

## Key Components

### `app.py`

- Defines the Streamlit UI and page configuration.
- Injects custom CSS styling for the app.
- Runs the full research pipeline on button click.
- Displays raw outputs and final results.

### `pipeline.py`

- Runs the pipeline from the terminal.
- Prints search results, scraped content, generated report, and critique to the console.

### `agents.py`

- Configures `ChatOpenAI` via OpenRouter for heavy and light model calls.
- Creates a search agent and a reader agent.
- Defines `writer_chain` and `critic_chain` using prompt templates.

### `tools.py`

- `web_search(query: str) -> str`: Uses Tavily search to retrieve web results.
- `scrape_url(url: str) -> str`: Scrapes a URL using `requests` and `BeautifulSoup`, then returns cleaned text.

## Requirements

Dependencies are listed in `requirements.txt` and include:

- `streamlit`
- `langchain`, `langchain-core`, `langchain-openai`, `langchain-community`
- `openai`
- `tavily-python`
- `beautifulsoup4`, `requests`, `lxml`
- `python-dotenv`
- `aiohttp`, `pandas`, `tiktoken`, `rich`, `tenacity`, `orjson`, `pydantic`, `html5lib`

📂 Project Structure
ResearchFlow/
│
├── app.py
├── pipeline.py
├── agents.py
├── tools.py
├── requirements.txt
├── .env
└── README.md
🛠️ Tech Stack
Python
LangChain
OpenAI / OpenRouter
Tavily Search API
Streamlit
BeautifulSoup
Requests
AWS EC2
⚙️ Installation

Clone the repository:

git clone https://github.com/harshsaini1129/Multi_Agent_System.git
cd Multi_Agent_System

Create a virtual environment:

python -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Create a .env file:

OPENAI_API_KEY=your_api_key
TAVILY_API_KEY=your_tavily_api_key
▶️ Run Application
Streamlit UI
streamlit run app.py
Console Pipeline
python pipeline.py
☁️ AWS Deployment

This project has been successfully deployed on AWS EC2.

Deployment workflow:

GitHub
   │
   ▼
AWS EC2
   │
   ▼
Ubuntu Server
   │
   ▼
Streamlit Application

Run on EC2:

streamlit run app.py --server.address 0.0.0.0 --server.port 8501
🔮 Future Improvements
Multi-source research synthesis
PDF report export
Citation generation
Research history tracking
Vector database integration
RAG-powered knowledge retrieval
Docker deployment
CI/CD pipeline
