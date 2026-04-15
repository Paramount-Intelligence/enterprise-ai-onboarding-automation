# Task 1: AI Onboarding Automation Architecture

## 🏗️ System Overview
The goal of this architecture is to transform a fragmented, manual HR onboarding process into a unified, autonomous pipeline. By utilizing **n8n** as an orchestration layer, the system bridges the gap between unstructured intake (Google Forms) and structured records (Airtable).

## 🧩 Architectural Components
1. **Intake Layer (Google Forms/Sheets):** Acts as the primary trigger. Captures candidate data and document URLs (Offer Letters/CVs).
2. **Orchestration Layer (n8n):** Manages the logic flow, data transformation, and error handling.
3. **Reasoning Layer (Groq LLM):** Powered by **Llama-3.1-70B**, this "brain" performs:
   - **Entity Extraction:** Standardizing job titles and department names.
   - **Validation:** Cross-referencing roles against departments.
   - **Content Generation:** Drafting personalized 7-day plans and emails.
4. **Data Layer (Airtable):** Serves as the HR "Source of Truth" for tracking onboarding progress.
5. **Communication Layer (Gmail API):** Delivers automated, professional responses to successful hires.

## 🧠 Prompt Engineering Strategy
I utilized a **System/User Role Separation** strategy to ensure high-reliability outputs:
- **System Instructions:** Enforced strict JSON output schemas and defined clear "Flagging" criteria (e.g., mismatch between role and department).
- **Format Enforcement:** Explicitly prohibited Markdown code blocks (` ```json `) to ensure the n8n `JSON.parse()` function could handle the data without overhead.
- **Decision Logic:** The LLM is instructed to act as a "Compliance Officer," prioritizing accuracy over conversational fluff.