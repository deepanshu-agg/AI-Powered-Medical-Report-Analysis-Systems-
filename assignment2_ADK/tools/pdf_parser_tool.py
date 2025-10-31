import pdfplumber
from pathlib import Path
from typing import Dict, Any, List

class PDFParserTool:
    def __init__(self):
        self.name = "PDF Parser"
        self.description = "Extracts text and tables from a medical PDF report."

    async def run(self, file_path: str) -> Dict[str, Any]:
        if not Path(file_path).exists():
            return {"error": f"File not found at path: {file_path}"}
        
        try:
            full_text = ""
            all_tables = []
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    # Extract raw text
                    page_text = page.extract_text()
                    if page_text:
                        full_text += page_text + "\n"
                    
                    # Extract tables from the page
                    tables = page.extract_tables()
                    if tables:
                        # Clean up tables by removing None values and empty rows
                        for table in tables:
                            clean_table = [
                                [cell.strip() if cell else "" for cell in row] 
                                for row in table if any(cell for cell in row)
                            ]
                            all_tables.append(clean_table)
            
            return {
                "raw_text": full_text.strip(),
                "tables": all_tables
            }
        except Exception as e:
            return {"error": f"Error during PDF processing: {e}"}

