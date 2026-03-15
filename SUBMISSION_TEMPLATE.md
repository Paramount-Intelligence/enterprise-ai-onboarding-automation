# Candidate Submission Template

## Candidate Information
- Full Name: Adeeb Ur Rahman
- Email: adeeb.ur.rahman@example.com (Placeholder, to be updated by user)
- LinkedIn or Portfolio: (To be updated by user)
- Submission Date: (To be updated by user)

## Overview
This solution presents an AI-driven orchestration workflow for enterprise onboarding. Through an n8n (or Zapier) scaffold and OpenAI API integrations, it automates the intake parsing, standardizes employee data into a central record (Google Sheets), routes specific access requirements to IT via Slack, generates a summary for the hiring manager, and authors a personalized welcome email for the new hire. It requires no complex custom coding beyond an LLM API block and webhook listeners.

## Task 1: AI-Powered Automation Design

### Workflow Logic
1. Form intake via Webhook.
2. Structure and normalize payload via LLM.
3. Centralize data in Google Sheets.
4. Generate custom Slack notifications for HR, managers, and IT.
5. Generate and dispatch a custom welcome email for the new hire.

### Where AI Is Used
- **Classification & Document Processing**: Normalizing intake text (e.g., job titles, dates). Extracting fields from attached PDFs if required.
- **Workflow decision logic**: Deducing required software access based on job title and department.
- **Automatic drafting**: Generating personalized welcome communications for the new hire.
- **Recommendations or personalization**: Tailoring instructions based on location and role.

### Prompt Engineering
We utilize **Structured Outputs (JSON constraints)**. This guarantees the LLM returns executable JSON payloads mapped strictly to downstream variables inside the automation tool, rather than returning conversational, difficult-to-parse text. Persona patterns ("You are an HR Operations AI Assistant") are combined with variable instruction placeholders (`{job_title}`, `{location}`).

### Data Flow and Integrations
- **Automation platform**: n8n (Orchestrator).
- **Google Workspace**: Google Sheets acts as the lightweight HRIS or "source of truth", and Gmail is used to email the new hire.
- **AI Processing**: OpenAI API.
- **Slack**: For directing notifications and required actions to internal teams.

### Business Impact
- **Efficiency & HR time savings**: Replaces manual copy-pasting from intake forms into trackers and emails.
- **Accuracy**: Reduces human error during data transposition. Standardized IT access requests reduce bottlenecks.
- **Personalization & New hire experience**: Ensures consistent, day-one readiness and personalized comms before the new hire ever steps foot in the office.

## Task 2: Implementation Demo

### Demo Type
- n8n Scaffold JSON (mock)
- Node/Python extraction script (mock)
- Architecture Diagram (Mermaid)

### Files Included
- `starter/design-solution.md`
- `starter/diagrams/architecture.md`
- `starter/code/mock_extraction.py`
- `starter/workflows/n8n_scaffold.json`

### Flow of Data
Input from Form -> Webhook in n8n -> Basic Validation -> OpenAI Node (Clean & Enforce Structure) -> Airtable/Google Sheets (Record Commit) -> Branch into Slack Notifications (Teams) & Email (New Hire).

### Pain Points Solved
It solves the "black hole" of onboarding where managers, IT, and new hires feel disconnected. By automatically routing structured alerts directly based on AI-parsed roles, everyone acts on clean data immediately.

## Assumptions
- The intake form provides at minimum a Name, Job Title, and Department.
- Slack channels `#hr-alerts` and `#it-requests` already exist.

## Setup Instructions
The deliverables are conceptual markdown and mock structures. You can import the `n8n_scaffold.json` file into n8n via copy-pasting to view the node relationships. Run `mock_extraction.py` with an `OPENAI_API_KEY` set locally to test the Pydantic structured output.

## Optional Notes
Anything else you want us to know.
