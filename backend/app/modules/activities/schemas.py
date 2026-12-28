from pydantic import BaseModel, Field,ConfigDict

class ActivityResponse(BaseModel):

    #from_attributes=True 允许 Pydantic 从 ORM 对象的属性读取数据。
    model_config = ConfigDict(from_attributes=True)

    id: int
    name : str = Field(min_length=1)
    category: str
    locations: str
    price_aud: int =Field(ge=0)