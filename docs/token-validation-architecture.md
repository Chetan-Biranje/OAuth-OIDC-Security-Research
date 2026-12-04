# Token validation architecture

```mermaid
flowchart TD
 A[Client request] --> B[API token validation]
 B --> C{Valid signature and claims?}
 C -->|No| D[Reject request]
 C -->|Yes| E{Resource permission granted?}
 E -->|No| F[Reject access]
 E -->|Yes| G[Process authorized request]
```

Trusted issuer configuration supplies verification keys. Authorization is a separate server-side decision. Log outcomes without raw tokens.
