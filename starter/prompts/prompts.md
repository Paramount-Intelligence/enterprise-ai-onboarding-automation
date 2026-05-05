# Prompt Engineering Library

### Prompt 1: The "Extractor" (Extraction & Validation)
**Role:** Senior HR Operations Assistant.
**Task:** Extract structured data from the provided text and document OCR.
**Constraint:** Return ONLY valid JSON.
**Prompt:** > "You are an HR Ops specialist. From the provided text, extract: Full Name, Start Date, Role, Department, and Laptop Preference. Identify if any of these are missing. Format: { 'data': {...}, 'status': 'complete/incomplete', 'missing_fields': [] }"

### Prompt 2: The "Architect" (Personalized Plan)
**Task:** Generate a 5-day onboarding schedule.
**Context:** Based on the Hire's Role (Business Consulting Intern) and Department (Strategy).
**Prompt:**
> "Generate a 5-day 'Fast-Start' schedule for a new Business Consulting Intern. Include links to internal resources (placeholders), 3 key milestones for the first week, and a list of 5 key stakeholders they should meet. Tone: Professional, welcoming, and high-energy."



