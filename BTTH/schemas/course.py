from pydantic import BaseModel, ConfigDict

class CourseResponse(BaseModel):
    id: int
    name: str
    status: str

    model_config = ConfigDict(from_attributes=True)