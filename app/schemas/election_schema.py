"""Pydantic schemas for Election, Candidate, and Voter operations."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, field_validator


# --- Election ---
class ElectionCreate(BaseModel):
    organization_id: str
    title: str
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: str) -> str:
        v = v.strip()
        if not v or len(v) < 3:
            raise ValueError("Election title must be at least 3 characters")
        if len(v) > 255:
            raise ValueError("Election title must be at most 255 characters")
        return v

    @field_validator("description")
    @classmethod
    def description_length(cls, v: Optional[str]) -> Optional[str]:
        if v and len(v) > 2000:
            raise ValueError("Description must be at most 2000 characters")
        return v


class ElectionUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            v = v.strip()
            if len(v) < 3:
                raise ValueError("Election title must be at least 3 characters")
            if len(v) > 255:
                raise ValueError("Election title must be at most 255 characters")
        return v


class ElectionResponse(BaseModel):
    id: str
    organization_id: str
    title: str
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime
    status: str
    created_by: str
    created_at: datetime
    candidates: List["CandidateResponse"] = []
    total_votes: Optional[int] = 0

    class Config:
        from_attributes = True


# --- Candidate ---
class CandidateCreate(BaseModel):
    name: str
    description: Optional[str] = None

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v: str) -> str:
        v = v.strip()
        if not v or len(v) < 2:
            raise ValueError("Candidate name must be at least 2 characters")
        if len(v) > 255:
            raise ValueError("Candidate name must be at most 255 characters")
        return v


class CandidateResponse(BaseModel):
    id: str
    election_id: str
    name: str
    description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# --- Voter ---
class VoterAdd(BaseModel):
    identifier: str  # can be user UUID or employee ID


class VoterBulkAdd(BaseModel):
    user_ids: List[str]


class VoterResponse(BaseModel):
    id: str
    user_id: str
    election_id: str
    is_eligible: bool
    emp_id: Optional[str] = None
    email: Optional[str] = None

    class Config:
        from_attributes = True
