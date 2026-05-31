# RoadWatch API Contracts

## Users / Auth
- `POST /api/users/register`: Register a new user
- `POST /api/users/login`: Authenticate and receive a JWT
- `GET /api/users/me`: Get current user details

## Complaints
- `POST /api/complaints/`: Create a new complaint (triggers AI service if image included)
- `GET /api/complaints/`: List complaints
- `GET /api/complaints/{id}`: Get complaint details
- `PUT /api/complaints/{id}/status`: Update complaint status

## Projects
- `GET /api/projects/`: List projects
- `POST /api/projects/`: Create a new project

## Road Health (Analytics)
- `GET /api/health/`: Get road health metrics

## AI Service (Internal API)
- `POST /analyze_image`: Receives an image and returns JSON with issue type, severity, and summary.
