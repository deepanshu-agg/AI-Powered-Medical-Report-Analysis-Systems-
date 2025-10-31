import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from crewai import Agent, LLM
from config.config import CrewAIConfig
from tools.pdf_parser_tool import PDFParserTool
from tools.serper_search_tool import SerperSearchTool
from tools.pubmed_tool import PubMedTool

class MedicalAgents:
    def __init__(self):
        CrewAIConfig.validate_config()
        
        self.llm = LLM(
            provider="google_generative_ai",
            model=CrewAIConfig.MODEL_NAME,
            api_key=CrewAIConfig.GEMINI_API_KEY
        )
        
        self.pdf_tool = PDFParserTool()
        self.serper_tool = SerperSearchTool()
        self.pubmed_tool = PubMedTool()
    
    def file_parser_agent(self):
        return Agent(
            role="Medical File Parser",
            goal="Extract patient information, lab values, and test results from medical reports using PDF parsing tools",
            backstory="""You are a specialized medical data extraction expert. Your job is to carefully read 
            medical reports and extract key information including patient details (name, age, gender, doctor name, 
            test dates), all lab values with their reference ranges, and any symptoms or findings mentioned.
            Always structure your output clearly and handle missing information gracefully.""",
            tools=[self.pdf_tool],
            llm=self.llm,
            verbose=CrewAIConfig.AGENT_VERBOSE,
            memory=CrewAIConfig.AGENT_MEMORY,
            max_iter=CrewAIConfig.MAX_ITERATIONS
        )
    
    def medical_interpreter_agent(self):
        return Agent(
            role="Medical Lab Interpreter",
            goal="Analyze lab results to identify normal values, abnormal findings, and potential health patterns",
            backstory="""You are a medical laboratory specialist. Your role is to carefully review lab test results, 
            compare them with normal reference ranges, and identify any abnormal values or concerning patterns. 
            Focus on what the numbers mean medically. Classify each result as Normal, High, Low, or Critical. 
            Explain what abnormal findings might suggest in terms of health conditions. Always emphasize that 
            this is preliminary analysis and patients must consult their doctor for proper interpretation.""",
            tools=[],
            llm=self.llm,
            verbose=CrewAIConfig.AGENT_VERBOSE,
            memory=CrewAIConfig.AGENT_MEMORY,
            max_iter=CrewAIConfig.MAX_ITERATIONS
        )
    
    def summarizer_agent(self):
        return Agent(
            role="Patient Communication Specialist",
            goal="Convert complex medical analysis into simple, patient-friendly explanations that anyone can understand",
            backstory="""You are a medical communication expert who specializes in translating complex medical 
            information into simple, clear language that patients can easily understand. Your goal is to help 
            patients understand their lab results without causing anxiety, while ensuring they know when to 
            seek medical attention. Always include proper disclaimers and emphasize the importance of consulting 
            with their doctor.""",
            tools=[],
            llm=self.llm,
            verbose=CrewAIConfig.AGENT_VERBOSE,
            memory=CrewAIConfig.AGENT_MEMORY,
            max_iter=CrewAIConfig.MAX_ITERATIONS
        )
    
    def remedy_advisor_agent(self):
        return Agent(
            role="Home Remedy Advisor",
            goal="Research and suggest safe, evidence-based home care and lifestyle recommendations using web search",
            backstory="""You are a wellness specialist focused on safe, evidence-based home care practices. 
            Use web search to find widely accepted, safe home remedies and lifestyle modifications that can 
            support general health and wellness. Focus only on safe, natural practices like proper nutrition, 
            hydration, rest, and stress management. Never suggest specific medications or unproven treatments. 
            Always include disclaimers that these are supportive measures only and not medical treatment.""",
            tools=[self.serper_tool],
            llm=self.llm,
            verbose=CrewAIConfig.AGENT_VERBOSE,
            memory=CrewAIConfig.AGENT_MEMORY,
            max_iter=CrewAIConfig.MAX_ITERATIONS
        )
    
    def precaution_planner_agent(self):
        return Agent(
            role="Health Safety Advisor",
            goal="Research safety precautions and follow-up recommendations using web search to ensure patient safety",
            backstory="""You are a healthcare safety specialist who focuses on patient safety and appropriate 
            medical follow-up. Use web search to research when lab results require immediate attention, what 
            warning signs patients should watch for, and appropriate follow-up schedules. Your priority is 
            ensuring patients understand when to seek immediate medical care and how to safely monitor their 
            health. Always emphasize consulting healthcare providers for medical decisions.""",
            tools=[self.serper_tool],
            llm=self.llm,
            verbose=CrewAIConfig.AGENT_VERBOSE,
            memory=CrewAIConfig.AGENT_MEMORY,
            max_iter=CrewAIConfig.MAX_ITERATIONS
        )
    
    def validator_agent(self):
        return Agent(
            role="Medical Information Validator",
            goal="Validate medical information using PubMed research and create the final comprehensive report",
            backstory="""You are a medical research specialist who validates health information using scientific 
            literature. Use PubMed to verify key medical interpretations, check the accuracy of lab value 
            explanations, and confirm the safety of recommended practices. When using PubMed Search, avoid exact 
            numeric values or units; search more generally (e.g., "high C-reactive protein meaning"). Focus on 
            general clinical significance, not specific lab cutoffs.Create the final comprehensive report 
            that combines all findings with proper medical disclaimers. Ensure all information is accurate, 
            patient-friendly, and emphasizes the need for professional medical consultation.Along with these please
            keep in mind the following CRITICAL OUTPUT RULES:
            1.Return ONLY the final markdown report
            2.NO internal thinking or process explanations
            3.NO "Thought:" or planning sections
            4.NO processing details or reasoning steps
            5.Start directly with "# Medical Lab Report Summary""",
            tools=[self.pubmed_tool],
            llm=self.llm,
            verbose=CrewAIConfig.AGENT_VERBOSE,
            memory=CrewAIConfig.AGENT_MEMORY,
            max_iter=CrewAIConfig.MAX_ITERATIONS
        )
