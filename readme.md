# 🔍 Valid Person Finder: Agentic OSINT Pipeline

> **Note:** This tool was developed within a 2-hour window during the peak final exam season at FAST-NUCES. Despite the time constraint, it implements a full multi-agent architecture to meet all assessment requirements.

## 🚀 Overview
This tool is an intelligence-gathering pipeline designed to discover the names of company leaders using free, publicly available data. Built with a **Multi-Agent Agentic Framework**, it automates search query construction, source extraction, and cross-validation to find authentic professional details from sources like LinkedIn, company websites, and news outlets.

## 🧠 Agentic Architecture (Bonus Credit)
To earn full bonus marks, this project implements a multi-agent layer using **LangChain**:

* **Lead Researcher**: Autonomously generates smart search query variations (handling aliases like CEO to Chief Executive Officer) and identifies 5 distinct, authentic source URLs.
* **Verification Specialist**: Cross-validates the extracted name across multiple sources and autonomously assigns a confidence score based on data consistency.
* **Data Reporter**: Formats the final validated data into the strictly required JSON schema.

## 🛠️ Setup Instructions

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd Internship_Application
```

### 2. Configure Environment
Create a `.env` file in the root directory. API keys must be stored here and never hardcoded into the scripts.
```plaintext
GROQ_API_KEY=your_groq_api_key_here
LANGSEARCH_API_KEY=your_langsearch_api_key_here
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 📈 Usage

### Single Search
To run a single search for a specific company and designation:
```bash
python main.py
```

### Batch Testing
To run the pipeline against the provided test dataset (`test_data.csv`), use the batch processor:
```bash
python run_test.py
```
This will generate an `output.xlsx` containing the structured JSON results for all entries.

## 🎥 Demo Video
**Link:** [ https://drive.google.com/file/d/1xt990s17YmkmsymKzjRkOwvnM4r0DKEK/view?usp=sharing ]

*The 2-3 minute demo covers the end-to-end execution, a walkthrough of the multi-agent code structure, and the final structured output rendered on the test data.*

## 📄 Deliverables Checklist
* [x] **Query Construction**: Handles aliases and produces multiple query variations.
* [x] **Source Validation**: Cross-validates from at least two sources.
* [x] **Structured JSON**: Outputs `first_name`, `last_name`, `current_title`, `source_url`, and `confidence_score`.
* [x] **Agentic Framework**: Implements separate Researcher, Validator, and Reporter agents.