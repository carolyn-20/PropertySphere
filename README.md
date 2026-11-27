# PropertySphere

A full-stack rental property management learning project. It includes a responsive Next.js demo frontend, Express REST API, PostgreSQL/Prisma data model, FastAPI analytics service, Redis-backed demo worker, Docker Compose, tests, OpenAPI and a Postman collection.

> **Important scope honesty:** The UI currently uses local sample records and browser localStorage for interactive demo flows. It is not yet wired to the Express APIs for every screen. The API and analytics services are independently runnable and have their own persistence/API tests. Payment, e-signature, file uploads, notifications, map tiles, and deployment are sandbox/demo placeholders—not live vendor integrations. Do not use real personal, legal, payment or identity data.

## Main demo features
- Responsive dashboard with portfolio KPIs and sample activity
- Search/filter listings with local illustrative property placeholder images (SVG; no external image service required)
- Property detail, inquiry, rental application and site visit request forms
- Add property and sample record creation
- Unit inventory page with status updates and add-unit demo
- Inquiry management and visit scheduling
- Applications review/approve/reject
- Lease draft creation and activation demo, with warning that approval/signing requirements matter
- Rent/payment status and demo payment record actions (no real money)
- Maintenance request creation/status updates
- Document metadata list (no file upload)
- Portfolio analytics, admin user role demo, login demo
- Property detail route `/properties/[id]`

## Services / ports
| Service | Port | Description |
|---|---:|---|
| Next.js UI | 3000 | App pages |
| Express API | 4000 | JWT auth + core REST API |
| FastAPI analytics | 8001 | Occupancy, yield, arrears and nearby search |
| PostgreSQL | 5432 | Relational system of record |
| Redis | 6379 | Job queue/cache service for worker demo |

## Run everything with Docker
Prerequisites: Docker Desktop and Docker Compose.

1. Copy `.env.example` to `.env` and replace `JWT_SECRET` with a strong random value for non-demo use.
2. From this folder:
   ```bash
   docker compose up --build
   ```
3. Open:
   - UI: http://localhost:3000
   - API health: http://localhost:4000/health
   - API docs: http://localhost:4000/docs
   - Analytics Swagger: http://localhost:8001/docs
4. Demo API credentials are seeded by the API container: `owner@propertysphere.demo`, `tenant@propertysphere.demo`, `admin@propertysphere.demo` — password `DemoPass123!`.

The API container applies Prisma schema with `prisma db push` and runs the idempotent seed script at startup. For a real environment, use reviewed migrations instead of `db push`, remove demo credentials, use secrets management, and restrict database/network exposure.

## Run locally without Docker
### Frontend
```bash
cd frontend
npm install
npm run dev
```
### Express API
```bash
cd backend
cp .env.example .env
# Ensure PostgreSQL is running and DATABASE_URL points to it.
npm install
npx prisma generate
npx prisma db push
npm run db:seed
npm run dev
```
### FastAPI analytics
```bash
cd analytics-service
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```
### Worker
```bash
cd workers
pip install -r requirements.txt
# Set REDIS_URL, then
python worker.py
```

## Tests and build checks
```bash
cd frontend && npm install && npm run lint && npm test && npm run build
cd ../backend && npm install && npx prisma generate && npm test && npm run build
cd ../analytics-service && pip install -r requirements.txt && pytest -q
```
Backend tests cover health and safe 404 response. Analytics tests cover calculations, invalid input and API responses. The frontend test is a component smoke test. Add more role/authorization and end-to-end workflow tests before production use.

## API quick examples
### Login
```bash
curl -X POST http://localhost:4000/api/v1/auth/login -H 'Content-Type: application/json' -d '{"email":"owner@propertysphere.demo","password":"DemoPass123!"}'
```
Use the returned JWT as `Authorization: Bearer <token>` on protected APIs.

### List properties
```bash
curl 'http://localhost:4000/api/v1/properties?city=Bengaluru&page=1&limit=12'
```

### Analytics calculations
```bash
curl -X POST http://localhost:8001/analytics/occupancy -H 'Content-Type: application/json' -d '{"total_units":20,"occupied_units":15}'
curl -X POST http://localhost:8001/analytics/rental-yield -H 'Content-Type: application/json' -d '{"property_value":5000000,"monthly_rent":25000,"annual_expenses":50000}'
```

## Project structure
```text
PropertySphere/
├── frontend/                 Next.js App Router UI
├── backend/                  Express + Prisma API
│   └── prisma/schema.prisma   PostgreSQL domain schema
├── analytics-service/        FastAPI calculations/geospatial endpoints
├── workers/                  Redis job worker demonstration
├── docs/openapi.yaml         API contract
├── postman/                  Postman collection
├── database/                  Reserved for SQL/migration artifacts
├── .github/workflows/ci.yml   CI checks
└── docker-compose.yml         Local multi-service stack
```

## Architecture and ownership
- Express is the owner of users, properties, applications, leases, payments, maintenance and audit records.
- PostgreSQL is the authoritative data store.
- FastAPI is a stateless processing service; it accepts analytics payloads and does not own business records.
- Redis holds transient queued jobs. The included worker uses an idempotency key and dead-letter list for a basic retry-safe demo.
- Frontend localStorage is a demo UI store only. It is not a substitute for server authorization or persistent production storage.

## Core domain safety rules
- Lease activation checks approved application and overlap with active leases.
- Unit status changes to occupied during activation, in the same transaction.
- Rent schedules and deposit record are created at activation.
- Duplicate application per tenant/unit is prevented by a database unique constraint.
- Payment provider reference has a unique constraint to discourage duplicate events.
- Authorization middleware uses JWT role checks; owner-resource checks are present on property/application/lease actions.

**Known limitations / TODOs for an evaluator:**
- The lease overlap check is application-level inside a serializable transaction. Production-grade enforcement should add a PostgreSQL exclusion constraint on date ranges (requires `btree_gist` and a range column or equivalent) and retry handling for serialization conflicts.
- Demo UI actions use local state/localStorage; APIs need wiring to TanStack Query for complete server-backed CRUD.
- Documents are metadata; no signed URL/private object storage yet.
- No live map provider, payment gateway, e-sign provider, email/SMS, real worker job producers, monitoring stack or deployed HTTPS URL.
- Seeded test accounts are for local use only.
- API test coverage is not yet comprehensive; the CI workflow builds/types-checks services and runs analytics tests.

## Submission evidence suggestions
Capture the dashboard, property search/filter, property detail and inquiry, application decision, lease state, payment demo, maintenance lifecycle, analytics page, Swagger docs, Docker containers/health, and passing test outputs. Use synthetic records only.
