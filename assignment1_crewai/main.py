import sys
import os
import json
from datetime import datetime
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from workflows.medical_workflow import MedicalWorkflow

class MedicalReportApp:
    def __init__(self):
        self.workflow = MedicalWorkflow()
    
    def get_file_input(self):
        file_path = input("Enter PDF file path (or press Enter for default): ").strip()
        
        if not file_path:
            file_path = "medical_report_deepanshu.pdf"
        
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            return None
        
        return file_path
    
    def save_report(self, report_content):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"medical_summary_{timestamp}.md"
        
        os.makedirs("reports", exist_ok=True)
        filepath = os.path.join("reports", filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(str(report_content))
        
        return filepath
    
    def run(self):
        try:
            file_path = self.get_file_input()
            if not file_path:
                return
            
            result = self.workflow.run_workflow(file_path)
            
            if result["status"] == "success":
                saved_path = self.save_report(result["final_report"])
                print(f"Report saved: {saved_path}")
                return result
            else:
                print(f"Error: {result.get('error_message', 'Unknown error')}")
                return None
                
        except Exception as e:
            print(f"Application error: {str(e)}")
            return None

if __name__ == "__main__":
    app = MedicalReportApp()
    app.run()
