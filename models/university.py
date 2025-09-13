from __future__ import annotations

from typing import Optional, List, Annotated
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field, EmailStr, StringConstraints

from .address import AddressBase



class UniversityBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="University ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    name: str = Field(
        ...,
        description="Name of the university",
        json_schema_extra={"example": "Columbia University"},
    )
    email: EmailStr = Field(
        ...,
        description="Email contact info of the university",
        json_schema_extra={"example": "info@columbia.edu"},
    )
    phone: Optional[str] = Field(
        None,
        description="Contact phone number in any reasonable format.",
        json_schema_extra={"example": "+1-212-555-0199"},
    )
    est_date: Optional[date] = Field(
        None,
        description="Date Established (YYYY-MM-DD).",
        json_schema_extra={"example": "1815-12-10"},
    )

    address: AddressBase = Field(
        default_factory=lambda: [
            AddressBase(
                id="550e8400-e29b-41d4-a716-446655440000",
                street="116",
                city="New York",
                state="New York",
                postal_code="10027",
                country="US",
            )
        ],
        description="Address of the university's main campus",
        json_schema_extra={
            "example": 
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "street": "123 Main St",
                    "city": "London",
                    "state": None,
                    "postal_code": "SW1A 1AA",
                    "country": "UK",
                }
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "abc1234",
                    "name": "Ada",
                    "email": "ada@example.com",
                    "phone": "+1-212-555-0199",
                    "est_date": "1815-12-10",
                    "address": {
                        "id": "550e8400-e29b-41d4-a716-446655440000",
                        "street": "123 Main St",
                        "city": "London",
                        "state": None,
                        "postal_code": "SW1A 1AA",
                        "country": "UK",
                    },
                }
            ]
        }
    }


class UniversityCreate(UniversityBase):
    """Creation payload for a University."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Columbia",
                    "email": "grace.hopper@navy.mil",
                    "phone": "+1-202-555-0101",
                    "est_date": "1906-12-09",
                    "address": 
                        {
                            "id": "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa",
                            "street": "1701 E St NW",
                            "city": "Washington",
                            "state": "DC",
                            "postal_code": "20552",
                            "country": "USA",
                        }
                }
            ]
        }
    }


class UniversityUpdate(BaseModel):
    """University update; supply only fields to change."""
    id: Optional[UUID] = Field(
        None, description="University ID", json_schema_extra={"example": "ab1234"}
    )
    name: Optional[str] = Field(None, json_schema_extra={"example": "Columbia"})
    email: Optional[EmailStr] = Field(None, json_schema_extra={"example": "info@columbia.edu"})
    phone: Optional[str] = Field(None, json_schema_extra={"example": "+44 20 7946 0958"})
    est_date: Optional[date] = Field(None, json_schema_extra={"example": "1815-12-10"})
    address: Optional[AddressBase] = Field(
        None,
        description="New Address",
        json_schema_extra={
            "example": 
                {
                    "id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                    "street": "10 Downing St",
                    "city": "London",
                    "state": None,
                    "postal_code": "SW1A 2AA",
                    "country": "UK",
                }
            
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"name": "UWM"},
                {"phone": "+1-415-555-0199"},
                {
                    "address": 
                        {
                            "id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                            "street": "10 Downing St",
                            "city": "London",
                            "state": None,
                            "postal_code": "SW1A 2AA",
                            "country": "UK",
                        }
                    
                },
            ]
        }
    }


class UniversityRead(UniversityBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated University ID.",
        json_schema_extra={"example": "99999999-9999-4999-8999-999999999999"},
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "99999999-9999-4999-8999-999999999999",
                    "name": "USC",
                    "email": "ada@example.com",
                    "phone": "+1-212-555-0199",
                    "est_date": "1815-12-10",
                    "address": 
                        {
                            "id": "550e8400-e29b-41d4-a716-446655440000",
                            "street": "123 Main St",
                            "city": "London",
                            "state": None,
                            "postal_code": "SW1A 1AA",
                            "country": "UK",
                        }
                    ,
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
