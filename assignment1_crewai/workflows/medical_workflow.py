import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Crew, Task, Process
from agents import MedicalAgents

class MedicalWorkflow:
    def __init__(self):
        self.agents = MedicalAgents()
        self.file_parser = self.agents.file_parser_agent()
        self.medical_interpreter = self.agents.medical_interpreter_agent()
        self.summarizer = self.agents.summarizer_agent()
        self.remedy_advisor = self.agents.remedy_advisor_agent()
        self.precaution_planner = self.agents.precaution_planner_agent()
        self.validator = self.agents.validator_agent()
    
    def create_tasks(self, file_path: str):
        parse_task = Task(
            description=f"""Extract comprehensive information from the medical report at: {file_path}
            
            REQUIRED INFORMATION TO EXTRACT:
            1. Patient Details: Name, age, gender, doctor name, test date
            2. All lab test results with their values and reference ranges
            3. Any symptoms or clinical findings mentioned
            4. Handle missing information gracefully (if any detail is not found, mark as "Not Available")
            
            FORMAT: Provide output as clear, structured data that other agents can easily use.""",
            agent=self.file_parser,
            expected_output="Structured patient information including demographics, all lab values with reference ranges, and any clinical findings"
        )
        
        interpret_task = Task(
            description="""Analyze the extracted lab results and provide medical interpretation:
            
            FOR EACH LAB VALUE:
            1. Compare with reference ranges
            2. Classify as: Normal, High, Low, or Critical
            3. Explain what each abnormal value might indicate medically
            
            IDENTIFY:
            - Normal results (reassuring findings)
            - Abnormal results (concerning findings)
            - Critical values requiring immediate attention
            - Possible medical conditions that fit the pattern
            
            IMPORTANT: This is preliminary analysis only - emphasize need for doctor consultation.
            Never provide definitive diagnoses, only suggest possibilities.""",
            agent=self.medical_interpreter,
            expected_output="Detailed analysis of each lab result with normal/abnormal classification and possible medical implications",
            context=[parse_task],
            dependencies=[parse_task]
        )
        
        summarize_task = Task(
            description="""Convert the medical analysis into simple, patient-friendly language:
            
            LANGUAGE REQUIREMENTS:
            - Use everyday words (avoid medical jargon)
            - Explain what each test checks for in simple terms
            - Make it easy for any person to understand
            
            CONTENT STRUCTURE:
            - What tests were done and why
            - Which results are normal (good news)
            - Which results are abnormal (what this might mean)
            - Overall health picture in simple terms
            
            CRITICAL: Include clear disclaimers that this is AI-generated information and 
            patients must consult their doctor for proper medical advice.""",
            agent=self.summarizer,
            expected_output="Patient-friendly explanation of lab results in simple language with appropriate disclaimers",
            dependencies=[interpret_task],
            context=[interpret_task]
        )
        
        remedy_task = Task(
            description="""Use web search to find safe, evidence-based home remedies and lifestyle suggestions:
            
            SEARCH FOR:
            - Safe, natural wellness practices (like drinking water, eating healthy foods)
            - Gentle lifestyle modifications (exercise, sleep, stress management)
            - Well-known supportive measures for common health concerns
            
            SAFETY REQUIREMENTS:
            - Only suggest widely accepted, safe remedies
            - Focus on general wellness support, not medical treatment
            - Avoid anything that could interfere with medical care
            - Include disclaimers that these are supportive measures only
            
            NEVER suggest: Specific medications, medical procedures, or unproven treatments""",
            agent=self.remedy_advisor,
            expected_output="List of safe, evidence-based home care suggestions with appropriate disclaimers",
            async_execution=True,
            context=[summarize_task],
            dependencies=[summarize_task]
        )
        
        precaution_task = Task(
            description="""Use web search to find safety precautions and follow-up recommendations:
            
            SEARCH FOR:
            - Safety guidelines for specific lab value abnormalities
            - When lab results require immediate medical attention
            - Follow-up schedules and monitoring recommendations
            - Warning signs that indicate emergency situations
            
            ASSESS URGENCY:
            - Identify if any lab values require immediate medical attention
            - Determine appropriate follow-up timeline
            - Highlight any critical or concerning findings
            
            PROVIDE:
            - General health and safety precautions
            - When to seek immediate medical care
            - Suggested follow-up schedule with healthcare provider
            - Warning signs to watch for
            
            IMPORTANT: Never provide specific medical instructions or prescribe treatments. 
            Always direct patients to consult their healthcare provider for medical decisions.""",
            agent=self.precaution_planner,
            expected_output="Safety precautions, urgency assessment, and follow-up recommendations",
            async_execution=True,
            context=[summarize_task],
            dependencies=[summarize_task]
        )
        
        validate_task = Task(
            description="""Validate medical information using PubMed research and create final report:
            
            VALIDATION PROCESS:
            1. Use PubMed to verify key medical interpretations and suggestions
            2. Check accuracy of lab value explanations
            3. Verify safety of recommended home care measures
            4. Document verified sources and what was confirmed
            
            FINAL REPORT FORMAT (Markdown):
            Create a professional, well-structured report with these sections:
            
            # Medical Lab Report Summary
            
            ## 📋 Patient Information
            - Name, Age, Gender
            - Doctor Name, Test Date
            - (Mark as "Not Available" if any details missing)
            
            ## 🔬 Lab Test Results
            - Clear table of all results with Normal/Abnormal status
            - Simple explanation of what each test checks
            
            ## 📊 What Your Results Mean
            - Normal findings (reassuring news)
            - Abnormal findings (explained simply)
            - Overall health picture
            
            ## ⚠️ Possible Health Conditions
            - Clear disclaimer about AI-generated possibilities
            - Emphasis on consulting doctor for proper diagnosis
            
            ## 🏠 Home Care Suggestions
            - Safe wellness practices
            - Lifestyle recommendations
            
            ## 🚨 Important Precautions
            - When to seek immediate care
            - Follow-up recommendations
            
            ## ✅ Verified Information Sources
            - What was verified through medical literature
            - PubMed sources used
            
            ## ⚠️ Important Disclaimers
            - AI-generated information warning
            - Requirement for doctor consultation
            
            FORMATTING RULES:
            - Use simple, patient-friendly language
            - No medical jargon
            - No model thinking or processing details
            - Professional appearance with proper markdown formatting""",
            agent=self.validator,
            expected_output="Complete, validated medical report in well-formatted markdown, containing ONLY the final patient-friendly content with verified sources and disclaimers, no AI thoughts or intermediate reasoning.",
            context=[parse_task, interpret_task, summarize_task, remedy_task, precaution_task],
            dependencies=[remedy_task, precaution_task]
        )
        
        return [parse_task, interpret_task, summarize_task, remedy_task, precaution_task, validate_task]
    
    def run_workflow(self, file_path: str):
        try:
            tasks = self.create_tasks(file_path)
            
            crew = Crew(
                agents=[
                    self.file_parser,
                    self.medical_interpreter, 
                    self.summarizer,
                    self.remedy_advisor,
                    self.precaution_planner,
                    self.validator
                ],
                tasks=tasks,
                #process=Process.sequential,
                verbose=True
            )
            
            result = crew.kickoff()
            
            return {
                "status": "success",
                "final_report": result,
                "workflow_completed": True
            }
            
        except Exception as e:
            return {
                "status": "error",
                "error_message": str(e),
                "workflow_completed": False
            }
