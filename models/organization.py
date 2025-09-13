from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field, EmailStr, StringConstraints

from .address import AddressBase



class OrganizationBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Organization ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    name: str = Field(
        ...,
        description="Name of the organization",
        json_schema_extra={"example": "Microsoft"},
    )
    email: EmailStr = Field(
        ...,
        description="Email contact info of the organization",
        json_schema_extra={"example": "info@microsoft.com"},
    )
    phone: Optional[str] = Field(
        None,
        description="Contact phone number in any reasonable format.",
        json_schema_extra={"example": "+1-212-555-0199"},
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
        description="Address of the organization's HQ",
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
                    "name": "Microsoft",
                    "email": "info@microsoft.com",
                    "phone": "+1-212-555-0199",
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


class OrganizationCreate(OrganizationBase):
    """Creation payload for an Organization."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Microsoft",
                    "email": "info@microsoft.com",
                    "phone": "+1-202-555-0101",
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


class OrganizationUpdate(BaseModel):
    """Organization update; supply only fields to change."""
    id: Optional[UUID] = Field(
        None, description="Organization ID", json_schema_extra={"example": "ab1234"}
    )
    name: Optional[str] = Field(None, json_schema_extra={"example": "Microsoft"})
    email: Optional[EmailStr] = Field(None, json_schema_extra={"example": "info@microsoft.com"})
    phone: Optional[str] = Field(None, json_schema_extra={"example": "+44 20 7946 0958"})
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
                {
                    "address": 
                        {
                            "id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                            "street": "10 Downing St",
                            "city": "London",
                            "state": "NJ",
                            "postal_code": "SW1A 2AA",
                            "country": "UK",
                        }
                    
                },
            ]
        }
    }


class OrganizationRead(OrganizationBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Organization ID.",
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
                    "name": "Google",
                    "email": "info@google.com",
                    "phone": "+1-212-555-0199",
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
