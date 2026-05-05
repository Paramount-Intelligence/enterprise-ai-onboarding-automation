# Candidate Submission Template

## Candidate Information
- **Full Name:** Mohtashim Usmani
- **Email:** mohtashimusmani09@gmail.com
- **Submission Date:** May 6, 2026

## Overview
This solution is an AI-driven onboarding orchestration system designed to automate the transition from "Contract Signed" to "Fully Productive." It leverages LLMs for document verification and personalized roadmap generation to reduce HR administrative load by an estimated 80%.

## Task 1: AI-Powered Automation Design

### Workflow Logic
1.  **Intake:** New hire submits details via a portal.
2.  **AI Analysis:** System uses GPT-4o to extract data from uploaded IDs and NDAs.
3.  **Validation:** AI flags missing signatures or expired documents for HR review.
4.  **Provisioning:** Automated creation of Slack, Jira, and email accounts based on department.
5.  **Personalization:** AI generates a custom "First 30 Days" roadmap.
6.  **Feedback:** Scheduled Slack check-ins at Day 1, 7, and 30.

### Where AI Is Used
- **Classification:** Categorizing uploads into "ID," "Tax Form," or "Legal."
- **Document processing:** Extracting text from unstructured images/PDFs into JSON format.
- **Workflow decision logic:** Determining if a hire needs "Technical" or "General" onboarding paths.
- **Automatic drafting:** Generating personalized welcome emails and manager handoff notes.
- **Recommendations:** Suggesting specific training modules based on the hire's resume.

### Prompt Engineering
- **Pattern:** Chain-of-Thought (CoT) and Role-Prompting.
- **Example:** "Act as a Compliance Officer. Extract the name, expiry date, and signature status from this ID. Return valid JSON only."
- **Design Considerations:** Strict JSON output formats are used to ensure compatibility with downstream automation nodes (n8n/Zapier).

### Data Flow and Integrations
- **Intake:** Typeform / Google Forms.
- **Record Keeping:** Airtable (Single Source of Truth).
- **Communication:** Slack and Gmail.
- **Orchestration:** n8n.
- **Intelligence:** OpenAI API (GPT-4o).

### Business Impact
- **Efficiency:** Drastic reduction in manual data entry.
- **Accuracy:** Eliminates human error in document transcription.
- **Personalization:** Every intern receives a roadmap tailored to their specific role.
- **Experience:** Provides a modern, high-tech first impression for new hires.

## Task 2: Implementation Demo

### Demo Type
- n8n Workflow (JSON) and Airtable Schema.

### Files Included
- `starter/design-solution.md`
- `starter/prompts/prompts.md`
- `starter/workflows/onboarding-workflow.json`

### Flow of Data
Data enters via form submission -> n8n triggers the AI node for extraction -> Structured data is written to Airtable -> Slack notifications are sent to IT and the Manager.

### Pain Points Solved
It solves "fragmented coordination" by centralizing all onboarding tasks in one automated pipeline, ensuring no steps (like hardware ordering) are forgotten.

## Assumptions
- Assumed the organization uses Slack for internal communication.
- Assumed Airtable is the preferred database for its API flexibility.

## Setup Instructions
1.  Review the logic in `starter/design-solution.md`.
2.  The workflow scaffold can be viewed in `starter/workflows/onboarding-workflow.json`.

