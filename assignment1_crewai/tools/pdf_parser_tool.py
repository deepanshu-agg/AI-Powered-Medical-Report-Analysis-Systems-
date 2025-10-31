import pdfplumber
import os
from typing import Dict, Any
from crewai.tools import BaseTool

class PDFParserTool(BaseTool):
    name: str = "PDF Parser"
    description: str = "Extracts text and structured data from medical PDF reports"
    
    def _run(self, file_path: str) -> Dict[str, Any]:
        try:
            if not os.path.exists(file_path):
                return {"error": "File not found", "content": ""}
            
            if not file_path.lower().endswith('.pdf'):
                return {"error": "File is not a PDF", "content": ""}
            
            extracted_text = ""
            lab_values = []
            
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        extracted_text += page_text + "\n"
                        
                        tables = page.extract_tables()
                        for table in tables:
                            if table:
                                lab_values.extend(self._extract_lab_values(table))
            
            return {
                "content": extracted_text.strip(),
                "lab_values": lab_values,
                "page_count": len(pdf.pages),
                "file_size": os.path.getsize(file_path),
                "status": "success"
            }
            
        except Exception as e:
            return {
                "error": f"Error processing PDF: {str(e)}",
                "content": "",
                "lab_values": [],
                "status": "error"
            }
    
    def _extract_lab_values(self, table) -> list:
        lab_values = []
        for row in table:
            if row and len(row) >= 3:
                test_name = row[0]
                value = row[1] 
                reference = row[2] if len(row) > 2 else ""
                
                if test_name and value:
                    lab_values.append({
                        "test": str(test_name).strip(),
                        "value": str(value).strip(),
                        "reference": str(reference).strip()
                    })
        return lab_values
