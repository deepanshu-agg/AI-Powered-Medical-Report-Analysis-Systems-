import os
import json
import requests
import asyncio
from typing import Dict, Any

class SerperTool:
    def __init__(self, api_key: str):
        self.name = "Web Search"
        self.description = "Performs a web search using Serper API to find relevant information."
        self.api_key = api_key

    async def run(self, query: str) -> Dict[str, Any]:
        if not self.api_key:
            return {"error": "SERPER_API_KEY is not configured."}
            
        url = "https://google.serper.dev/search"
        payload = json.dumps({"q": query})
        headers = {'X-API-KEY': self.api_key, 'Content-Type': 'application/json'}

        try:
            response = await asyncio.to_thread(requests.post, url, headers=headers, data=payload)
            response.raise_for_status()
            search_results = response.json()
            
            snippets = []
            if search_results.get("organic"):
                for result in search_results["organic"][:3]:
                    snippets.append(f"- {result.get('title', 'N/A')}: {result.get('snippet', 'N/A')}")
            return {"search_summary": "\n".join(snippets)}
        except Exception as e:
            return {"error": f"Web search failed: {e}"}
