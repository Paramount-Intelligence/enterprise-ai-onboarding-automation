import json
import os

def extract_onboarding_data(text_input):
    """
    Simulates an AI-based extraction of onboarding data from raw text.
    In a real scenario, this would call an LLM API (OpenAI/Google Gemini).
    """
    print("--- Simulating AI Extraction ---")
    
    # Mock AI response logic
    extracted_data = {
        "candidate_info": {
            "full_name": "Jane Doe",
            "email": "jane.doe@example.com",
            "role": "Senior Software Engineer",
            "department": "Engineering"
        },
        "equipment_requirements": {
            "laptop": "MacBook Pro 16\"",
            "monitor": "UltraWide 34\"",
            "peripherals": ["Mechanical Keyboard", "Wireless Mouse"]
        },
        "access_needs": ["GitHub", "Jira", "Slack", "AWS"],
        "onboarding_track": "Technical - Backend"
    }
    
    return json.dumps(extracted_data, indent=4)

if __name__ == "__main__":
    sample_text = "Jane Doe is joining as a Senior Software Engineer in Engineering. She needs a 16 inch MacBook Pro, a wide monitor, and access to GitHub and AWS."
    result = extract_onboarding_data(sample_text)
    print(result)
    
    # Save to a mock file
    os.makedirs("output", exist_ok=True)
    with open("output/extracted_data.json", "w") as f:
        f.write(result)
    print("\nResult saved to output/extracted_data.json")
