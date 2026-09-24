from pydantic import BaseModel, Field


class CreateCaseRequest(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    summary: str = Field(min_length=10, max_length=5000)


class UpdateCaseRequest(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    summary: str = Field(min_length=10, max_length=5000)
    priority: str = Field(pattern="^(low|medium|high|urgent)$")
    status: str = Field(pattern="^(open|approved|resolved)$")


class ApproveCaseRequest(BaseModel):
    note: str = Field(default="Approved", max_length=1000)


class AssignCaseRequest(BaseModel):
    engineer_id: str = Field(min_length=1, max_length=100)
