
# 🧠 AI-Powered Medical Report Analysis System

This project is a comprehensive **AI-driven system** designed to analyze complex medical lab reports and translate them into **simple, patient-friendly summaries**.

Developed for the course **“Generative AI Agents – Task Automation with LLM Reasoning (CSE3024)”**, this repository contains **two complete implementations**:

1. **Assignment 1:** A proof-of-concept multi-agent system built with the **CrewAI** framework.
2. **Assignment 2:** A production-ready system built using **Google’s Agent Development Kit (ADK)**, featuring persistent memory and advanced tools.

---

## 🎯 Project Objective

Patients often struggle to understand their **medical lab reports** because they contain complex medical terminology, abbreviations, and numerical data.

This project aims to solve that by creating an **AI-powered “medical translator”** that reads medical reports (PDFs) and produces clear, **human-readable summaries** that explain the test results and suggest safe, informative insights.

---

## ✨ Key Features

* 🧾 **PDF Report Parsing:** Extracts text and structured tables from medical PDF reports.
* 🤖 **Multi-Agent Workflow:** A team of AI agents (Parser, Interpreter, Summarizer, Validator, etc.) collaborates on analysis.
* 💬 **Patient-Friendly Summaries:** Translates complex results into simple, non-technical language.
* 🔍 **Evidence-Based Validation:** Uses trusted tools like **PubMed** and **Serper (Google Search)** for reliable medical references.
* 🧠 **Persistent Memory (V2):** Stores patient data in an **SQLite** database to recall past history and context.
* 🛠️ **Custom Tools (V2):** Includes `SymptomMapper` for detailed symptom understanding and `HealthLogger` for transparent tracking.
* 📄 **Dual Output:** Generates both a **Markdown summary** for patients and a **JSON file** for structured analytics.

---

## 🏗️ System Architecture

This project has **two implementations**, representing different development stages.

---

### 🔹 Assignment 1: Proof-of-Concept (CrewAI)

This version is an early prototype that demonstrates the **multi-agent concept** using the CrewAI framework.

#### **Workflow Overview**

1. A user uploads a **PDF medical report**.
2. The report is processed by six specialized agents sequentially or in parallel.
3. The system produces a **Markdown summary** explaining the findings.

#### **Agents Used**

1. File Parser Agent
2. Medical Interpreter Agent
3. Summarizer Agent
4. Remedy Advisor Agent
5. Precaution Planner Agent
6. Validator Agent

---

### 🔹 Assignment 2: Production-Ready System (Google ADK)

This version is built using **Google’s Agent Development Kit (ADK)** and focuses on scalability, intelligence, and reliability.

#### **Key Enhancements**

* 🧠 **Persistent Patient Memory:** Maintains a database of patients’ historical data for contextual insights.
* 🔧 **SymptomMapper Tool:** Deepens understanding of reported symptoms using AI reasoning.
* 📊 **HealthLogger:** Tracks every agent’s operation for auditability and debugging.
* ⚙️ **Asynchronous Execution:** Uses `asyncio` for faster, concurrent processing.

---

## 🛠️ Technology Stack

| Feature          | Assignment 1 (CrewAI) | Assignment 2 (Google ADK)   |
| ---------------- | --------------------- | --------------------------- |
| **Framework**    | `crewai`              | `google.generativeai` (ADK) |
| **Execution**    | Sequential / Parallel | Async (`asyncio`)           |
| **PDF Parsing**  | `pdfplumber`          | `pdfplumber`                |
| **Web Search**   | Serper API            | Serper API (Async)          |
| **Medical Data** | PubMed API            | PubMed API (Async)          |
| **Database**     | None                  | `sqlite3`                   |
| **Logging**      | `print` statements    | `loguru` (HealthLogger)     |
| **Env Config**   | `python-dotenv`       | `python-dotenv`             |

---

## 📂 Directory Structure

### **Assignment 1: CrewAI**

```
assignment1_crewai/
├── main.py
├── agents.py
├── medical_report_deepanshu.pdf
├── config/
│   ├── __init__.py
│   └── config.py
├── reports/
│   └── medical_summary_...md
├── tools/
│   ├── pdf_parser_tool.py
│   ├── pubmed_tool.py
│   └── serper_search_tool.py
└── workflows/
    └── medical_workflow.py
```

---

### **Assignment 2: Google ADK**

```
assignment2_google_adk/
├── main.py
├── agents.py
├── workflow.py
├── reporting.py
├── requirements.txt
├── config/
│   └── config.py
├── data/
│   ├── medical_report_deepanshu.pdf
│   └── patient_memory.db
├── logs/
│   └── health_workflow.log
├── memory/
│   └── simple_memory.py
├── reports/
│   ├── ..._analysis.json
│   └── ..._summary.md
└── tools/
    ├── health_logger_tool.py
    ├── pdf_parser_tool.py
    ├── pubmed_tool.py
    ├── serper_tool.py
    └── symptom_mapper_tool.py
```

---

## 🚀 Getting Started

### **1. Prerequisites**

* Python **3.10+**
* API access for:

  * Google (Gemini)
  * Serper
  * PubMed (optional)

---

### **2. Installation**

#### Clone the Repository

```bash
git clone https://github.com/your-username/medical-report-analysis.git
cd medical-report-analysis
```

#### For Assignment 1 (CrewAI)

```bash
pip install crewai python-dotenv pdfplumber requests
```

#### For Assignment 2 (Google ADK)

```bash
cd assignment2_google_adk
pip install -r requirements.txt
```

---

### **3. Environment Variables**

Create a `.env` file in the respective folder.

#### Assignment 1

```bash
GEMINI_API_KEY="YOUR_GOOGLE_GEMINI_API_KEY"
SERPER_API_KEY="YOUR_SERPER_API_KEY"
PUBMED_API_KEY="YOUR_PUBMED_API_KEY"
```

#### Assignment 2

```bash
GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
SERPER_API_KEY="YOUR_SERPER_API_KEY"
```

---

## ▶️ How to Run

### **Assignment 1 (CrewAI)**

```bash
cd assignment1_crewai
python main.py
```

* Enter the path to your medical report (or press Enter to use the sample file).
* The output summary will be saved in the `reports/` directory as a Markdown file.

---

### **Assignment 2 (Google ADK)**

```bash
cd assignment2_google_adk
python main.py
```

You will be asked to input:

* Patient Name
* Mobile Number
* Symptoms (comma-separated)
* PDF File Path
* Age & Gender (optional)

The system will:

1. Check if the patient exists in `patient_memory.db`.
2. Use previous history if available.
3. Generate two output files:

   * `reports/..._analysis.json`
   * `reports/..._summary.md`
4. Logs will be recorded in `logs/health_workflow.log`.

---

## 📋 Sample Output

The AI-generated **Markdown report** includes:

* **Patient Details:** Name, Age, Gender, Doctor
* **Lab Results Table:** Each test with its value, range, and interpretation
* **Summary:** Explains what results mean in simple terms
* **Precautions & Home Care:** Practical and safe recommendations
* **References:** PubMed links validating information
* **Disclaimer:** Clear notice that the report is not medical advice

---

## ⚠️ Medical Disclaimer

> This report is generated by an **AI-based system** for informational purposes only.
> It is **not a substitute for professional medical advice, diagnosis, or treatment**.
> Always consult a qualified healthcare provider regarding your medical condition.

---

## 🧾 License

This project was created as part of the **BML Munjal University (CSE3024)** coursework.
It is intended for **academic and educational use only**.

---

## 👨‍💻 Author

**Deepanshu Aggarwal (220660)**


---
