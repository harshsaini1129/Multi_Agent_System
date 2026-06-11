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

## Setup

1. Clone or copy the repository into a local folder.
2. Create and activate a Python virtual environment.

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with:

```text
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

5. Confirm the environment is active and run the app.

## Run the Streamlit App

```bash
streamlit run app.py
```

Open the URL shown by Streamlit in your browser.

## Run the Console Pipeline

```bash
python pipeline.py
```

This will prompt for a research topic and print the pipeline output to the terminal.

## Notes

- The app title and branding are set to **ResearchFlow**.
- The Streamlit UI is styled with custom CSS in `app.py`.
- Scraped page text is truncated at approximately 3000 characters.
- The writer and critic chains rely on LangChain prompt templates configured in `agents.py`.

## Environment Variables

- `OPENAI_API_KEY` — API key for OpenAI-compatible calls.
- `TAVILY_API_KEY` — API key for Tavily web search.

## Troubleshooting

- If the app still shows old branding, restart the Streamlit server and refresh the browser.
- Use a valid `.env` file and activated virtual environment.
- Ensure `tavily-python` and `requests` are installed correctly.

## License

No license is specified in this repository. Add one if you want to share or publish the project.
