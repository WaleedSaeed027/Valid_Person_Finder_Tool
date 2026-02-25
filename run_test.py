import pandas as pd
import json
import time
import os
# Import your logic from main.py
from main import run_valid_person_finder

def run_batch_test(input_file, output_file):
    # Load the test data from your new csv
    df = pd.read_csv(input_file)
    
    # Standardize column names
    df.columns = df.columns.str.strip()
    
    # Map columns based on your file: 'Company Name' and 'Title'
    company_col = 'Company Name'
    designation_col = 'Title'

    if company_col not in df.columns or designation_col not in df.columns:
        print(f"❌ Error: Required columns not found. Found: {list(df.columns)}")
        return

    results = []
    print(f"🚀 Starting Batch Test for {len(df)} entries...")

    for index, row in df.iterrows():
        company = str(row[company_col]).strip()
        designation = str(row[designation_col]).strip()
        
        print(f"\n--- [Row {index + 1}/{len(df)}] Processing: {company} | {designation} ---")
        
        try:
            # Execute your multi-agent pipeline
            json_output = run_valid_person_finder(company, designation)
            
            # Extract JSON from output (handles potential markdown blocks)
            json_start = json_output.find('{')
            json_end = json_output.rfind('}') + 1
            if json_start != -1 and json_end != -1:
                clean_json = json_output[json_start:json_end]
                data = json.loads(clean_json)
            else:
                raise ValueError("No JSON object found in output")
                
            results.append(data)
            
        except Exception as e:
            print(f"⚠️ Handled scenario for {company}: {e}")
            results.append({
                "first_name": "N/A",
                "last_name": "N/A",
                "current_title": designation,
                "source_url": "No result found",
                "confidence_score": 0.0
            })
        
        # 2 second pause to satisfy Rate Limiting requirements
        time.sleep(2)

    # Save final results to output.xlsx
    output_df = pd.DataFrame(results)
    output_df.to_excel(output_file, index=False)
    print(f"\n✅ Batch test complete! Results saved to {output_file}")

if __name__ == "__main__":
    input_filename = "test_data.csv" 
    if os.path.exists(input_filename):
        run_batch_test(input_filename, "output.xlsx")
    else:
        print(f"❌ Error: {input_filename} not found.")