from fastapi import FastAPI

app = FastAPI(
    title="WorkFlow-App API",
    description="API para gestão e acompanhamento de fluxos de trabalho.",
    version="0.1.0",
)


@app.get("/", tags=["Sistema"])
def read_root():
    return {
        "status": "online",
        "message": "API do WorkFlow-App funcionando!",
    }


@app.get("/health", tags=["Sistema"])
def health_check():
    return {"status": "healthy"}
