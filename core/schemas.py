from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class BoundaryTestCase(BaseModel):
    """One executable, API-focused test idea generated from an OpenAPI spec."""

    model_config = ConfigDict(extra="forbid")

    case_id: str = Field(pattern=r"^TC-\d{3}$")
    title: str = Field(min_length=1)
    category: Literal["positive", "boundary", "negative", "security"]
    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS", "TRACE"]
    path: str = Field(pattern=r"^/")
    path_parameters: dict[str, str] = Field(default_factory=dict)
    query_parameters: dict[str, Any] = Field(default_factory=dict)
    headers: dict[str, str] = Field(default_factory=dict)
    request_body: dict[str, Any] | None = None
    expected_status_code: int = Field(ge=100, le=599)
    expected_behavior: str = Field(min_length=1)
    rationale: str = Field(min_length=1)


class BoundaryTestSuite(BaseModel):
    """A fixed-size, validated set of ten generated API boundary test cases."""

    model_config = ConfigDict(extra="forbid")

    source_api_title: str = Field(min_length=1)
    cases: list[BoundaryTestCase] = Field(min_length=10, max_length=10)


class Company(BaseModel):
    model_config = ConfigDict(extra="ignore")

    name: str
    catchPhrase: str


class UserResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1)
    username: str
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    company: Company


class PostResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    userId: int = Field(..., gt=0)
    id: int = Field(..., gt=0)
    title: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)
