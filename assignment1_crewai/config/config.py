import os
from dotenv import load_dotenv

load_dotenv()

class CrewAIConfig:
    # API Keys
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    SERPER_API_KEY = os.getenv("SERPER_API_KEY")
    PUBMED_API_KEY = os.getenv("PUBMED_API_KEY")  
    
    # Gemini LLM Configuration
    MODEL_NAME = "gemini/gemini-2.5-flash" 
    MODEL_TEMPERATURE = 0.3
    
    # CrewAI Settings
    CREWAI_TELEMETRY = False
    
    # Report Configuration
    OUTPUT_FORMAT = "markdown"
    SAVE_REPORTS = True
    REPORTS_DIR = "./reports"
    
    # Agent Configuration
    AGENT_VERBOSE = True
    AGENT_MEMORY = True
    MAX_ITERATIONS = 3
    
    @classmethod
    def validate_config(cls):
        if not cls.GEMINI_API_KEY:
            raise ValueError("Missing GEMINI_API_KEY in environment variables")
        
        os.makedirs(cls.REPORTS_DIR, exist_ok=True)
        os.makedirs("./logs", exist_ok=True)
        
        return True
