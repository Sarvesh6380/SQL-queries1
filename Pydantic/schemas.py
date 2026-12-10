from pydantic import BaseModel, ConfigDict


class EmployeeCreate(BaseModel):
    FirstName: str
    Email: str
    Salary: float


class EmployeeResponse(EmployeeCreate):
    EmployeeID: int
/   model_config = ConfigDict(from_attributes=True)  /