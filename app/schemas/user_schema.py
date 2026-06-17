"""Pydantic schemas for User operations."""

import re
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, field_validator


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None
    emp_id: str  # employee identifier used for voter registration

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters")
        if len(v) > 128:
            raise ValueError("Password must be at most 128 characters")
        return v

    @field_validator("emp_id")
    @classmethod
    def emp_id_format(cls, v: str) -> str:
        v = v.strip()
        if not v or len(v) < 2:
            raise ValueError("Employee ID must be at least 2 characters")
        if len(v) > 50:
            raise ValueError("Employee ID must be at most 50 characters")
        return v

    @field_validator("full_name")
    @classmethod
    def full_name_length(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            v = v.strip()
            if len(v) > 255:
                raise ValueError("Full name must be at most 255 characters")
        return v


class UserResponse(BaseModel):
    id: str
    email: str
    emp_id: Optional[str] = None
    full_name: Optional[str] = None
    is_active: bool
    created_at: datetime
    roles: List[str] = []

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    is_active: Optional[bool] = None


class PasswordChange(BaseModel):
    current_password: str
    new_password: str

    @field_validator("new_password")
    @classmethod
    def new_password_strength(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("New password must be at least 6 characters")
        if len(v) > 128:
            raise ValueError("New password must be at most 128 characters")
        return v


class AssignRoleRequest(BaseModel):
    role_name: str
