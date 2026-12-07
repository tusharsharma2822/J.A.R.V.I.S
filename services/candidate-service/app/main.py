from fastapi import FastAPI

app = FastAPI(
    title = "J.A.R.V.I.S Candidate Service",
    description = "Candidate Management Microservice",
    version = "0.1.0"
)

@app.get("/health", tags=["health"])
def health_check():
    return {
        "service": "candidate-service",
        "status": "healthy",
        "version": "0.1.0"
    }