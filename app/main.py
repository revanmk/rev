from fastapi import FastAPI

app = FastAPI(
    title="Job Intelligence Agent",
    description="AI-powered job extraction and intelligence system",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "job-intelligence-agent",
        "version": "0.1.0",
    }