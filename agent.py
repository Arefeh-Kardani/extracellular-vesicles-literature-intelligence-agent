from langchain_ollama import OllamaLLM
from pubmed_tool import get_pubmed_papers


def format_papers_for_llm(papers):
    """
    Converts paper data into readable text for the local LLM.
    Includes PubMed links so the final report can cite the papers.
    """

    formatted_text = ""

    for i, paper in enumerate(papers, start=1):
        formatted_text += f"""
Paper {i}
Title: {paper['title']}
Journal: {paper['journal']}
Year: {paper['year']}
PubMed Link: {paper['link']}
Abstract: {paper['abstract']}

"""

    return formatted_text


def run_ev_literature_agent(topic, max_papers):
    """
    Main agent workflow:
    1. Takes user's topic
    2. Searches PubMed
    3. Retrieves abstracts
    4. Sends abstracts to local LLM
    5. Returns structured research brief and paper list
    """

    search_query = f'extracellular vesicles AND {topic}'

    # Search PubMed and fetch paper details
    papers = get_pubmed_papers(search_query, max_results=max_papers)

    # Always return two values because app.py expects: result, papers
    if not papers:
        return "No papers found. Try a broader topic.", []

    # Convert structured paper data into text for the LLM
    papers_text = format_papers_for_llm(papers)

    # Connect to local Ollama model
    llm = OllamaLLM(model="llama3.2")

    # Prompt tells the agent exactly how to analyze the papers
    prompt = f"""
You are a scientific literature analysis agent.

Your task is to analyze PubMed abstracts about extracellular vesicles.

User topic:
{topic}

PubMed papers:
{papers_text}

Create a structured research brief in markdown.

Use EXACTLY this format:

## 📋 Short Summary

[write summary here]

## 🧪 Experimental Methods

[write methods here]

## 🧬 EV Markers

[write markers here]

## ⚙️ Key Biological Mechanisms

[write mechanisms here]

## 🧫 Important Cell Types

[write cell types here]

## 🔬 Important Molecules

[write molecules here]

## ⚠️ Knowledge Gaps

[write gaps here]

## 🚀 Future Research Questions

[write future questions here]

Rules:
- Only use information from the provided abstracts.
- Do not invent findings.
- If evidence is weak, say so.
- Leave one blank line after every heading.
- Use markdown bullet points where appropriate.
"""

    # Ask the local LLM to generate the research brief
    response = llm.invoke(prompt)

    return response, papers