import google.generativeai as genai
import json
from typing import List, Dict, Any

from tools.pdf_parser_tool import PDFParserTool
from tools.pubmed_tool import PubMedTool
from tools.symptom_mapper_tool import SymptomMapper
from tools.serper_tool import SerperTool

class MedicalAgents:
    def __init__(self, config):
        self.model = genai.GenerativeModel(config.MODEL_NAME)
        self.pdf_tool = PDFParserTool()
        self.pubmed_tool = PubMedTool()
        self.serper_tool = SerperTool(config.SERPER_API_KEY)
        self.symptom_mapper = SymptomMapper(self.model)

    async def file_parser_agent(self, pdf_path: str) -> Dict[str, Any]:
        parse_result = await self.pdf_tool.run(pdf_path)
        if "error" in parse_result:
            return parse_result
        
        raw_text = parse_result.get("raw_text", "")

        prompt = f"""
        You are a specialized medical data extraction expert. Your job is to carefully read the 
        medical report text below and structure all key information into a single, valid JSON object.

        Report Text to Analyze:
        ---
        {raw_text[:8000]} 
        ---

        REQUIRED JSON STRUCTURE:
        {{
            "patient_info": {{
                "name": "Extract patient's full name",
                "age": "Extract age in years",
                "gender": "Extract M or F"
            }},
            "report_info": {{
                "doctor_name": "Extract the doctor's name",
                "test_date": "Extract the date of the test or report"
            }},
            "lab_results": [
                {{
                    "test_name": "C-Reactive Protein",
                    "value": "76.89 mg/L",
                    "reference_range": "0-5 mg/L",
                    "status": "High"
                }}
            ]
        }}
        
        CRITICAL INSTRUCTIONS:
        - Go through the entire text and extract EVERY SINGLE lab test into the "lab_results" array.
        - For each lab result, determine its status (Normal, High, Low) by comparing the value to the reference range.
        - If any information is not found, use "Not Available".
        - Your entire output must be ONLY the valid JSON object. Do not include any other text, comments, or markdown formatting.
        """
        response = await self.model.generate_content_async(prompt)
        
        return {"parsed_data_json": response.text, "raw_text": raw_text}


    async def medical_interpreter_agent(self, parsed_data_json: str, raw_text: str, symptom_analysis: Dict[str, Any], patient_history: List[Dict]) -> str:
        
        prompt = f"""
        You are a medical laboratory specialist. Your role is to carefully review the provided medical data and provide a detailed medical interpretation.
        Your primary source of truth should be the FULL RAW TEXT of the report. Use the structured JSON as a helpful guide for lab values.

        CONTEXT:
        - Patient's current report (FULL RAW TEXT): {raw_text}
        - AI's attempt to structure the data (GUIDE ONLY): {parsed_data_json}
        - AI-driven symptom analysis: {symptom_analysis}
        - Patient's past reports summary (if any): {patient_history}

        For each lab value found in the full text and structured data:
        1. Compare it with the reference range.
        2. Classify it as: Normal, High, Low, or Critical.
        3. Explain what each abnormal value might medically indicate.
        
        Based on your comprehensive analysis, identify:
        - Normal results (reassuring findings).
        - Abnormal results (concerning findings).
        - Possible medical conditions that fit the overall pattern of results and symptoms.
        
        IMPORTANT: This is a preliminary analysis. Emphasize that the patient MUST consult their doctor for a proper diagnosis.
        """
        response = await self.model.generate_content_async(prompt)
        return response.text

    async def summarizer_agent(self, interpretation: str) -> str:
        prompt = f"""
        You are a medical communication expert who translates complex medical information into simple, clear language. 
        Task: Convert the following medical interpretation into a simple, patient-friendly summary.
        
        Medical Interpretation to Summarize:
        ---
        {interpretation}
        ---

        Your summary must include:
        - Which results are normal (the good news).
        - Which results are abnormal and what this might mean in simple terms.
        - The overall health picture.
        
        CRITICAL: Use everyday words and avoid all medical jargon. You must include a clear disclaimer that this is 
        AI-generated information and the patient must consult their doctor.
        """
        response = await self.model.generate_content_async(prompt)
        return response.text

    async def remedy_advisor_agent(self, summary: str) -> str:
        search_query = f"safe home remedies and lifestyle suggestions for symptoms related to: {summary[:100]}"
        search_results = await self.serper_tool.run(search_query)

        prompt = f"""
        You are a wellness specialist. Based on the web search results, suggest safe home remedies and lifestyle modifications.

        Web Search Results:
        ---
        {search_results.get('search_summary', 'No search results found.')}
        ---
        
        Provide a list of safe, natural wellness practices and gentle lifestyle modifications.
        SAFETY REQUIREMENTS: Only suggest widely accepted, safe remedies. Focus on general wellness support, not medical treatment. 
        NEVER suggest specific medications. Always include a disclaimer.
        """
        response = await self.model.generate_content_async(prompt)
        return response.text

    async def precaution_planner_agent(self, summary: str) -> str:
        search_query = f"safety precautions and follow-up recommendations for health summary: {summary[:100]}"
        search_results = await self.serper_tool.run(search_query)

        prompt = f"""
        You are a healthcare safety specialist. Based on the web search results, provide a list of safety precautions and recommendations.

        Web Search Results:
        ---
        {search_results.get('search_summary', 'No search results found.')}
        ---
        
        Your response should include:
        - General health and safety precautions.
        - A list of warning signs that indicate when to seek immediate medical care.
        - The importance of a follow-up schedule with a doctor.
        
        IMPORTANT: Never provide specific medical instructions. Always direct the patient to consult their doctor.
        """
        response = await self.model.generate_content_async(prompt)
        return response.text

    def _format_pubmed_results(self, search_results: List[Dict[str, Any]]) -> str:
        if not search_results or all("error" in r for r in search_results):
            return "No relevant PubMed research articles were found for validation."
        
        formatted_string = "The following research was found:\n"
        for i, article in enumerate(search_results, 1):
            if "error" not in article:
                formatted_string += f"\nArticle {i}:\n"
                formatted_string += f"- Title: {article.get('title', 'N/A')}\n"
                formatted_string += f"- URL: {article.get('url', 'N/A')}\n"
                formatted_string += f"- Abstract Summary: {article.get('abstract', 'N/A')[:300]}...\n"
        return formatted_string

    async def validator_agent(self, interpretation: str, remedies: str, precautions: str) -> Dict[str, Any]:
        claim = f"Medical interpretation linking lab results to potential conditions: {interpretation[:200]}"
        search_results_data = await self.pubmed_tool.run(claim, max_results=2)
        
        readable_search_summary = self._format_pubmed_results(search_results_data)

        prompt = f"""
        You are a medical research specialist. Your task is to validate the provided medical analysis against the PubMed research abstracts.

        Medical Analysis to Validate:
        - Interpretation: {interpretation}
        - Suggested Remedies: {remedies}
        - Suggested Precautions: {precautions}

        PubMed Research Abstracts:
        ---
        {readable_search_summary}
        ---

        VALIDATION PROCESS:
        1. Review the key medical interpretations and check if they are supported by the literature.
        2. Verify the safety and evidence basis for the recommended home care measures.
        3. Write a final validation summary that addresses accuracy, safety, and scientific backing.
        4. Your summary MUST mention that it was cross-referenced with PubMed literature.
        """
        response = await self.model.generate_content_async(prompt)
        return {"validation_summary": response.text, "sources": search_results_data}

