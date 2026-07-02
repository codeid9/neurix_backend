from fastapi import FastAPI

app = FastAPI(
    title="Neurix API",
    version="1.0.0",
    description="AI RAG Backend"
)


@app.get("/")
def root():
    return {
        "message": "Neurix API is running 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }