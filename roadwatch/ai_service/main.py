from fastapi import FastAPI, UploadFile, File
import random

app = FastAPI(title="RoadWatch AI Service")

@app.post("/analyze_image")
async def analyze_image(file: UploadFile = File(...)):
    # Placeholder for actual MiniCPM-V integration
    issues = ["Pothole", "Road Cracks", "Water Logging", "Garbage Overflow", "Surface Damage"]
    issue_type = random.choice(issues)
    severities = ["Low", "Medium", "High"]
    severity = random.choice(severities)

    return {
        "issue_type": issue_type,
        "severity": severity,
        "confidence": round(random.uniform(0.75, 0.99), 2),
        "summary": f"{severity} severity {issue_type.lower()} detected.",
        "recommended_action": f"Inspect and repair {issue_type.lower()}."
    }

@app.get("/")
def read_root():
    return {"message": "RoadWatch AI Service Running"}
