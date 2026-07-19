from fastapi import FastAPI

app = FastAPI(
    title="Albaranes AI",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "mensaje": "🚀 Albaranes AI funcionando correctamente"
    }