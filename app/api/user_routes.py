"""User management API routes (admin-only + self-service)."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_role, get_current_user
from app.core.security import verify_password, hash_password
from app.models.user import User
from app.schemas.user_schema import UserResponse, UserUpdate, PasswordChange, AssignRoleRequest
from app.repositories.user_repository import UserRepository

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/", response_model=List[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(require_role("SUPER_ADMIN", "ORG_ADMIN")),
    db: Session = Depends(get_db),
):
    """List all users (admin only)."""
    users = UserRepository.get_all(db, skip=skip, limit=limit)
    result = []
    for user in users:
        roles = UserRepository.get_user_roles(db, user.id)
        result.append(
            UserResponse(
                id=user.id,
                email=user.email,
                emp_id=user.emp_id,
                full_name=user.full_name,
                is_active=user.is_active,
                created_at=user.created_at,
                roles=roles,
            )
        )
    return result


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: str,
    current_user: User = Depends(require_role("SUPER_ADMIN", "ORG_ADMIN")),
    db: Session = Depends(get_db),
):
    """Get a specific user by ID (admin only)."""
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    roles = UserRepository.get_user_roles(db, user.id)
    return UserResponse(
        id=user.id, email=user.email, emp_id=user.emp_id,
        full_name=user.full_name, is_active=user.is_active,
        created_at=user.created_at, roles=roles,
    )


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: str,
    data: UserUpdate,
    current_user: User = Depends(require_role("SUPER_ADMIN")),
    db: Session = Depends(get_db),
):
    """Update a user's profile or deactivate them (super admin only)."""
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    updated = UserRepository.update(db, user, **data.model_dump(exclude_unset=True))
    roles = UserRepository.get_user_roles(db, updated.id)
    return UserResponse(
        id=updated.id, email=updated.email, emp_id=updated.emp_id,
        full_name=updated.full_name, is_active=updated.is_active,
        created_at=updated.created_at, roles=roles,
    )


@router.put("/{user_id}/roles")
def assign_role(
    user_id: str,
    data: AssignRoleRequest,
    current_user: User = Depends(require_role("SUPER_ADMIN")),
    db: Session = Depends(get_db),
):
    """Assign a role to a user (super admin only)."""
    user = UserRepository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    success = UserRepository.assign_role(db, user_id, data.role_name)
    if not success:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Role not found")

    roles = UserRepository.get_user_roles(db, user_id)
    return {"message": f"Role {data.role_name} assigned", "roles": roles}


@router.get("/emp/{emp_id}", response_model=UserResponse)
def get_user_by_emp(emp_id: str,
                    current_user: User = Depends(require_role("SUPER_ADMIN", "ORG_ADMIN")),
                    db: Session = Depends(get_db)):
    """Lookup a user by employee ID (admins only)."""
    user = UserRepository.get_by_emp_id(db, emp_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    roles = UserRepository.get_user_roles(db, user.id)
    return UserResponse(
        id=user.id, email=user.email, emp_id=user.emp_id,
        full_name=user.full_name, is_active=user.is_active,
        created_at=user.created_at, roles=roles,
    )


@router.delete("/{user_id}/roles/{role_name}")
def remove_role(
    user_id: str,
    role_name: str,
    current_user: User = Depends(require_role("SUPER_ADMIN")),
    db: Session = Depends(get_db),
):
    """Remove a role from a user (super admin only)."""
    UserRepository.remove_role(db, user_id, role_name)
    roles = UserRepository.get_user_roles(db, user_id)
    return {"message": f"Role {role_name} removed", "roles": roles}


# --- Self-service endpoints (authenticated users manage their own account) ---

@router.post("/me/password")
def change_password(
    data: PasswordChange,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Change the current user's password."""
    if not verify_password(data.current_password, current_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect",
        )
    new_hash = hash_password(data.new_password)
    UserRepository.update(db, current_user, password_hash=new_hash)
    return {"message": "Password changed successfully"}


@router.put("/me/profile", response_model=UserResponse)
def update_my_profile(
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update the current user's own profile (name only, not is_active)."""
    update_data = {}
    if data.full_name is not None:
        update_data["full_name"] = data.full_name
    # Users cannot deactivate themselves
    updated = UserRepository.update(db, current_user, **update_data)
    roles = UserRepository.get_user_roles(db, updated.id)
    return UserResponse(
        id=updated.id, email=updated.email, emp_id=updated.emp_id,
        full_name=updated.full_name, is_active=updated.is_active,
        created_at=updated.created_at, roles=roles,
    )
