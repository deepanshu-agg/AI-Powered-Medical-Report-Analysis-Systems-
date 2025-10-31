import requests
import os
from typing import Dict, Any
from dotenv import load_dotenv
from crewai.tools import BaseTool

load_dotenv()

class SerperSearchTool(BaseTool):
    name: str = "Serper Search"
    description: str = "Search web for medical information validation"
    
    def _run(self, query: str) -> Dict[str, Any]:
        api_key = os.getenv("SERPER_API_KEY")
        base_url = "https://google.serper.dev/search"
        if not api_key:
            return {"error": "SERPER_API_KEY not found", "results": []}
        
        if not query.strip():
            return {"error": "Empty query", "results": []}
        
        try:
            headers = {
                "X-API-KEY": api_key,
                "Content-Type": "application/json"
            }
            
            payload = {
                "q": query,
                "num": 5
            }
            
            response = requests.post(base_url, headers=headers, json=payload)
            
            if response.status_code == 200:
                data = response.json()
                results = []
                
                if "organic" in data:
                    for item in data["organic"][:3]:
                        results.append({
                            "title": item.get("title", ""),
                            "snippet": item.get("snippet", ""),
                            "link": item.get("link", "")
                        })
                
                return {"results": results, "status": "success"}
            else:
                return {"error": f"API error: {response.status_code}", "results": []}
                
        except Exception as e:
            return {"error": f"Search failed: {str(e)}", "results": []}
