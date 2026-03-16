```mermaid
flowchart TD
    A[Onboarding Webhook] --> B{Validate Payload}
    B -- Missing Data --> C[Slack: Alert HR - Missing Data]
    B -- Valid Data --> D[Parse Onboarding Data: LangChain / OpenAI GPT-4]
    
    D --> E[Google Sheets: Add to Employee Database]
    
    E --> F[Gmail: Send Welcome Email]
    E --> G[Slack: Notify IT Provisioning]
    E --> H[Slack: Notify Hiring Manager]
```
