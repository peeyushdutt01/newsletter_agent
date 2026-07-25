from langchain.agents import create_agent
from tavily import TavilyClient
import os
import re
import subprocess
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from langchain_ollama import ChatOllama
from tools import save_md_as_pdf, plan_prompt_question, generate_newsletter  , web_search

from dotenv import load_dotenv

load_dotenv()

TAVILY_API = os.getenv("TAVILY_API_KEY")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
MODEL_NAME = os.getenv("MODEL_NAME") 

llm = ChatOllama(
    model = MODEL_NAME
)

nw_agent = create_agent(
    model=OLLAMA_MODEL,
    tools=[web_search,save_md_as_pdf,plan_prompt_question,generate_newsletter],
    system_prompt="""you are a news letter making agent , you have to generate the output in the form of a pdf newsletter from the multiple contexts you get when you do the web_search 
    Return all responses in clean Markdown format.
    Formatting rules:
    - pull the real current data from the websearch , do not add any date or year unless mentioned in the prompt, just seacrh for "latest", "current", "recent" like keywords
    - use prompting tool to get a better prompt 
    - then use the generate newsletter tool for the md 
    - Use headings
    - Use bullet points
    - Use bold text for important terms
    - Make use of a good hook at the start
    - Make it a easy to read, not very verbose
    - Dont make use of emojis
    - use md to pdf converter to make a newsletter pdf document
    """
)

def run_agent(topic: str):
    """Run the agent for a given topic and return a normalized result dict.

    Returns: dict with keys `success`, `raw`, and `content` (if available) or `error`.
    """
    try:
        response = nw_agent.invoke({"messages": [{"role": "user", "content": topic}]})
        # Normalize response to a plain string for callers (Streamlit expects a string)
        content = None
        # Prefer `response.content` when available and a string
        if hasattr(response, "content") and isinstance(response.content, str):
            content = response.content
        # If response is a dict, try common keys
        elif isinstance(response, dict):
            for k in ("content", "final_newsletter", "text", "result"):
                v = response.get(k)
                if isinstance(v, str):
                    content = v
                    break
            if content is None:
                # fallback to string representation
                content = str(response)
        else:
            # Try other attributes, then fallback to str()
            content = getattr(response, "content", None) or getattr(response, "text", None) or str(response)

        return {"success": True, "raw": response, "content": content}
    except Exception as e:
        return {"success": False, "error": str(e)}


if __name__ == "__main__":
    q = input("Enter the Topic : ")
    res = run_agent(q)
    if res.get("success"):
        print(res.get("content"))
    else:
        print(f"Agent failed: {res.get('error')}")
