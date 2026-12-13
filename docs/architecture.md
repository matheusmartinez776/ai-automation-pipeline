# Architecture

```mermaid
flowchart TD
 A[CSV input] --> B[Schema and duplicate validation]
 B --> C[Keyword classification]
 C --> D{Critical or suspicious pattern?}
 D -->|Yes| E[Local rules and review flag]
 D -->|No| F{LLM enabled?}
 F -->|No| J[Priority and team mapping]
 F -->|Yes| G[External LLM category suggestion]
 G --> H[Validate category or fallback]
 H --> I[Mandatory review flag]
 E --> J
 I --> J
 J --> K[CSV and JSON reports]
```

External API is a trust boundary. Review flags are not actual approvals. Pattern checks are bypassable; no external ticket actions are performed.
