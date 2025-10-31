import requests
import xml.etree.ElementTree as ET
import asyncio
from typing import List, Dict

class PubMedTool:
    def __init__(self):
        self.name = "PubMed Search"
        self.description = "Searches PubMed for medical literature to validate claims."

    async def run(self, query: str, max_results: int = 3) -> List[Dict[str, str]]:
        try:
            search_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
            search_params = {'db': 'pubmed', 'term': query, 'retmax': max_results}
            search_response = await asyncio.to_thread(requests.get, search_url, params=search_params)
            search_response.raise_for_status()
            
            search_root = ET.fromstring(search_response.text)
            id_list = [id_elem.text for id_elem in search_root.findall('.//Id')]
            if not id_list:
                return []

            await asyncio.sleep(0.5)

            fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
            fetch_params = {'db': 'pubmed', 'id': ','.join(id_list), 'retmode': 'xml'}
            fetch_response = await asyncio.to_thread(requests.get, fetch_url, params=fetch_params)
            fetch_response.raise_for_status()
            
            return self._parse_articles(fetch_response.text)
        except Exception as e:
            return [{"error": f"PubMed search failed: {e}"}]

    def _parse_articles(self, xml_content: str) -> List[Dict[str, str]]:
        root = ET.fromstring(xml_content)
        articles = []
        for article in root.findall('.//PubmedArticle'):
            title_elem = article.find('.//ArticleTitle')
            title = title_elem.text if title_elem is not None else "No title"
            
            abstract_elem = article.find('.//AbstractText')
            abstract = abstract_elem.text if abstract_elem is not None else "No abstract"
            
            pmid_elem = article.find('.//PMID')
            pmid = pmid_elem.text if pmid_elem is not None else "N/A"

            articles.append({
                "title": title,
                "abstract": abstract[:400] + "..." if len(abstract) > 400 else abstract,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
            })
        return articles
