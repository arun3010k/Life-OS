# api/main.py
from fastapi import FastAPI
from config import config

# Initialize the FastAPI app
app = FastAPI(
    title="LifeOS API",
    description="Local productivity intelligence system for Raspberry Pi",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {
        "message": "LifeOS API is running",
        "environment": config.ENVIRONMENT
    }

@app.get("/admin/health")
def health_check():
    """Returns system health status"""
    return {
        "status": "healthy",
        "environment": config.ENVIRONMENT,
        # We will add DB size and memory usage here later
    }

if __name__ == "__main__":
    import uvicorn
    # Start the server using the settings from your .env file
    uvicorn.run("api.main:app", host=config.HOST, port=config.PORT, reload=True)