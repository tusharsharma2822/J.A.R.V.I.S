
# J.A.R.V.I.S.

**Job Acquisition, Recruitment Intelligence & Vocational Interview Support**

*An AI-powered, microservices-based job discovery, application automation, and interview-preparation platform.*

> **Project Status:** Planning and Architecture Definition
>
> **Implementation Status:** Not Started
>
> **Initial Environment:** Windows 11 – Local Development
>
> **Primary Objective:** Build a real, modular, provider-independent application while learning microservices engineering step by step.

---

# 1. Project Overview

J.A.R.V.I.S. is a personal AI-powered job acquisition platform designed to manage the complete job-search lifecycle — from discovering relevant vacancies to preparing for the interviews that follow a successful application.

It is not intended to be a simple chatbot or a wrapper around a single LLM provider.

It is a complete software product with independently developed services, explicit APIs, persistent data, browser automation, audit history, quality checks, and a React dashboard.

The system will:

1. Discover relevant job opportunities from supported job sources.
2. Read and analyse the complete Job Description (JD).
3. Compare each role with the candidate's verified profile.
4. Generate a separate, JD-tailored resume for every eligible role.
5. Validate the resume before submission.
6. Apply through eligible external application portals under explicitly approved authorization policies.
7. Notify the candidate by email after successful application submission is verified.
8. Create a dedicated interview-preparation track for every successful application.
9. Track applications, preparation progress, and hiring outcomes.

The system must preserve the accuracy of the candidate's professional history.

It may improve how genuine experience is presented, but it must never invent employment, skills, qualifications, achievements, dates, or project outcomes.

# 2. Project Goals

## 2.1 Product Goals

- Reduce repetitive job-search and application work.
- Improve the relevance and quality of every application.
- Maintain a reliable record of discovered jobs and submitted applications.
- Turn every successful application into a job-specific preparation plan.
- Provide a central dashboard for reviewing and controlling the complete workflow.

## 2.2 Learning Goals

This project is also a practical learning environment for:

- Microservices architecture and service boundaries.
- REST API design and service-to-service communication.
- API Gateway patterns and service discovery.
- Synchronous and asynchronous communication.
- RabbitMQ, queues, events, retries, and dead-letter handling.
- Docker and local multi-service development.
- Database ownership and inter-service data contracts.
- Authentication, authorization, observability, and resilience.
- Automated testing and end-to-end debugging.

The project will be developed incrementally.

A service will not be considered complete until it has been implemented, executed, tested, and its integration behaviour verified.

# 3. Core Functional Requirements

## 3.1 Job Discovery Service

The Job Discovery Service will:

- Search supported job sources and company career pages.
- Collect job title, company, location, experience range, salary information (when available), JD, source, posting date, and application URL.
- Identify duplicate listings.
- Store original job references and discovery timestamps.
- Apply configurable filters for role, location, experience, and compensation.

### LinkedIn-Specific Requirement

LinkedIn will be used as a job-discovery source.

J.A.R.V.I.S. must classify LinkedIn vacancies according to their application method.

- LinkedIn Easy Apply jobs must be rejected from the application pipeline.
- Jobs with external company career portals are eligible for further evaluation.
- Jobs with external ATS application portals are eligible for further evaluation.
- Broken or inaccessible application links must be skipped.

LinkedIn is a discovery source, not an application destination for this workflow.

Access to LinkedIn and other job sources must use permitted access methods and comply with their terms and technical restrictions.

The system must not bypass CAPTCHAs, MFA, rate limits, anti-bot controls, or access restrictions.

## 3.2 Job Description Intelligence Service

The Job Intelligence Service will analyse the complete available JD and extract:

- Required technical skills.
- Preferred technical skills.
- Job responsibilities.
- Experience requirements.
- Educational qualifications.
- Technology stack.
- Location and work arrangement.
- Compensation details, when available.
- Application method and external application destination.
- Potential eligibility concerns.

The service must distinguish mandatory requirements from preferred qualifications and preserve a reference to the original JD.

## 3.3 Candidate Profile Service

The Candidate Service will maintain the verified candidate profile and knowledge base, including:

- Contact and professional details.
- Employment history and dates.
- Responsibilities and achievements.
- Technical and non-technical skills.
- Education and certifications.
- Projects and their technologies.
- Candidate-approved application answers and preferences.

Information must have a clear source and verification status wherever appropriate.

Project experience must not be represented as professional employment experience.

## 3.4 Candidate–Job Matching Service

The Matching Service will compare the candidate profile against every JD.

Potential evaluation dimensions include:

- Technical skill match.
- Experience and seniority match.
- Project relevance.
- Education and qualification match.
- Location compatibility.
- Compensation compatibility.
- Other role-specific eligibility conditions.

The scoring model and weights will be configurable and calibrated through testing.

A match score is an estimate for prioritisation. It is not a guarantee of an interview or offer.

The service should explain its score with matched requirements, missing skills, and potential concerns.

## 3.5 Resume Generation Service

The Resume Service will generate a separate resume version for every selected job.

It will:

- Start from the original master resume and verified candidate knowledge base.
- Select relevant experience, projects, and skills.
- Tailor wording to the JD without changing the underlying facts.
- Improve keyword relevance and ATS readability.
- Manage section order and content hierarchy.
- Manage bold emphasis, typography, spacing, alignment, and date presentation.
- Avoid repetitive wording and unnecessary content.
- Generate DOCX and PDF documents.
- Store each generated version and associate it with the relevant job and application.

### Master Resume Protection

The original master resume must remain untouched by the resume-tailoring workflow.

Every tailored resume must be generated from the original master resume and verified candidate data.

A previously tailored resume must never become the source for another tailored resume.

This prevents content drift and accidental introduction of inaccurate information.

J.A.R.V.I.S. must also maintain:

- Resume version history.
- Associated job description.
- Changes made.
- Version number.
- Generation timestamp.
- Quality assurance report.

## 3.6 Resume Quality Assurance Service

The Quality Assurance Service will validate generated resumes before they can be used for applications.

Checks will include:

- Factual consistency against verified candidate data.
- Incorrect or missing dates.
- Missing, duplicated, or repeated content.
- Formatting and layout consistency.
- Document readability and extraction checks.
- JD keyword coverage.
- File integrity and supported format checks.

A failed mandatory QA check must block automatic submission.

QA reports and resume versions must be retained for audit.

## 3.7 Application Service

The Application Service will handle eligible external applications.

### Application Rules

| Application Type or Condition | Required Behaviour |
|---|---|
| LinkedIn Easy Apply | Reject |
| Company career website | Eligible |
| External ATS portal | Eligible |
| Broken or inaccessible application link | Skip |
| Duplicate application | Skip |
| Application requires unverified information | Pause |
| CAPTCHA or MFA required | Human handoff |
| Legal declaration or sensitive question | Candidate review |
| Explicitly approved policy conditions pass | Automatic submission permitted |

The application workflow must:

1. Open the eligible external application portal.
2. Fill in candidate information.
3. Upload the appropriate tailored resume.
4. Answer questions using verified candidate information.
5. Validate application details.
6. Submit according to authorization policies.
7. Verify the submission result.
8. Store the application record and audit history.

A click on the Submit button alone is not proof of successful submission.

Every application record should reference:

- Original job record and source URL.
- External application destination.
- Authorization policy used.
- Tailored resume version submitted.
- Submission timestamp.
- Verified result and available confirmation reference.
- Relevant execution and audit events.

Automation must respect the terms and restrictions of each external portal.

It must not evade security or anti-automation controls.

## 3.8 Notification Service

After successful application submission has been verified, the Notification Service will send an email to the candidate.

### Required Email Format

**Subject:** Job Application Successfully Submitted — [Job Title] at [Company Name]

Hello Toshar,

The job has been successfully applied!

**Application Details**

- Company: [Company Name]
- Position: [Job Title]
- Application Portal: [External Website]
- Application Status: Successfully Applied
- Resume Submitted: [Resume Version]

**Required Skill Set for This Job**

[Skills extracted from the job description]

**Your Next Task: Prepare for This Opportunity!**

J.A.R.V.I.S. has created a job-specific preparation track for this position.

Focus on the required skills, strengthen any knowledge gaps, and prepare for the technical interview.

Best of luck!

Regards,

**J.A.R.V.I.S.**

### Notification Rules

- Send the email only after successful submission is verified.
- Do not send a success notification for failed or uncertain submissions.
- Include the skills extracted from the actual JD.
- Include the resume version used.
- Track notification delivery status separately from application submission status.

## 3.9 Job-Specific Interview Preparation Service

Every successfully submitted application must create an independent preparation track.

The Preparation Service will:

1. Extract required and preferred skills from the JD.
2. Compare them with the candidate's verified skills and self-assessed proficiency.
3. Identify knowledge gaps.
4. Create a role-specific preparation roadmap.
5. Generate technical explanations and coding exercises.
6. Generate technical interview questions.
7. Generate project-based and behavioural questions relevant to the role.
8. Support mock interviews.
9. Track learning progress and readiness.

Preparation tracks must remain associated with their respective jobs and companies.

Applying to multiple roles must create separate preparation tracks, even if some skills overlap.

## 3.10 Application Tracking and Analytics Service

The Tracking Service will maintain application lifecycle information, such as:

- Discovered.
- Shortlisted.
- Resume Generated.
- Awaiting Approval.
- Submitted.
- Submission Uncertain.
- Assessment.
- Interview.
- Rejected.
- Withdrawn.
- Offer Received.

The dashboard should provide:

- Application history.
- Status changes.
- Resume versions used.
- Preparation progress.
- Follow-up dates.
- Application statistics.
- Hiring pipeline analytics.

# 4. High-Level Architecture

J.A.R.V.I.S. will use a Microservices Architecture.

Each service will have a clearly defined responsibility and an explicit API or event contract.

The following is the intended logical architecture. Exact service boundaries, deployment topology, gateway technology, and database allocation will be confirmed during architecture design and implementation.

```text
                    +----------------------+
                    |   React Dashboard    |
                    +----------+-----------+
                               |
                               v
                    +----------------------+
                    |     API Gateway      |
                    +----------+-----------+
                               |
       +----------+------------+-----------+----------+
       |          |            |           |          |
       v          v            v           v          v
  Candidate   Discovery       Job       Matching    Resume
   Service     Service    Intelligence   Service    Service
       |          |            |           |          |
       +----------+------------+-----------+----------+
                               |
                         Job Workflow
                               |
                               v
                    +----------------------+
                    | Application Service  |
                    +----------+-----------+
                               |
                    Verified Submission Event
                               |
                               v
                    +----------------------+
                    |       RabbitMQ       |
                    +----------+-----------+
                               |
                    +----------+-----------+
                    |                      |
                    v                      v
             +--------------+      +---------------+
             | Notification |      |  Preparation  |
             |   Service    |      |    Service    |
             +--------------+      +---------------+
                                           |
                                           v
                                   +---------------+
                                   |   Tracking    |
                                   |    Service    |
                                   +---------------+

AI Provider Adapters are used by services
through a provider-independent integration layer.
```

## 4.1 Proposed Microservices

| Service | Primary Responsibility |
|---|---|
| API Gateway | Frontend entry point, routing, and gateway-level policies |
| Candidate Service | Verified candidate profile and knowledge base |
| Discovery Service | Job-source integrations and job collection |
| Job Intelligence Service | JD extraction and analysis |
| Matching Service | Candidate-job scoring and explanations |
| Resume Service | Tailored resume generation and versioning |
| Quality Assurance Service | Resume validation and QA reports |
| Application Service | External application workflow and submission verification |
| Notification Service | Email notifications |
| Preparation Service | Job-specific learning and interview preparation |
| Tracking Service | Application status and history |
| LLM Integration | Provider adapters and common model interface |

A service may call another service synchronously through a documented REST API when an immediate response is needed.

Events will be used for workflows that should not require the initiating service to wait.

For example, notifying the candidate after a verified application submission.

# 5. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React.js (JavaScript / ES Modules) |
| Backend | Python and FastAPI |
| API Validation | Pydantic |
| API Communication | REST over HTTP |
| API Gateway | To be selected |
| Database | MongoDB |
| Asynchronous Messaging | RabbitMQ |
| Containers | Docker |
| Local Orchestration | Docker Compose |
| Browser Automation | Playwright |
| Resume Documents | python-docx and PDF processing tools |
| Backend Testing | Pytest |
| Frontend Testing | Vitest and React Testing Library |
| AI Providers | OpenAI, Anthropic Claude, Google Gemini |
| Version Control | Git |
| Monitoring (Planned) | Prometheus and Grafana |
| Logging (Planned) | Centralized structured logging |

Exact dependency versions will be pinned in project files during implementation.

Technology choices may be refined when a documented technical reason emerges.

# 6. LLM Provider Independence

The core application must not depend on a single AI provider.

The LLM integration layer will expose a common application-facing interface and provider-specific adapters.

### Initial Provider Targets

- OpenAI.
- Anthropic Claude.
- Google Gemini.

The design should support:

- Provider selection through configuration.
- Structured output and schema validation.
- Timeouts and bounded retries.
- Clear provider error handling.
- Token and usage tracking where available.
- Model and provider metadata in execution logs.

Provider SDK types should not leak into business logic.

Core workflows such as storing jobs, tracking applications, validating documents, and managing candidate data must remain usable even when an LLM provider is unavailable.

API keys and secrets must be stored in environment variables or an appropriate secrets manager.

They must never be committed to source control or stored as plaintext in ordinary application records.

# 7. Data Ownership and Persistence

MongoDB is the selected database technology.

The final database-per-service or logically isolated database ownership model will be decided during architecture design.

Regardless of physical database deployment, each service must own its data and expose it through documented APIs or events.

Other services must not directly modify another service's collections.

### Expected Data Domains

- Candidate profiles and verified skills.
- Employment, education, and projects.
- Jobs and original job descriptions.
- Job analysis and match results.
- Resume documents, versions, and QA reports.
- Application policies and application records.
- Application events and status history.
- Preparation tracks and learning progress.
- Notification delivery records.
- Execution and audit logs.

Timestamps should be stored in UTC and displayed in the candidate's configured local timezone.

Retention, privacy, and deletion policies must be defined before production use.

# 8. Application Authorization and Safety

Automatic submission is permitted only when an explicit, enabled policy matches the job and all mandatory checks pass.

A policy may specify:

- Allowed job titles or role categories.
- Allowed locations.
- Experience range.
- Minimum compensation, where reliable information is available.
- Minimum matching score.
- Required resume QA status.
- Duplicate-application checks.
- Permitted application sources.
- Candidate-approved answers and constraints.

The system must pause for human review when information is missing, uncertain, sensitive, or legally significant.

### J.A.R.V.I.S. Must Never

- Invent candidate information.
- Submit unverified legal declarations.
- Bypass CAPTCHA, MFA, anti-bot controls, or access restrictions.
- Ignore applicable portal terms or restrictions.
- Treat an uncertain submission as successful.
- Send a success notification without verified submission evidence.

Every automated action must be auditable.

# 9. Development and Teaching Method

The project will be developed incrementally, with learning and verification built into each phase.

For every service or major feature:

1. Explain the concept in beginner-friendly language.
2. Explain why the component is needed.
3. Explain its place in the architecture.
4. Define its API or event contract.
5. Create the folder structure.
6. Provide complete contents for every new or modified file.
7. Explain important code and configuration.
8. Run the service locally.
9. Test its endpoints independently.
10. Integrate it with another service.
11. Test success and failure scenarios.
12. Fix and understand issues before moving forward.

The learner should understand how services communicate — not merely copy code that happens to work.

Particular attention will be given to:

- API URLs.
- Ports.
- Request and response formats.
- DNS.
- Service discovery.
- Authentication.
- Timeouts.
- Retries.
- Network failures.
- Asynchronous messaging.

# 10. Development Roadmap

The roadmap is provisional and may be adjusted as service boundaries are validated.

| Phase | Scope |
|---|---|
| 0 | Windows development environment, Git, Docker, project structure, architecture documentation |
| 1 | Microservices fundamentals, API Gateway, service communication foundations |
| 2 | Candidate Service and verified candidate knowledge base |
| 3 | Job Discovery Service and source integrations |
| 4 | Job Intelligence Service |
| 5 | Matching Service |
| 6 | Resume Service and resume versioning |
| 7 | Resume Quality Assurance Service |
| 8 | Application Service and authorization policies |
| 9 | RabbitMQ fundamentals and Notification Service |
| 10 | Preparation Service |
| 11 | Tracking Service and analytics |
| 12 | React dashboard and end-to-end integration |
| 13 | Security, observability, resilience, deployment, and final testing |

No phase should be marked complete without its acceptance tests passing.

# 11. Initial Candidate Search Preferences

The initial search configuration reflects the candidate's current objectives.

These values should be editable through the application rather than hardcoded into business logic.

| Preference | Initial Value |
|---|---|
| Primary Target | SDE-1 |
| Secondary Targets | Cloud and DevOps |
| Target Experience Band | 1–2 years |
| Target Compensation | ₹18+ LPA |
| Preferred Locations | Bengaluru, Hyderabad, Pune, Noida, NCR |
| Current Compensation Band | ₹4–6 LPA |
| Notice Period | 90 days |

These are search preferences, not promises of eligibility or hiring outcomes.

The system must distinguish professional experience from academic and personal project work.

# 12. Repository Structure

The repository will be organized around independently testable services.

The exact structure will evolve as implementation begins.

```text
JARVIS/
│
├── frontend/
│   └── React Dashboard
│
├── services/
│   ├── api-gateway/
│   ├── candidate-service/
│   ├── discovery-service/
│   ├── job-intelligence-service/
│   ├── matching-service/
│   ├── resume-service/
│   ├── quality-assurance-service/
│   ├── application-service/
│   ├── notification-service/
│   ├── preparation-service/
│   └── tracking-service/
│
├── shared/
│   ├── API and Event Contracts
│   └── Shared Development Utilities
│
├── infrastructure/
│   ├── docker/
│   ├── rabbitmq/
│   └── monitoring/
│
├── storage/
│   ├── original-resumes/
│   ├── tailored-resumes/
│   ├── job-descriptions/
│   └── temporary/
│
├── config/
│   └── application-policies/
│
├── scripts/
│
├── docs/
│
├── tests/
│
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

This is a planned structure, not a claim that these directories or services have already been created.

# 13. Local Development Environment

The initial development environment is Windows 11.

### Expected Tools

- Python 3.12 or a compatible pinned version.
- Node.js LTS.
- npm.
- Docker Desktop.
- Git.
- Visual Studio Code or another preferred IDE.
- Postman or FastAPI Swagger UI for API testing.

Development will begin locally.

Cloud deployment will be considered after the local system is stable, tested, secured, and documented.

# 14. Testing Strategy

Testing is required at multiple levels.

## 14.1 Unit Tests

Test service business logic independently, including:

- Validation.
- Matching rules.
- Resume transformations.
- Policy evaluation.

## 14.2 API Tests

Verify:

- Correct HTTP methods and status codes.
- Request validation.
- Response schemas.
- Authentication and authorization.
- Error responses.
- Timeout and dependency failure behaviour.

## 14.3 Integration Tests

Verify:

- Service-to-service communication.
- Database interactions.
- Message publishing and consumption.
- Provider adapters.

## 14.4 End-to-End Tests

Verify complete workflows, including:

1. Discover a job.
2. Reject Easy Apply.
3. Analyse an eligible external job.
4. Match the candidate.
5. Generate a tailored resume.
6. Validate the resume.
7. Apply under an approved policy.
8. Verify submission.
9. Send the email notification.
10. Create a preparation track.
11. Record the application in tracking.

Test environments must use controlled test data and must not submit unintended real applications.

# 15. Security, Privacy, and Reliability

Security and reliability must be considered from the beginning.

Key requirements:

- Keep secrets out of source control.
- Use service-to-service authentication where required.
- Validate and constrain incoming data.
- Apply least-privilege access.
- Protect candidate documents and personal information.
- Keep audit logs for application actions.
- Use timeouts and bounded retries.
- Make event consumers idempotent to prevent duplicate notifications or processing.
- Handle failed messages and dead-letter queues.
- Avoid logging passwords, API keys, tokens, or unnecessary personal data.
- Define secure backup, retention, and deletion practices before production deployment.

# 16. Current Project Status

At the time this README is created:

- Product requirements have been discussed.
- Microservices architecture has been selected as the direction.
- The initial technology stack has been identified.
- Windows 11 local-first development has been selected.
- Implementation has not started.
- Environment verification is pending.
- Exact service boundaries still need detailed design.
- API contracts are not yet finalized.
- API Gateway selection is pending.
- Database ownership and event schemas need detailed design.

This README documents the intended product and development direction.

It does not claim that any service, automation, integration, or dashboard is already operational.

# 17. Guiding Principles

1. **Accuracy Before Automation:** Never invent candidate facts.
2. **Master Data Protection:** Generate every tailored resume from verified source data.
3. **Explicit Authorization:** Automatic applications must follow approved policies.
4. **Verified Outcomes:** Record success only when reliable confirmation exists.
5. **Service Ownership:** Services communicate through APIs and events, not by modifying each other's data.
6. **Provider Independence:** The product must not be tied to one LLM vendor.
7. **Observable Workflows:** Important actions and failures must be traceable.
8. **Learn by Building:** Understand, implement, test, debug, and then proceed.
9. **Incremental Delivery:** Build working services, not a collection of empty folders.
10. **Human Control:** The candidate remains responsible for consequential and legally significant decisions.

---

**J.A.R.V.I.S. — From Job Discovery to Interview Readiness.**
