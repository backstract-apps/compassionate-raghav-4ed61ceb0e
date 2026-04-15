from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Incidents(BaseModel):
    text: Optional[str]=None
    current_blame: Optional[str]=None
    shift_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadIncidents(BaseModel):
    text: Optional[str]=None
    current_blame: Optional[str]=None
    shift_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BlameHistory(BaseModel):
    incident_id: Optional[Union[int, float]]=None
    previous_blame: Optional[str]=None
    new_blame: Optional[str]=None
    changed_at_dt: Optional[Any]=None


class ReadBlameHistory(BaseModel):
    incident_id: Optional[Union[int, float]]=None
    previous_blame: Optional[str]=None
    new_blame: Optional[str]=None
    changed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostIncidents(BaseModel):
    text: Optional[str]=None
    current_blame: Optional[str]=None
    shift_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIncidentsId(BaseModel):
    id: Union[int, float] = Field(...)
    text: Optional[str]=None
    current_blame: Optional[str]=None
    shift_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostBlameHistory(BaseModel):
    incident_id: Optional[Union[int, float]]=None
    previous_blame: Optional[str]=None
    new_blame: Optional[str]=None
    changed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBlameHistoryId(BaseModel):
    id: Union[int, float] = Field(...)
    incident_id: Optional[Union[int, float]]=None
    previous_blame: Optional[str]=None
    new_blame: Optional[str]=None
    changed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetIncidentsIdQueryParams(BaseModel):
    """Query parameter validation for get_incidents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBlameHistoryIdQueryParams(BaseModel):
    """Query parameter validation for get_blame_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBlameHistoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_blame_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIncidentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_incidents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
