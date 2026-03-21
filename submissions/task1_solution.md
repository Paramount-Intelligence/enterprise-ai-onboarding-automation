# Task 1 Solution: AI-Powered Automation Solution Design

## Overview
For the architecture design, my goal was to solve the classic enterprise onboarding bottleneck: HR and IT spending hours manually reading unstructured emails, copying data between tools, and chasing down missing documents. I designed an AI-driven orchestration layer to handle the heavy lifting of intake, routing, and data structuring.

## The Workflow Design
The proposed system acts as an intelligent router rather than just a dumb pipe:
1. Intake: A new hire (or manager) submits raw information and documents via a standard form.
2. AI Extraction: Instead of a human reading it, an LLM parses the messy text, standardizes it, and flags anything that's missing (like an unsigned NDA).
3. Database Routing: The system structures the data into a clean JSON payload and pushes it to our primary database (Airtable), automatically assigning priority levels based on the role.
4. Task Generation & Notification: The system alerts HR and the hiring manager that the data is processed and ready for the next onboarding phases.

## Prompt Engineering Strategy
To make sure the automation doesn't break downstream, the AI needs to be heavily constrained. I designed the prompt to force a strict JSON output so that our database can read it flawlessly.

The Exact Prompt Pattern:
> "You are an HR onboarding operations assistant. Extract the following information from the provided text: Full Name, Personal Email, Department, Job Title, and any missing documents. Return ONLY a valid JSON object with the keys: `full_name`, `email`, `department`, `role`, and `missing_docs`. Do not include any markdown formatting or extra conversational text."

By stripping away the conversational AI output and enforcing strict JSON keys, the data flows seamlessly into the next step of the pipeline without requiring manual cleanup.