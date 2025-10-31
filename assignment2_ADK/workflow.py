import asyncio
from datetime import datetime
from typing import Dict, Any

from config.config import ADKConfig
from agents import MedicalAgents
from memory.simple_memory import PatientMemory
from tools.health_logger_tool import HealthLogger

class MedicalWorkflow:
    def __init__(self):
        self.config = ADKConfig()
        self.config.validate_config()
        self.agents = MedicalAgents(self.config)
        self.memory = PatientMemory(self.config.DB_PATH)
        self.logger = HealthLogger(self.config.LOG_FILE)

    async def run(self, user_input: Dict[str, Any]) -> Dict[str, Any]:
        start_time = datetime.now()
        self.logger.log("Workflow started", user_input)

        patient_id = f"{user_input['name'].replace(' ', '_')}_{user_input['mobile_number']}"
        patient_record = self.memory.get_patient(patient_id)
        patient_history = patient_record["report_history"] if patient_record else []
        self.logger.log(f"Patient check complete. Returning patient: {patient_record is not None}")

        parse_result = await self.agents.file_parser_agent(user_input['pdf_path'])
        if "error" in parse_result:
            return parse_result
        self.logger.log("File parsing complete")

        symptom_analysis = await self.agents.symptom_mapper.run(user_input['symptoms'], patient_history)
        if "error" in symptom_analysis:
            return symptom_analysis
        self.logger.log("Symptom mapping complete", symptom_analysis)

        interpretation = await self.agents.medical_interpreter_agent(
            parsed_data_json=parse_result['parsed_data_json'],
            raw_text=parse_result['raw_text'], 
            symptom_analysis=symptom_analysis,
            patient_history=patient_history
        )
        self.logger.log("Medical interpretation complete")

        summary = await self.agents.summarizer_agent(interpretation)
        self.logger.log("Patient summary complete")

        remedy_task = self.agents.remedy_advisor_agent(summary)
        precaution_task = self.agents.precaution_planner_agent(summary)
        remedies, precautions = await asyncio.gather(remedy_task, precaution_task)
        self.logger.log("Parallel tasks (remedies and precautions) complete")

        validation = await self.agents.validator_agent(interpretation, remedies, precautions)
        self.logger.log("Validation complete")
        
        end_time = datetime.now()
        duration = str(end_time - start_time)

        final_report = {
            "patient_info": user_input,
            "symptom_analysis": symptom_analysis,
            "parsed_report_data": parse_result['parsed_data_json'],
            "medical_interpretation": interpretation,
            "patient_summary": summary,
            "home_remedies": remedies,
            "precautions": precautions,
            "validation": validation,
            "workflow_metadata": {
                "start_time": start_time.isoformat(),
                "end_time": end_time.isoformat(),
                "duration": duration
            }
        }
        
        self.memory.save_report(patient_id, user_input, final_report)
        self.logger.log("Final report saved to memory")
        
        return final_report

