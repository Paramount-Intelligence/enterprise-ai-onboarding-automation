# Prompt Engineering Details

Prompt engineering is a core requirement of this solution (as outlined in `README.md` and `INSTRUCTIONS.md`). In the n8n automation, prompt design relies on strict structural instructions to ensure the LangChain AI agent consistently returns JSON payloads that downstream nodes can execute.

Below are the exact prompts used in the `Parse Onboarding Data` LangChain node in the workflow.

## System Prompt (Role & Format Enforcement)
**Instruction:**
> "You are a helpful assistant that extracts structured data from unstructured text. Always return valid JSON."

**Reasoning:**
This establishes the persona and strictly enforces the output format. Without the JSON constraint, the LLM might return conversational text (e.g., "Here is the data you requested..."), which would cause parsing errors in the subsequent Google Sheets and Slack routing steps.

## User Prompt (Data Extraction & Content Generation)
**Instruction:**
> "You are an onboarding data parser. Extract structured information from the following raw text and return a JSON object with these exact keys:
> - extracted_name: The employee's full name
> - department: The department they are joining
> - it_requirements: List of IT systems/tools they need access to
> - personal_email: Their email address
> - generated_welcome_email: A professional welcome email for the new hire
> 
> Raw Input:
> {{ $json.body.raw_text_input }}"

**Reasoning:**
This prompt performs double duty in a single API call to optimize speed and API costs:
1. **Extraction:** It pulls out explicit fields (`extracted_name`, `department`, `personal_email`).
2. **Decision Support:** It deduces implicit, role-based requirements (`it_requirements`).
3. **Drafting:** It generates contextual text (`generated_welcome_email`) tailored for the specific department the employee is joining, ensuring the communication is personalized without requiring a separate LLM node.

**Note:** In `starter/design-solution.md`, the high-level strategy behind this prompt design is also summarized under the **Prompt Engineering** section.
