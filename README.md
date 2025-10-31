# 🏥 AI-Powered Medical Report Analysis Systems

## 📋 Project Overview

This repository contains **two AI-powered medical report analysis systems** that transform complex PDF medical reports into easy-to-understand patient summaries. Both systems use Google's Gemini AI but with different architectures - one using CrewAI framework and another using custom async implementation.

### ✨ **What These Systems Do**
- 📄 **Parse PDF Reports**: Extract patient info and lab values automatically
- 🔬 **Smart Analysis**: Identify which results are normal vs concerning  
- 👥 **Patient-Friendly**: Explain medical jargon in simple terms
- 🏠 **Health Guidance**: Suggest safe home care and precautions
- ✅ **Medical Validation**: Verify information using medical research
- 📊 **Professional Reports**: Generate comprehensive medical summaries

---

## 🚀 Quick Start

### **What You Need**
- Python 3.12+
- Google Gemini API key ([Get one here](https://ai.google.dev/))
- A PDF medical report to analyze

### **Setup Instructions**

1. **Create API Key File**:
```bash
# Create .env file in root directory
echo "GEMINI_API_KEY=your_actual_api_key" > .env
```

2. **Choose Your System**:

#### **🤖 Option 1: CrewAI Multi-Agent System**
```bash
cd assignment1_crewai
source ../crewenv/Scripts/activate
pip install -r ../requirements_crew.txt
python main.py
# Just press Enter to use the sample report
```

#### **⚡ Option 2: Google ADK Async System**  
```bash
cd assignment2_google_adk
source adkenv/Scripts/activate
pip install -r requirements.txt
python main.py
# Enter patient details when prompted
```

---

## 🤖 Assignment 1: CrewAI Multi-Agent System

### **How It Works**
Uses 6 specialized AI agents that work together like a medical team:

1. **📄 File Parser** - Extracts data from PDF reports
2. **🔬 Medical Interpreter** - Analyzes lab results 
3. **👥 Patient Communicator** - Explains findings in simple terms
4. **🏠 Home Care Advisor** - Suggests safe remedies
5. **⚠️ Safety Planner** - Identifies warning signs
6. **✅ Medical Validator** - Checks information against research

### **What You Get**
- Comprehensive medical report in easy-to-read format
- Clear explanation of normal vs abnormal results
- Safe home care suggestions
- Important safety precautions
- Medical research validation

---

## ⚡ Assignment 2: Google ADK Async System

### **Key Features**
- **🏃 Super Fast**: Uses async processing for better performance
- **💾 Patient Memory**: Remembers patient history across visits
- **🎯 Smart Symptoms**: AI analyzes symptoms and urgency level
- **📊 Dual Reports**: Technical JSON + user-friendly summary

### **What Makes It Special**
- Tracks patients over time with database storage
- Provides urgency assessment (Low/Medium/High/Urgent)
- Faster processing with parallel operations
- Professional logging and monitoring

---

## 📋 Sample Output

Both systems generate professional medical reports like this:

```
# Medical Lab Report Summary

## 📋 Patient Information
- Name: Mr. Deepanshu Aggarwal
- Age: 19 years, Gender: M

## 🔬 Lab Results
| Test | Value | Status |
|------|-------|--------|
| C-Reactive Protein | 76.89 mg/L | ⚠️ High |
| Hemoglobin | 14.3 gm/dL | ✅ Normal |

## 📊 What This Means
Your C-Reactive Protein is high, which suggests inflammation 
in your body. This could indicate an infection...

## 🏠 What You Can Do
- Stay hydrated with plenty of water
- Get adequate rest (7-9 hours sleep)
- Eat nutritious foods...

## 🚨 When to See a Doctor
Contact your doctor if you experience...
```

---

## 🛠️ System Comparison

| Feature | CrewAI System | Google ADK System |
|---------|---------------|-------------------|
| **Best For** | Complex analysis, research validation | High-speed processing, patient tracking |
| **Speed** | Moderate | Very Fast |
| **Memory** | No patient history | Remembers patient data |
| **Reports** | Single detailed report | Two formats (technical + simple) |
| **Complexity** | Framework handles everything | Custom built for performance |

---

## 🔧 Troubleshooting

### **Common Issues**

**❌ "Missing API Key"**
- Make sure you created the `.env` file with your Gemini API key

**❌ "Module not found"**  
- Activate the virtual environment first
- Run `pip install -r requirements.txt`

**❌ "PDF not found"**
- Check the file path is correct
- Use the sample file: `medical_report_deepanshu.pdf`

**❌ "API request failed"**
- Check your internet connection
- Verify your API key is valid

---

## ⚠️ Important Medical Disclaimer

> **🚨 MEDICAL NOTICE**: These AI systems are for **educational purposes only**. 
> They are **NOT medical devices** and should **never replace professional medical advice**. 
> Always consult qualified healthcare providers for medical decisions.

---

## 📚 What's Inside

### **Assignment 1 Structure**
```
assignment1_crewai/
├── main.py                    # Run this to start
├── agents.py                  # AI agents definitions  
├── config/config.py          # Settings
├── tools/                    # PDF, web search, PubMed tools
├── workflows/                # Agent coordination
└── reports/                  # Generated summaries
```

### **Assignment 2 Structure**  
```
assignment2_google_adk/
├── main.py                    # Run this to start
├── agents.py                  # AI services
├── workflow.py               # Processing pipeline
├── data/patient_memory.db    # Patient database
├── tools/                    # Async processing tools
└── reports/                  # JSON + Markdown outputs
```

---

## 🌟 Key Features

✨ **Smart AI Analysis** - Understands complex medical reports  
🔒 **Safety First** - Multiple medical disclaimers and warnings  
📊 **Professional Output** - Hospital-quality report formatting  
🏃 **Fast Processing** - Efficient analysis in seconds  
💾 **Data Security** - All patient data stays on your computer  
🔍 **Research Backed** - Validates findings with medical literature  

---

## 🎓 Academic Project

**Developed by**: Deepanshu Aggarwal  
**Course**: Agents AI - Semester 7  
**Institution**: BMU B.Tech Program  

This project demonstrates advanced AI concepts including multi-agent systems, async programming, medical data processing, and patient safety considerations.

---

*Built with ❤️ for better healthcare through AI*