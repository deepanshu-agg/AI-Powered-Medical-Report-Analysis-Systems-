import requests
import xml.etree.ElementTree as ET
from typing import Dict, Any, List
from crewai.tools import BaseTool

class PubMedTool(BaseTool):
    name: str = "PubMed Search"
    description: str = "Search PubMed for medical literature validation"
    
    def _run(self, query: str) -> Dict[str, Any]:
        base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
        if not query.strip():
            return {"error": "Empty query", "articles": []}
        
        try:
            search_results = self._search_pubmed(query, base_url)
            if not search_results:
                return {"articles": [], "status": "no_results"}
            
            articles = self._fetch_article_details(search_results[:3])
            return {"articles": articles, "status": "success"}
            
        except Exception as e:
            return {"error": f"PubMed search failed: {str(e)}", "articles": []}
    
    def _search_pubmed(self, query: str, base_url: str) -> List[str]:
        search_url = f"{base_url}/esearch.fcgi"
        params = {
            "db": "pubmed",
            "term": query,
            "retmax": 5,
            "retmode": "xml"
        }
        
        response = requests.get(search_url, params=params)
        if response.status_code != 200:
            return []
        
        root = ET.fromstring(response.content)
        id_list = root.find("IdList")
        
        if id_list is None:
            return []
        
        return [id_elem.text for id_elem in id_list.findall("Id")]
    
    def _fetch_article_details(self, pubmed_ids: List[str]) -> List[Dict[str, str]]:
        if not pubmed_ids:
            return []
        
        fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        params = {
            "db": "pubmed",
            "id": ",".join(pubmed_ids),
            "retmode": "xml"
        }
        
        response = requests.get(fetch_url, params=params)
        if response.status_code != 200:
            return []
        
        articles = []
        root = ET.fromstring(response.content)
        
        for article in root.findall(".//PubmedArticle"):
            title_elem = article.find(".//ArticleTitle")
            abstract_elem = article.find(".//AbstractText")
            
            title = title_elem.text if title_elem is not None else "No title"
            abstract = abstract_elem.text if abstract_elem is not None else "No abstract"
            
            articles.append({
                "title": title[:200],
                "abstract": abstract[:300]
            })
        
        return articles
