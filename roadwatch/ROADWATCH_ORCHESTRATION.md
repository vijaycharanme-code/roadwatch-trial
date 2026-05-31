# ROADWATCH - System Architecture and Orchestration

This document defines the specialized sub-agents, their responsibilities, and the deliverables for the RoadWatch Smart Road Governance Platform.

## 1. System Architect
- **Responsibilities:** Define folder structure, service architecture, API contracts, integration plan, and deployment plan.
- **Deliverables:** ROADWATCH_ORCHESTRATION.md, docs/architecture.md, docs/api.md

## 2. Database Engineer
- **Responsibilities:** Design and implement the PostgreSQL database schema and SQLAlchemy models.
- **Deliverables:** db_scripts/schema.sql, backend/app/models/models.py, backend/app/core/database.py

## 3. Backend Engineer
- **Responsibilities:** Build the FastAPI backend and core REST APIs.
- **Deliverables:** backend/app/main.py, backend/app/routers/*.py

## 4. Flutter Engineer
- **Responsibilities:** Develop the Citizen Mobile Application using Flutter.
- **Deliverables:** mobile/pubspec.yaml, mobile/lib/*.dart

## 5. Dashboard Engineer
- **Responsibilities:** Develop the Government Dashboard and Public Transparency Portal using React.
- **Deliverables:** dashboard/package.json, dashboard/src/*.js

## 6. AI Engineer
- **Responsibilities:** Integrate MiniCPM-V for issue detection and severity classification.
- **Deliverables:** ai_service/main.py

## 7. GIS Engineer
- **Responsibilities:** Integrate OpenStreetMap and Leaflet for maps and spatial analytics.
- **Deliverables:** Map components in React and Flutter.

## 8. Analytics Engineer
- **Responsibilities:** Calculate Road Health Scores and resolution metrics.
- **Deliverables:** Analytics APIs in backend/app/routers/health.py.

## 9. Transparency Engineer
- **Responsibilities:** Implement the public portal and budget tracking modules.
- **Deliverables:** Transparency APIs and dashboard views.

## 10. UI/UX Designer
- **Responsibilities:** Design the interface for mobile and dashboard.
- **Deliverables:** Design system specifications (Colors, Typography).

## 11. Notification Engineer
- **Responsibilities:** Implement the push and email notification system.
- **Deliverables:** Notification models and APIs.

## 12. QA Engineer
- **Responsibilities:** Implement tests.
- **Deliverables:** backend/tests/*.py

## 13. DevOps Engineer
- **Responsibilities:** Setup Docker, docker-compose, and Nginx.
- **Deliverables:** docker-compose.yml, Dockerfiles, nginx.conf

## 14. Documentation Engineer
- **Responsibilities:** Provide project guides.
- **Deliverables:** README.md updates, API docs.
