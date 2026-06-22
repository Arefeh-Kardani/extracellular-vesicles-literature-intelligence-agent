import requests
import xml.etree.ElementTree as ET


def search_pubmed(query, max_results=5):
    """
    Searches PubMed for paper IDs related to the user's query.
    PubMed is free and does not require an API key for basic use.
    """

    search_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

    params = {
        "db": "pubmed",
        "term": query,
        "retmax": max_results,
        "retmode": "json"
    }

    response = requests.get(search_url, params=params)
    response.raise_for_status()

    data = response.json()
    return data["esearchresult"]["idlist"]


def fetch_pubmed_details(pubmed_ids):
    """
    Takes PubMed IDs and retrieves paper titles, abstracts, journals, and years.
    """

    if not pubmed_ids:
        return []

    fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

    params = {
        "db": "pubmed",
        "id": ",".join(pubmed_ids),
        "retmode": "xml"
    }

    response = requests.get(fetch_url, params=params)
    response.raise_for_status()

    root = ET.fromstring(response.text)

    papers = []

    for article in root.findall(".//PubmedArticle"):
        title_element = article.find(".//ArticleTitle")
        abstract_elements = article.findall(".//AbstractText")
        journal_element = article.find(".//Journal/Title")
        year_element = article.find(".//PubDate/Year")

        title = title_element.text if title_element is not None else "No title available"

        abstract = " ".join(
            abstract.text for abstract in abstract_elements if abstract.text
        )

        journal = journal_element.text if journal_element is not None else "Unknown journal"
        year = year_element.text if year_element is not None else "Unknown year"

    
        pmid_element = article.find(".//PMID")
        pmid = pmid_element.text if pmid_element is not None else "No PMID"

        papers.append({
            "title": title,
            "abstract": abstract,
            "journal": journal,
            "year": year,
            "pmid": pmid,
            "link": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        })
    return papers


def get_pubmed_papers(query, max_results=50):
    """
    Full PubMed tool:
    1. Search PubMed
    2. Get paper IDs
    3. Fetch details
    4. Return structured paper data
    """

    ids = search_pubmed(query, max_results=max_results)
    papers = fetch_pubmed_details(ids)
    return papers