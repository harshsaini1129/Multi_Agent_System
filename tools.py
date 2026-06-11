# STEP 1 :SETUP ENVIRONMENT
from langchain.tools import tool
import requests  ##eg. to extract data from websites
import re

from bs4 import BeautifulSoup 
from tavily import TavilyClient
import os
from dotenv import load_dotenv
load_dotenv()

from rich import print ##for better visualization of the results on terminal 

## load the tavily client 
tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
##function to create a tool
##web_search our 1st tool that fetch the url then scrape it through BS

#STEP 2: CREATE TOOLS
@tool
def web_search(query:str)->str:
    """
    This function takes a query as input and returns the search results from the web.
    """
    results=tavily.search(query=query,max_results=5)
    
   ##*args, **kwargs return results
        
##print(web_search.invoke("Latest news of war")
    out=[]
    for r in results['results']:
        title = re.sub(r"\s+", " ", r['title']).strip()
        snippet = re.sub(r"\s+", " ", r['content']).strip()[:300]
        out.append(
            f"Title: {title}\nURL: {r['url']}\nSnippet: {snippet}\n"
        )
    return "\n\n".join(out)
       
##print(web_search.invoke("Latest news of war"))



## 2ND TOOL TO SCRAPE THE CONTENT OF A URL
@tool
def scrape_url(url:str)->str:
    """
    This function takes a URL as input and scrapes the text content from the webpage.
    """
    #to handle error while scraping use try except block
    try:
      resp= requests.get(url,
                         timeout=8,
                         headers={"User-Agent":"Mozilla/5.0"}
                         ) #open url through user agent to avoid blocking by some websites
      soup=BeautifulSoup(resp.text,"html.parser") # soup store the html content of the webpage stored in resp.text
      #remove unwanted tags like script, style, nav, footer
      for tag in soup(["script","style","nav","footer"]):
        tag.decompose()
        
      text = soup.get_text(separator=" ", strip=True)
      clean_text = re.sub(r"\s+", " ", text).strip()
      return clean_text[:3000] # separator to join the text and strip to remove leading and trailing spaces, limit to 3000 characters
    except Exception as e:
       return f"Could not Scrape URL:{str(e)}"
   
