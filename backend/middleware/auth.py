import os
from pathlib import Path
from typing import Optional
from uuid import UUID

import requests
from dotenv import load_dotenv
from fastapi import Header, HTTPException, status
from fastapi import Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.organization import Organization
from backend.models.organization_member import OrganizationMember

load_dotenv()
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def get_authenticated_user_id(authorization: Optional[str]) -> UUID:
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required.")

    scheme, separator, token = authorization.partition(" ")
    if not separator or scheme.lower() != "bearer" or not token.strip():
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="A valid Bearer token is required.")
    token = token.strip()
    supabase_url = os.getenv("SUPABASE_URL")
    anon_key = os.getenv("SUPABASE_ANON_KEY")
    if not supabase_url or not anon_key:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Authentication service unavailable.")

    try:
        response = requests.get(
            f"{supabase_url.rstrip('/')}/auth/v1/user",
            headers={"Authorization": f"Bearer {token}", "apikey": anon_key},
            timeout=10,
        )
    except requests.RequestException:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Unable to verify authentication.")

    if response.status_code in (400, 401, 403):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired authentication.")
    if response.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Authentication service could not verify the token.",
        )

    try:
        user_id = response.json().get("id")
    except (ValueError, AttributeError):
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Authentication service returned an invalid response.",
        )
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication user is unavailable.")
    try:
        return UUID(str(user_id))
    except (TypeError, ValueError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication user.")


def get_organization_context(
    db: Session = Depends(get_db),
    authorization: Optional[str] = Header(default=None),
    x_organization_id: Optional[str] = Header(default=None, alias="X-Organization-ID"),
):
    user_id = get_authenticated_user_id(authorization)

    memberships = (
        db.query(OrganizationMember)
        .join(Organization, Organization.id == OrganizationMember.organization_id)
        .filter(
            OrganizationMember.user_id == user_id,
            OrganizationMember.status == "active",
            Organization.is_active.is_(True),
        )
        .all()
    )

    if not memberships:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is not a member of an active organization.",
        )

    if x_organization_id:
        try:
            requested = UUID(x_organization_id)
        except (TypeError, ValueError):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid organization ID.")
        membership = next((item for item in memberships if item.organization_id == requested), None)
        if membership is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User does not belong to the requested organization.",
            )
        return user_id, requested

    if len(memberships) == 1:
        return user_id, memberships[0].organization_id

    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Organization context is required because the user belongs to multiple organizations.",
    )