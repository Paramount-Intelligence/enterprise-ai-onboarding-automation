import json
import os
from openai import OpenAI
from pydantic import BaseModel, Field

# Ensure you have your API key set as an environment variable
# os.environ["OPENAI_API_KEY"] = "your-api-key"
client = OpenAI()

# Define the structured output expected from the LLM
class OnboardingExtraction(BaseModel):
    first_name: str
    last_name: str
    start_date_iso: str = Field(description="Start date formatted as YYYY-MM-DD")
    normalized_job_title: str
    department: str
    recommended_software_access: list[str] = Field(description="List of software tools the user likely needs access to based on role")
    requires_manual_hr_review: bool = Field(description="True if any crucial information is missing or ambiguous")

def extract_onboarding_data(form_payload: str) -> str:
    """
    Mock function representing the extraction step in the automation pipeline.
    This takes messy form input and uses OpenAI to return clean, structured JSON.
    """
    system_prompt = (
        "You are an HR Operations AI Assistant. Your job is to extract, normalize, "
        "and deduce onboarding requirements from messy intake data."
    )
    
    user_prompt = f"Analyze the following new hire submission and extract the fields:\n\n{form_payload}"
    
    try:
        response = client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format=OnboardingExtraction,
        )
        
        # The parsed response is a Pydantic object, which we convert to JSON
        structured_data = response.choices[0].message.parsed
        return structured_data.model_dump_json(indent=2)
        
    except Exception as e:
        return json.dumps({"error": str(e), "requires_manual_hr_review": True})

# --- Example Usage --- #
if __name__ == "__main__":
    messy_input = """
    Name: Johnathon Doe
    Start: Next monday (oct 14th)
    Role: Sr. Frontend React Developer
    Dept: Engineering
    Notes: He doesn't have a personal email listed yet. Needs a macbook.
    """
    
    print("Processing payload...")
    result = extract_onboarding_data(messy_input)
    print("\nExtraction Result:")
    print(result)
