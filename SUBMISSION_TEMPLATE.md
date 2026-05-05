# Candidate Submission Template

## Candidate Information
- **Full Name:** Mohtashim Usmani
- **Email:** mohtashimusmani09@gmail.com
- **Submission Date:** May 6, 2026

## Overview
I have designed an AI-orchestrated onboarding system that transforms a manual, error-prone process into a scalable, personalized experience. The solution uses LLMs for intelligent document extraction and n8n for workflow automation across Airtable, Slack, and Jira.

## Task 1: AI-Powered Automation Design
*(Refer to the detailed `design-solution.md` for full logic and data flow).*
**Key Highlights:** - **AI Decision Logic:** Used to determine training paths based on role-specific metadata.
- **Error Handling:** Fallback human-in-the-loop triggers if document extraction confidence is < 85%.

## Task 2: Implementation Demo
- **Demo Type:** n8n Workflow Scaffold & Documented Prompts.
- **Files Included:** `onboarding-workflow.json`, `prompts.md`, `design-solution.md`.
- **Pain Points Solved:** Eliminates manual data entry and ensures 100% consistency in the first-week experience for every hire.

## Assumptions
1. New hires have access to a digital submission portal.
2. The organization uses a centralized data store (Airtable) for HR records.
