![banner](images/ev-research-intelligence-agent.png)
# 🧬 EV Research Intelligence Agent

An AI-powered research assistant that searches PubMed, analyzes extracellular vesicle (EV) literature, and generates structured scientific research briefs using a local Large Language Model (LLM).

Built with **Python**, **Streamlit**, **Ollama**, **LangChain**, and the **PubMed API**.

---

## 🚀 Overview

Scientific literature searches often return hundreds or thousands of papers, making it difficult to quickly identify key findings, biological mechanisms, important molecules, and research gaps.

The EV Research Intelligence Agent automates part of this workflow by:

- Searching PubMed for extracellular vesicle-related publications
- Retrieving abstracts and metadata
- Analyzing the literature using a local LLM
- Generating a structured research summary
- Providing direct links to the original papers

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | Llama 3.2 via Ollama |
| Agent Logic | Python |
| Literature Search | PubMed E-Utilities API |
| Data Processing | Pandas |
| LLM Integration | LangChain |

---

## 🧠 Agent Workflow
```bash
User Query
    ↓
PubMed Search Tool
    ↓
Retrieve Abstracts
    ↓
Local LLM Analysis
    ↓
Evidence Synthesis
    ↓
Research Brief Generation
```

---

## 📂 Project Structure
```text
ev-research-intelligence-agent/
│
├── images
├── app.py
├── ev_icon.svg
├── agent.py
├── pubmed_tool.py
├── requirements.txt
└── README.md
```
---

## 🔧 Installation

```bash
git clone https://github.com/yourusername/ev-research-intelligence-agent.git
cd ev-research-intelligence-agent
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Install Ollama and pull the model:

```bash
ollama pull llama3.2
```
---
## Screenshots

### 1. Project Overview

The landing page introduces the agent and its core capabilities:

- 🔎 PubMed literature search
- 🤖 Local LLM-powered analysis (Ollama)
- 📄 Automated research brief generation

![Dashboard Screenshot](images/info.png)
---
### 2. Literature Search Interface

Users enter a research topic and select how many publications should be analyzed.

Example query:

```text
bacterial EVs
```

The agent then:

1. Builds a PubMed search query
2. Retrieves relevant publications and abstracts
3. Sends the evidence to a local LLM
4. Generates a structured research brief

![KPI Screenshot](images/searchbar.png)
---
### 3. Research Overview Dashboard

After the analysis is complete, the dashboard provides:

- 📄 Number of papers analyzed
- 📚 Number of unique journals represented
- 📅 Publication year range
- 🤖 Generated research brief
- 🔗 Direct links to PubMed sources
- 🧭 Agent workflow trace

![KPI Screenshot](images/analysis.png)
---
## 🔮 Future Improvements

- Full-text article retrieval
- Citation network analysis
- Evidence strength scoring
- Gene/protein extraction
- PDF report export
- Multi-agent architecture
- RAG-based literature memory

---
## 👩‍🔬 About

This project was developed as part of a learning journey into AI agents, combining life science expertise with modern AI workflows.

The goal is to demonstrate how AI agents can use tools, retrieve information, reason over scientific evidence, and generate structured outputs that support research workflows.

---

## 📜 License

MIT License

---

# 👤 Author

**Arefeh Kardani, PhD**

Background in **Pharmaceutical Biology** transitioning into **Data
Analytics**.


* **LinkedIn:** [Arefeh Kardani](https://www.linkedin.com/in/arefeh-kardani) 