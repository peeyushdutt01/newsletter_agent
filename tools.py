from tavily import TavilyClient
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
import os
import subprocess
from langchain_ollama import ChatOllama
import re

from dotenv import load_dotenv

load_dotenv()

TAVILY_API = os.getenv("TAVILY_API_KEY")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
MODEL_NAME = os.getenv("MODEL_NAME") 

llm = ChatOllama(
    model = MODEL_NAME
)

def web_search(question :str) -> list:
    """search on web for relevant articles"""
    tavily_client = TavilyClient(api_key=TAVILY_API)
    result = tavily_client.search(
        query=question,
        search_depth="advanced",
        max_results=6
    )
    results = [item.get("content") for item in result["results"]]
    return results


def save_md_as_pdf(markdown: str, output_path: str = "newsletter.pdf"):
    """convert the md text generated to save in a pdf document
    Args:
        markdown: str
        output_path: str
    """
    doc = SimpleDocTemplate(output_path, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    for line in markdown.split("\n"):
        if line.startswith("### "):
            story.append(Paragraph(line[4:], styles["Heading3"]))
        elif line.startswith("## "):
            story.append(Paragraph(line[3:], styles["Heading2"]))
        elif line.startswith("# "):
            story.append(Paragraph(line[2:], styles["Heading1"]))
        elif line.startswith("```"):
            pass 
        elif line.strip() == "":
            story.append(Spacer(1, 8))
        else:
            # bold, italic, inline code
            line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", line)
            line = re.sub(r"\*(.+?)\*", r"<i>\1</i>", line)
            line = re.sub(r"`(.+?)`", r'<font name="Courier">\1</font>', line)
            story.append(Paragraph(line, styles["Normal"]))

    doc.build(story)
    return "successfully made newsletter"


def generate_newsletter(prompt:str) -> str:
    """to generate the newsletter from the structured prompt """
    response = llm.invoke(prompt)

    return response.content.strip()
    


def plan_prompt_question(text: str) -> str:
    """
    Convert user query into a detailed newsletter-generation prompt.
    """

    prompt = f"""
You are a newsletter planning assistant.

Convert the following user query into a highly descriptive
prompt for generating a professional markdown newsletter.

The generated prompt should include:
- newsletter topic
- target audience
- tone
- sections to include
- formatting expectations
- important details to cover

User Query:
{text}

Return ONLY the generated prompt.
"""

    response = llm.invoke(prompt)

    return response.content.strip()