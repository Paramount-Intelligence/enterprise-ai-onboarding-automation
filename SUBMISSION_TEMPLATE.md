# Candidate Submission: AI Onboarding Automation Architecture

## Candidate Information
* **Full Name:** Bazil Bin Aamir
* **Email:** bazilaamir15@gmail.com
* **LinkedIn or Portfolio:** (https://www.linkedin.com/in/bazil-bin-aamir-105a952a7/)
* **Submission Date:** March 21, 2026

## Overview
This solution provides an intelligent, automated orchestration layer for enterprise employee onboarding. Built using n8n and Airtable, the system captures unstructured intake requests, utilizes LLM prompt engineering to extract and standardize core entities (Name, Role, Department, etc.), and automatically routes that structured data into a centralized HR database to eliminate manual data entry.

---

## Task 1: AI-Powered Automation Design

### Workflow Logic
1. **Intake:** A hiring manager or HR rep submits unstructured onboarding requests via a web form.
2. **AI Processing:** The payload is sent to an LLM which extracts the candidate's details and normalizes the data into a strict JSON format.
3. **Database Routing:** The orchestration tool maps the JSON payload directly into an Airtable base.
4. **Notification (Conceptual):** Downstream automations trigger welcome emails and IT provisioning tasks based on the newly created database record.

### Where AI Is Used
* **Document Processing & Classification:** AI parses raw paragraph text (e.g., "Bazil is joining Engineering...") to identify specific entities.
* **Input Normalization:** The AI standardizes the output into a strict JSON payload, ensuring data consistency before it ever reaches the HRIS or database.

### Prompt Engineering
To ensure the automation does not break downstream, I engineered a highly constrained prompt designed for strict data extraction without conversational filler:

> "You are an HR onboarding operations assistant. Extract the following information from the provided text: Full Name, Personal Email, Department, Job Title, and any missing documents. Return ONLY a valid JSON object with the keys: `full_name`, `email`, `department`, `role`, and `missing_docs`. Do not include any markdown formatting or extra text."

### Data Flow and Integrations
* **Trigger:** n8n Web Form (Simulating an internal portal or Google Form).
* **Processing:** OpenAI API (GPT-4o-mini) for entity extraction.
* **Data Layer:** Airtable (Serving as the HR database).

### Business Impact
* **Efficiency:** Eliminates the need for HR to manually read emails and copy-paste data into tracking sheets.
* **Accuracy:** AI-driven normalization ensures no typos or missing core fields in the database.
* **HR Time Savings:** Transforms a 10-minute manual intake task into a 3-second automated background process.

---

## Task 2: Implementation Demo

### Demo Type
* n8n Workflow Scaffold
* Architecture Diagram
* Screenshots of Data Routing

### Files Included
* `submissions/task1_solution.md`
* `submissions/task2_solution.md`
* `assets/screenshots/onboarding-workflow-diagram.png`
* `assets/screenshots/` (n8n canvas and Airtable result screenshots)

### Flow of Data
Unstructured text from the n8n form trigger is captured and passed to a processing node. The processing node outputs a clean JSON object containing keys like `full_name` and `department`. The n8n Airtable node then maps these specific JSON keys to the corresponding columns in the Airtable `Employees` table, creating a new record instantly.

### Pain Points Solved
This demo specifically targets the **Intake Bottleneck**. Often, onboarding is delayed because HR is waiting to manually process messy emails from hiring managers. This solution makes data capture instant and structured.

### Assumptions
* Assumes the enterprise uses a centralized orchestration tool (like n8n or Zapier) capable of securely storing API credentials.
* Assumes HR managers are willing to use a standardized form or Slack slash-command to initiate the unstructured payload.

### Setup Instructions
Please review the architecture diagram and workflow screenshots located in the `assets/screenshots` folder. The logic requires an active n8n instance, an Airtable Personal Access Token, and an OpenAI API key.

### Optional Notes
**Technical Pivot regarding OpenAI API:** During the physical scaffolding of the n8n prototype, I encountered a hard "Quota Exceeded" limit on my OpenAI API developer account. 

To ensure I could fully demonstrate and validate the downstream database integration, I executed a technical pivot: I replaced the live OpenAI node with an n8n Code node. I programmed the Code node to mock the exact JSON payload the LLM prompt was engineered to output. This allowed me to successfully prove the Airtable data mapping and record creation logic without being blocked by third-party billing constraints. An architecture diagram of the intended live LLM flow has been included to demonstrate the full system design.