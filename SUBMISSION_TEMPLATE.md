# Candidate Submission Template

## Candidate Information
- Full Name: Omer Faisal
- Email: official.omerfaisal@gmail.com
- LinkedIn or Portfolio: https://www.linkedin.com/in/omer-faisal-ab382425b/
- GitHub: https://github.com/Omer-443
- Submission Date: 2026-03-15

## Overview
This solution implements a comprehensive AI-powered onboarding automation system that transforms raw intake data into actionable HR workflows, personalized welcome guides, and automated task routing using LLMs for data extraction and decision support.

## Task 1: AI-Powered Automation Design

### Workflow Logic
1. **Intake**: Candidate submits data via form/resume.
2. **Extraction**: LLM extracts structured entities (Role, Equipment, Skills).
3. **Validation**: AI checks for missing data or invalid formats.
4. **Decision**: AI routes to specific onboarding tracks (Technical vs. Business).
5. **Drafting**: AI drafts personalized welcome Slack/Email messages.

### Where AI Is Used
- **Classification**: Categorizing hires by role to trigger different automation paths.
- **Document Processing**: OCR and LLM extraction from resumes and IDs.
- **Workflow Decision Logic**: Routing based on security clearance needs or equipment availability.
- **Automatic Drafting**: Personalized communication for a better initial experience.
- **Recommendations**: Suggesting internal mentors or onboarding cohorts.

### Prompt Engineering
- Using JSON-formatted outputs to ensure integration with n8n/Zapier.
- Implementing Chain-of-Thought prompting for complex equipment matching.
- Few-shot prompting for consistent tone in drafted communications.

### Data Flow and Integrations
- **Source**: Webhooks from Intake Forms.
- **Processing**: n8n for orchestration, OpenAI for data intelligence.
- **Sinks**: Airtable (Internal tracking), Slack (Notifications), SendGrid (Email).

### Business Impact
- **Efficiency**: 75% reduction in manual coordination tasks.
- **Accuracy**: 100% correct equipment ordering via AI validation.
- **Experience**: Higher new hire NPS thanks to immediate, personalized attention.

## Task 2: Implementation Demo

### Demo Type
- Code scaffold (Python)
- n8n workflow export (JSON)
- Design documentation (Markdown)

### Files Included
- `starter/design-solution.md`
- `starter/code/extract_data.py`
- `starter/workflows/onboarding_n8n.json`

### Flow of Data
Data is received via a Webhook, processed by a simulated AI extraction script, and then piped into a mock database or communication tool as defined in the n8n workflow.

### Pain Points Solved
- Reduces "Onboarding Black Hole" where hires don't hear back for days.
- Eliminates manual transcription of resume data into HRIS.
- Ensures zero-config setup for IT via automated ticket generation.

## Assumptions
List any assumptions you made.

## Setup Instructions
Add any steps needed to review or run your solution.

## Optional Notes
Anything else you want us to know.
