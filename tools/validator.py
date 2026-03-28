from pydantic import BaseModel
from typing import List, Optional

class BrandIdentity(BaseModel):
    brand_name: str
    mission: str
    usp: List[str]

class TargetAudience(BaseModel):
    age_group: Optional[str]
    customer_type: Optional[List[str]]
    geographic_focus: Optional[List[str]]

class Product(BaseModel):
    name: str
    features: List[str]
    post_content: str
    captions: List[str]

class BrandTone(BaseModel):
    tone: str
    style: str

class FinalSchema(BaseModel):
    brand_identity: BrandIdentity
    target_audience: TargetAudience
    products_services: List[Product]
    brand_tone: BrandTone


def validate(data: dict):
    try:
        validated = FinalSchema(**data)
        return validated.dict()
    except Exception as e:
        return {"error": str(e)}