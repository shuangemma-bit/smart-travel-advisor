from pydantic import BaseModel, Field

class ActivityResponse(BaseModel):
    id: int
    name : str = Field(min_length=1)
    category: str
    locations: str
    price_aud: int =Field(ge=0)