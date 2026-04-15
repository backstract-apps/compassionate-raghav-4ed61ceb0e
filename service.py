from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_incidents(request: Request, db: Session):

    query = db.query(models.Incidents)

    incidents_all = query.all()
    incidents_all = (
        [new_data.to_dict() for new_data in incidents_all]
        if incidents_all
        else incidents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_all": incidents_all},
    }
    return res


async def get_incidents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Incidents)
    query = query.filter(and_(models.Incidents.id == id))

    incidents_one = query.first()

    incidents_one = (
        (
            incidents_one.to_dict()
            if hasattr(incidents_one, "to_dict")
            else vars(incidents_one)
        )
        if incidents_one
        else incidents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_one": incidents_one},
    }
    return res


async def post_incidents(
    request: Request,
    db: Session,
    raw_data: schemas.PostIncidents,
):
    text: str = raw_data.text
    current_blame: str = raw_data.current_blame
    shift_count: Union[int, float] = raw_data.shift_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "text": text,
        "shift_count": shift_count,
        "created_at_dt": created_at_dt,
        "current_blame": current_blame,
    }
    new_incidents = models.Incidents(**record_to_be_added)
    db.add(new_incidents)
    db.commit()
    db.refresh(new_incidents)
    incidents_inserted_record = new_incidents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_inserted_record": incidents_inserted_record},
    }
    return res


async def put_incidents_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutIncidentsId,
):
    id: Union[int, float] = raw_data.id
    text: str = raw_data.text
    current_blame: str = raw_data.current_blame
    shift_count: Union[int, float] = raw_data.shift_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Incidents)
    query = query.filter(and_(models.Incidents.id == id))
    incidents_edited_record = query.first()

    if incidents_edited_record:
        for key, value in {
            "id": id,
            "text": text,
            "shift_count": shift_count,
            "created_at_dt": created_at_dt,
            "current_blame": current_blame,
        }.items():
            setattr(incidents_edited_record, key, value)

        db.commit()

        db.refresh(incidents_edited_record)

        incidents_edited_record = (
            incidents_edited_record.to_dict()
            if hasattr(incidents_edited_record, "to_dict")
            else vars(incidents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_edited_record": incidents_edited_record},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJ0ZXN0LnRlc3QxQHlvcG1haWwuY29tIiwgInVzZXJfaWQiOiAiMGZjNjExM2Q0ODcwNDRkN2FlYWRmYTg2YzhjM2ZhZjIiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjExMiIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMSIsICJ1c2VyX25hbWUiOiAidGVzdDMiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzY4NTQ5MDUsICJleHBpcnlfdGltZSI6IDE3NzY4NTQ5MDV99nLQ2aD9OQql38iEo3hJ-UcAfLU0mAsf8bz13iYjAa-NXvA0CbA2P40yjaJSe3rHOHMpKiOZ5g7q0xhdGlMEDw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_6b9fc896a33646c6b38be5a225a10fc3",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """lw2TY0mff-A-tFqAmczpXKAdaW9gDor4fRvXOj7hUyU="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_blame_history(request: Request, db: Session):

    query = db.query(models.BlameHistory)

    blame_history_all = query.all()
    blame_history_all = (
        [new_data.to_dict() for new_data in blame_history_all]
        if blame_history_all
        else blame_history_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blame_history_all": blame_history_all},
    }
    return res


async def get_blame_history_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BlameHistory)
    query = query.filter(and_(models.BlameHistory.id == id))

    blame_history_one = query.first()

    blame_history_one = (
        (
            blame_history_one.to_dict()
            if hasattr(blame_history_one, "to_dict")
            else vars(blame_history_one)
        )
        if blame_history_one
        else blame_history_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blame_history_one": blame_history_one},
    }
    return res


async def post_blame_history(
    request: Request,
    db: Session,
    raw_data: schemas.PostBlameHistory,
):
    incident_id: Union[int, float] = raw_data.incident_id
    previous_blame: str = raw_data.previous_blame
    new_blame: str = raw_data.new_blame
    changed_at_dt: str = convert_to_datetime(raw_data.changed_at_dt)

    record_to_be_added = {
        "new_blame": new_blame,
        "incident_id": incident_id,
        "changed_at_dt": changed_at_dt,
        "previous_blame": previous_blame,
    }
    new_blame_history = models.BlameHistory(**record_to_be_added)
    db.add(new_blame_history)
    db.commit()
    db.refresh(new_blame_history)
    blame_history_inserted_record = new_blame_history.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blame_history_inserted_record": blame_history_inserted_record},
    }
    return res


async def put_blame_history_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBlameHistoryId,
):
    id: Union[int, float] = raw_data.id
    incident_id: Union[int, float] = raw_data.incident_id
    previous_blame: str = raw_data.previous_blame
    new_blame: str = raw_data.new_blame
    changed_at_dt: str = convert_to_datetime(raw_data.changed_at_dt)

    query = db.query(models.BlameHistory)
    query = query.filter(and_(models.BlameHistory.id == id))
    blame_history_edited_record = query.first()

    if blame_history_edited_record:
        for key, value in {
            "id": id,
            "new_blame": new_blame,
            "incident_id": incident_id,
            "changed_at_dt": changed_at_dt,
            "previous_blame": previous_blame,
        }.items():
            setattr(blame_history_edited_record, key, value)

        db.commit()

        db.refresh(blame_history_edited_record)

        blame_history_edited_record = (
            blame_history_edited_record.to_dict()
            if hasattr(blame_history_edited_record, "to_dict")
            else vars(blame_history_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blame_history_edited_record": blame_history_edited_record},
    }
    return res


async def delete_blame_history_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BlameHistory)
    query = query.filter(and_(models.BlameHistory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        blame_history_deleted = record_to_delete.to_dict()
    else:
        blame_history_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blame_history_deleted": blame_history_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_incidents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Incidents)
    query = query.filter(and_(models.Incidents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        incidents_deleted = record_to_delete.to_dict()
    else:
        incidents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_deleted": incidents_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """lw2TY0mff-A-tFqAmczpXKAdaW9gDor4fRvXOj7hUyU=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """lw2TY0mff-A-tFqAmczpXKAdaW9gDor4fRvXOj7hUyU="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
