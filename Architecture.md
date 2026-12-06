
# J.A.R.V.I.S. — Architecture Document

**Document:** ARCHITECTURE.md

**Architecture Style:** Microservices

**Backend:** Python + FastAPI

**Frontend:** React.js

**Database:** MongoDB

**Communication:** REST APIs + RabbitMQ

**Development Environment:** Windows 11 + Docker

**Status:** Initial Architecture Design

---

# 1. Architecture Overview

J.A.R.V.I.S. will follow a microservices architecture.

A microservice is an independently developed and deployable application responsible for a specific business capability.

Instead of building the entire application as one large backend, we will divide it into smaller services.

Each service will:

- Have a clearly defined responsibility.
- Expose APIs or consume events.
- Own its business logic.
- Own its data.
- Be independently testable.
- Communicate with other services through defined contracts.

Services must not directly access or modify another service's database.

# 2. High-Level Architecture

```text
                          USER
                            |
                            v
                  +------------------+
                  |  React Frontend  |
                  +------------------+
                            |
                            v
                  +------------------+
                  |   API Gateway    |
                  +------------------+
                            |
          +-----------------+-----------------+
          |                 |                 |
          v                 v                 v
   +-----------+     +-----------+     +-----------+
   | Candidate |     | Discovery |     | Tracking  |
   |  Service  |     |  Service  |     |  Service  |
   +-----------+     +-----------+     +-----------+
          |                 |
          |                 v
          |        +------------------+
          |        | Job Intelligence |
          |        |     Service      |
          |        +------------------+
          |                 |
          +-----------------+
                            |
                            v
                    +---------------+
                    |   Matching    |
                    |    Service    |
                    +---------------+
                            |
                            v
                    +---------------+
                    |    Resume     |
                    |    Service    |
                    +---------------+
                            |
                            v
                    +---------------+
                    |    Quality    |
                    |   Assurance   |
                    +---------------+
                            |
                            v
                    +---------------+
                    |  Application  |
                    |    Service    |
                    +---------------+
                            |
                            v
                    +---------------+
                    |   RabbitMQ    |
                    +---------------+
                            |
                 +----------+----------+
                 |                     |
                 v                     v
          +-------------+      +-------------+
          |   Notify    |      | Preparation |
          |   Service   |      |   Service   |
          +-------------+      +-------------+
```

This is a logical architecture. It does not mean every service must be implemented immediately.

# 3. Microservice Responsibilities

## 3.1 API Gateway

Responsibility:

- Provide a single entry point for the frontend.
- Route requests to appropriate backend services.
- Apply gateway-level authentication and request policies.
- Handle cross-cutting concerns where appropriate.

The gateway should not contain the business logic of individual services.

Technology: To be selected after evaluating the initial requirements.

## 3.2 Candidate Service

Responsibility:

- Store candidate information.
- Maintain employment history.
- Maintain skills and proficiency.
- Store education and certifications.
- Maintain project information.
- Provide candidate information to authorized services.

Initial development port: 8001

## 3.3 Job Discovery Service

Responsibility:

- Discover job listings.
- Integrate with permitted job sources.
- Store job information.
- Identify duplicate listings.
- Validate external application URLs.
- Reject LinkedIn Easy Apply jobs from the application pipeline.

## 3.4 Job Intelligence Service

Responsibility:

- Read job descriptions.
- Extract required skills.
- Extract preferred skills.
- Identify experience requirements.
- Identify qualifications and responsibilities.
- Store structured job analysis.

## 3.5 Matching Service

Responsibility:

- Compare candidate profiles with job requirements.
- Calculate match scores.
- Identify matching skills.
- Identify missing skills.
- Generate match explanations.

## 3.6 Resume Service

Responsibility:

- Read the original master resume.
- Retrieve verified candidate information.
- Generate job-specific resumes.
- Maintain resume versions.
- Export DOCX and PDF documents.

The original master resume must never be overwritten.

## 3.7 Quality Assurance Service

Responsibility:

- Validate resume content.
- Check factual consistency.
- Check document formatting.
- Validate keyword coverage.
- Verify file integrity.
- Block submission if mandatory checks fail.

## 3.8 Application Service

Responsibility:

- Evaluate application authorization policies.
- Automate eligible external applications.
- Fill application forms.
- Upload tailored resumes.
- Verify submission results.
- Maintain application audit history.

CAPTCHA, MFA, sensitive declarations, and restricted automation require human intervention.

## 3.9 Notification Service

Responsibility:

- Send application confirmation emails.
- Track notification delivery.
- Avoid sending duplicate notifications.

It will consume verified application events.

## 3.10 Preparation Service

Responsibility:

- Create a separate preparation track for each successful application.
- Identify candidate skill gaps.
- Generate preparation roadmaps.
- Generate technical and behavioural questions.
- Track preparation progress.

## 3.11 Tracking Service

Responsibility:

- Maintain application lifecycle status.
- Track status history.
- Track preparation progress.
- Provide information for dashboard analytics.

# 4. Communication Architecture

Microservices need a way to communicate with each other.

J.A.R.V.I.S. will use two communication mechanisms.

## 4.1 Synchronous Communication — REST APIs

REST APIs will be used when a service needs an immediate response from another service.

Example:

The Job Service needs candidate information.

```text
Job Service
     |
     | HTTP GET Request
     v
Candidate Service
     |
     | JSON Response
     v
Job Service
```

Example request:

```http
GET http://candidate-service:8001/api/v1/candidates/123
```

Example response:

```json
{
    "candidate_id": "123",
    "name": "Toshar",
    "skills": [
        "Python",
        "Java",
        "Spring Boot",
        "AWS"
    ]
}
```

The exact API contract will be finalized during implementation.

## 4.2 Asynchronous Communication — RabbitMQ

RabbitMQ will be used when a service needs to announce that something has happened without waiting for every other service to finish its work.

Example:

An application is successfully submitted.

```text
             Application Service
                      |
                      | Publishes Event
                      v
                   RabbitMQ
                      |
          +-----------+-----------+
          |                       |
          v                       v
Notification Service     Preparation Service
          |                       |
          v                       v
     Send Email          Create Preparation Track
```

Example event:

```json
{
    "event_id": "event-001",
    "event_type": "ApplicationSubmitted",
    "application_id": "app-123",
    "candidate_id": "candidate-123",
    "job_id": "job-456",
    "occurred_at": "2026-11-24T10:00:00Z"
}
```

Only verified successful submissions may publish this event.

Event consumers must be idempotent so that processing the same event twice does not create duplicate preparation tracks or emails.

# 5. Initial Learning Architecture

Before implementing the complete application, we will build two small services.

These services will help us understand microservice communication from the fundamentals.

## 5.1 Candidate Service

Port: 8001

Responsibilities:

- Start a FastAPI application.
- Expose a health-check endpoint.
- Expose a candidate information endpoint.
- Return candidate information as JSON.

## 5.2 Job Service

Port: 8002

Responsibilities:

- Start a separate FastAPI application.
- Expose a health-check endpoint.
- Receive a request from a client.
- Call Candidate Service through HTTP.
- Process the JSON response.
- Return the result to the client.

## 5.3 Communication Flow

```text
        API Client
             |
             v
     Job Service :8002
             |
             | HTTP Request
             v
  Candidate Service :8001
             |
             | JSON Response
             v
     Job Service :8002
             |
             v
        API Client
```

We will first run both services locally using separate ports.

Later, we will containerize them using Docker and introduce Docker networking and service discovery.

# 6. API Design Standards

All backend services should follow consistent API conventions.

Base path:

```text
/api/v1/
```

HTTP methods:

| Method | Purpose |
|---|---|
| GET | Retrieve information |
| POST | Create a resource or trigger an operation |
| PUT | Replace a resource |
| PATCH | Partially update a resource |
| DELETE | Delete a resource where permitted |

Expected HTTP status codes:

| Status | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Resource created |
| 204 | Successful request with no response body |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Permission denied |
| 404 | Resource not found |
| 409 | Resource conflict |
| 422 | Validation error |
| 500 | Internal server error |
| 502 | Invalid response from an upstream service |
| 503 | Service unavailable |
| 504 | Upstream service timeout |

Each API must have:

- Defined request schema.
- Defined response schema.
- Validation rules.
- Error response format.
- Authentication requirements.
- Timeout expectations where applicable.

# 7. Database Architecture

MongoDB is the selected database.

Each service owns its data.

Logical database ownership:

| Service | Data Domain |
|---|---|
| Candidate | Candidate profiles and verified information |
| Discovery | Job listings and source references |
| Job Intelligence | Structured job analysis |
| Matching | Match results and explanations |
| Resume | Resume versions and document metadata |
| Quality Assurance | QA reports |
| Application | Application records and policies |
| Notification | Email delivery records |
| Preparation | Preparation tracks and progress |
| Tracking | Application lifecycle and status history |

A service must not directly query or update another service's collections.

If another service needs information, it must use an authorized API or consume an appropriate event.

The physical MongoDB deployment and database-per-service setup will be finalized before production deployment.

# 8. Networking and Service Discovery

During initial local development, services may use localhost and separate ports.

Example:

```text
Candidate Service: http://localhost:8001
Job Service: http://localhost:8002
```

When running inside Docker Compose, services will communicate through Docker's internal network using service names.

Example:

```text
http://candidate-service:8001
```

The application must not hardcode environment-specific URLs throughout its business logic.

Service addresses should be supplied through configuration.

# 9. Reliability and Failure Handling

A distributed application must expect failures.

J.A.R.V.I.S. must handle:

- Service unavailable.
- Connection refused.
- DNS resolution failure.
- Request timeout.
- Invalid response.
- Authentication failure.
- Database unavailable.
- Duplicate event delivery.
- Message processing failure.

Initial reliability requirements:

1. Use explicit connection and request timeouts.
2. Retry only appropriate transient failures.
3. Use bounded retries and backoff.
4. Avoid retrying non-idempotent operations blindly.
5. Return meaningful errors.
6. Log correlation IDs across service calls.
7. Use dead-letter queues for repeatedly failing messages.
8. Prevent duplicate business operations through idempotency.

Advanced patterns such as circuit breakers and transactional outbox will be introduced when the relevant workflows require them.

# 10. Security Architecture

Security requirements:

- Environment-based secret management.
- Authentication and authorization.
- Service-to-service authentication.
- Input validation.
- Secure document storage.
- Least-privilege access.
- Audit logging.
- Protection of candidate personal information.
- No credentials or API keys in source control.

The authentication design will be finalized before connecting production-facing services.

# 11. Technology Decisions

| Component | Selected Technology |
|---|---|
| Frontend | React.js |
| Backend | Python |
| Backend Framework | FastAPI |
| API Validation | Pydantic |
| Database | MongoDB |
| Message Broker | RabbitMQ |
| Containerization | Docker |
| Local Orchestration | Docker Compose |
| Browser Automation | Playwright |
| Backend Testing | Pytest |
| Frontend Testing | Vitest |
| AI Integration | Provider-independent adapters |
| Version Control | Git |

Dependency versions will be pinned in the appropriate project files.

# 12. Implementation Sequence

## Phase 0 — Environment Setup

- Verify Python.
- Verify Node.js and npm.
- Verify Docker Desktop.
- Verify Git.
- Verify IDE.
- Create the repository structure.

## Phase 1 — Microservices Fundamentals

- Understand what a microservice is.
- Understand HTTP and REST.
- Build Candidate Service.
- Build Job Service.
- Make the first service-to-service API call.
- Test success and failure scenarios.
- Understand networking and service discovery.

## Phase 2 — API Gateway and Persistence

- Introduce API Gateway.
- Introduce MongoDB.
- Establish data ownership.
- Add configuration and authentication.

## Phase 3 — Core Job Workflow

- Candidate Service.
- Job Discovery Service.
- Job Intelligence Service.
- Matching Service.

## Phase 4 — Resume Workflow

- Resume Service.
- Quality Assurance Service.
- Document storage and versioning.

## Phase 5 — Application Workflow

- Application policies.
- External portal automation.
- Submission verification.
- Audit history.

## Phase 6 — Event-Driven Communication

- RabbitMQ fundamentals.
- Exchanges and queues.
- Routing keys.
- Consumers and acknowledgements.
- Retry handling and dead-letter queues.
- Notification and Preparation Services.

## Phase 7 — Dashboard and Tracking

- React dashboard.
- Tracking Service.
- Application analytics.
- Preparation progress.

## Phase 8 — Production Readiness

- Integration and end-to-end tests.
- Security.
- Monitoring.
- Centralized logging.
- Deployment.
- Backup and recovery.

# 13. Architecture Principles

1. Each service has one clearly defined business responsibility.
2. Services own their data.
3. Services communicate through explicit contracts.
4. No direct cross-service database access.
5. REST is used for request-response communication.
6. RabbitMQ is used for asynchronous event-driven workflows.
7. Services must handle dependency failures.
8. Important operations must be auditable.
9. Business logic must remain independent of LLM providers.
10. Architecture decisions must be documented and tested.

---

**Document Status:** Initial architecture baseline.

**Next Milestone:** Verify the local development environment and build the first two communicating FastAPI services.
