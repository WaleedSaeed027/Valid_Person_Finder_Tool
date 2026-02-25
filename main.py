import os
from tools import search_tool
from agents import researcher, validator, reporter

def run_valid_person_finder(company, designation):
    print(f"--- 🚀 Starting Pipeline for {company} ---")
    
    # Smart Query Construction (Requirement #35)
    query = f"{company} {designation} official leadership LinkedIn profile"
    raw_data = search_tool.run(query)
    
    # 1. Step: Research
    print("🔍 Researcher is analyzing sources...")
    research_report = researcher.invoke({
        "search_results": raw_data, 
        "company": company, 
        "designation": designation
    })
    with open("researcher.txt", "w") as f: f.write(research_report)

    # 2. Step: Validate
    print("⚖️ Validator is cross-checking facts...")
    validation_report = validator.invoke({
        "research_report": research_report, 
        "company": company, 
        "designation": designation
    })
    with open("validator.txt", "w") as f: f.write(validation_report)

    # 3. Step: Report
    print("📊 Reporter is generating final JSON...")
    final_json = reporter.invoke({"validation_report": validation_report})
    with open("reporter.txt", "w") as f: f.write(final_json)

    return final_json

if __name__ == "__main__":
    # Test Data: NVIDIA CEO
    company = input("Enter the company name: ")
    designation = input("Enter the designation: ")
    result = run_valid_person_finder(company, designation)
    print("\n✅ FINAL STRUCTURED OUTPUT:")
    print(result)	
