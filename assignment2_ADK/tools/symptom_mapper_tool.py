import google.generativeai as genai
import json
from typing import Dict, List, Any, Optional

class SymptomMapper:
    def __init__(self, model: genai.GenerativeModel):
        self.name = "Symptom Mapper"
        self.description = "A custom tool to analyze symptoms using an LLM and map them to potential conditions."
        self.model = model

    async def run(self, symptoms: List[str], patient_history: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        prompt = f"""
        Analyze the following patient symptoms and provide a structured analysis.
        
        Patient Symptoms: {", ".join(symptoms)}
        
        Patient History (previous reports): {json.dumps(patient_history, indent=2) if patient_history else "No history available."}

        Based on the symptoms and history, provide the following in a VALID JSON format:
        1. "possible_conditions": A list of 3-5 potential medical conditions, from most to least likely.
        2. "urgency_level": Classify the urgency as "Low", "Medium", "High", or "Urgent".
        3. "reasoning": A brief, one-sentence explanation for your analysis.
        
        CRITICAL: Respond with ONLY the valid JSON object. Do not include any other text or markdown formatting.
        Example Response:
        {{
            "possible_conditions": ["Acute Gastritis", "Gastroenteritis", "Food Poisoning"],
            "urgency_level": "Medium",
            "reasoning": "The combination of stomach pain and nausea, without severe red flags, suggests a moderate urgency for consultation."
        }}
        """
        try:
            response = await self.model.generate_content_async(prompt)
            cleaned_response = response.text.strip().replace("```json", "").replace("```", "")
            return json.loads(cleaned_response)
        except (json.JSONDecodeError, Exception) as e:
            return {"error": f"Failed to get a valid analysis from AI: {e}"}
