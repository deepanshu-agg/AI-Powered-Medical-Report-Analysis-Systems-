import asyncio
from datetime import datetime
from config.config import ADKConfig
from workflow import MedicalWorkflow
from reporting import ReportGenerator

async def main():
    print("\n--- Initializing Google ADK Medical Workflow System ---")
    try:
        config = ADKConfig()
        config.validate_config()
        workflow = MedicalWorkflow()
        report_generator = ReportGenerator(config)
    except Exception as e:
        print(f"[Error] Initialization failed: {e}")
        return

    print("\nPlease provide patient details for analysis:")
    user_input = {
        "name": input("- Patient Name: "),
        "mobile_number": input("- Mobile Number: "),
        "symptoms": [s.strip() for s in input("- Symptoms (comma-separated): ").split(',')],
        "pdf_path": input("- Path to Medical PDF Report: "),
        "age": input("- Age (optional): "),
        "gender": input("- Gender (optional): ")
    }
    
    print("\n--- Starting medical analysis... This may take a moment. ---")
    
    # Run the complete agent workflow
    result = await workflow.run(user_input)

    if "error" in result:
        print(f"\n[Error] Workflow failed: {result['error']}")
        return

    # Create a unique file prefix and pass it to the save_reports function.
    file_prefix = f"{user_input['name'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    report_generator.save_reports(result, file_prefix)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nProcess interrupted by user. Exiting.")

