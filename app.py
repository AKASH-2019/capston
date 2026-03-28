from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="AI Brand Analysis API",
    description="Analyze website and extract brand intelligence",
    version="1.0"
)

app.include_router(router)

# Root endpoint
@app.get("/")
def home():
    return {"message": "Brand Analysis API Running 🚀"}