from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReferralClicks(BaseModel):
    waitlist_entry_id: Optional[Union[int, float]]=None
    ip_hash: Optional[str]=None
    converted: Optional[Union[int, float]]=None
    clicked_at_dt: Optional[Any]=None


class ReadReferralClicks(BaseModel):
    waitlist_entry_id: Optional[Union[int, float]]=None
    ip_hash: Optional[str]=None
    converted: Optional[Union[int, float]]=None
    clicked_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WaitlistEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    referral_code: str
    referred_by_code: Optional[str]=None
    referral_count: Optional[Union[int, float]]=None
    queue_position: Optional[Union[int, float]]=None
    email_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWaitlistEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    referral_code: str
    referred_by_code: Optional[str]=None
    referral_count: Optional[Union[int, float]]=None
    queue_position: Optional[Union[int, float]]=None
    email_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAdminUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWaitlistEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    referral_code: str = Field(..., max_length=50)
    referred_by_code: Optional[str]=None
    referral_count: Optional[Union[int, float]]=None
    queue_position: Optional[Union[int, float]]=None
    email_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWaitlistEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    referral_code: str = Field(..., max_length=50)
    referred_by_code: Optional[str]=None
    referral_count: Optional[Union[int, float]]=None
    queue_position: Optional[Union[int, float]]=None
    email_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReferralClicks(BaseModel):
    waitlist_entry_id: Optional[Union[int, float]]=None
    ip_hash: Optional[str]=None
    converted: Optional[Union[int, float]]=None
    clicked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralClicksId(BaseModel):
    id: str = Field(..., max_length=100)
    waitlist_entry_id: Optional[Union[int, float]]=None
    ip_hash: Optional[str]=None
    converted: Optional[Union[int, float]]=None
    clicked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetReferralClicksIdQueryParams(BaseModel):
    """Query parameter validation for get_referral_clicks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWaitlistEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_waitlist_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWaitlistEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_waitlist_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralClicksIdQueryParams(BaseModel):
    """Query parameter validation for delete_referral_clicks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
