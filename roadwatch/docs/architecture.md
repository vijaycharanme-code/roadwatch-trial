# RoadWatch Architecture

## Overview
RoadWatch is composed of several microservices coordinated via Docker Compose:
- **FastAPI Backend:** Handles all core business logic, including complaints, projects, and notifications.
- **PostgreSQL Database:** The central persistent store.
- **AI Service:** A dedicated FastAPI wrapper around MiniCPM-V for image analysis.
- **React Dashboard:** The web-based UI for governments and public transparency.
- **Flutter Mobile App:** The interface for citizens to submit complaints.
- **Nginx:** Reverse proxy to route requests to the appropriate services.

## Services Diagram (Abstract)
Citizen (Flutter) -> Nginx -> FastAPI Backend -> PostgreSQL
Admin (React) -> Nginx -> FastAPI Backend -> PostgreSQL
FastAPI Backend -> AI Service
FastAPI Backend <-> PostgreSQL

## Authentication
JWT-based authentication is handled by the FastAPI Backend.
