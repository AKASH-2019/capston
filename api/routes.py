from fastapi import APIRouter
from pydantic import BaseModel
from agents.main_agent import BrandAnalysisAgent

router = APIRouter()
agent = BrandAnalysisAgent()

# Request schema
class URLRequest(BaseModel):
    url: str

# Response route
@router.post("/analyze-brand")
def analyze_brand(request: URLRequest):
    try:
        result = agent.run(request.url)
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }