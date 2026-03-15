```mermaid
flowchart TD
    A[New Hire Form Submission] -->|Webhook| B(Automation Orchestrator: n8n)
    
    subgraph n8n_Workflow[n8n Automation Flow]
        B --> C{Validation Check}
        C -- Missing Fields --> D[Slack: Alert HR]
        C -- Valid Data --> E[OpenAI Node: Data Extraction & Normalization]
        
        E --> F[Create/Update Record Google Sheets]
        E --> G[OpenAI Node: Generate Personalized Welcome Email]
        
        G --> H[Email Node: Send Welcome Email to New Hire]
        F --> I[Slack Node: Notify IT with Access Requirements]
        F --> J[Slack Node: Summarize details for Hiring Manager]
    end
    
    D -. Manual Review .-> F
```
