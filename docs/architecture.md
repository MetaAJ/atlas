```mermaid
flowchart LR
    User --> Frontend
    Frontend --> Backend
    Backend --> ResumeAgent
    Backend --> JobAgent
    ResumeAgent --> OpenAI
    JobAgent --> PostgreSQL
```