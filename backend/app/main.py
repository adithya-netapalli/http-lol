from fastapi import FastAPI

app = FastAPI(
    title="HTTP.LOL API",
    description="Backend API for HTTP.LOL",
    version="1.0.0"
)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy"
    }