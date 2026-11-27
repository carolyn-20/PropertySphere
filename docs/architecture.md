# Architecture notes

```mermaid
flowchart TD
  Browser[Browser / Next.js] -->|REST + JWT| API[Express API]
  API --> DB[(PostgreSQL / Prisma)]
  API --> Redis[(Redis job queue)]
  Redis --> Worker[Python worker]
  Browser -->|Analytics requests| FastAPI[FastAPI analytics]
  FastAPI --> Browser
```

```mermaid
erDiagram
  USER ||--o{ PROPERTY : owns
  PROPERTY ||--o{ UNIT : contains
  PROPERTY ||--o{ LISTING : advertises
  UNIT ||--o{ APPLICATION : receives
  USER ||--o{ APPLICATION : submits
  UNIT ||--o{ LEASE : leased_under
  USER ||--o{ LEASE : tenant
  LEASE ||--o{ RENT_SCHEDULE : schedules
  RENT_SCHEDULE ||--o{ PAYMENT : receives
  UNIT ||--o{ MAINTENANCE_REQUEST : has
  USER ||--o{ MAINTENANCE_REQUEST : submits
```

Service ownership: Express is authoritative for domain data; analytics service is stateless and computes from request data or future API integration. Worker consumes Redis jobs, tracks demo idempotency keys and places unhandled payloads in a dead-letter list.
