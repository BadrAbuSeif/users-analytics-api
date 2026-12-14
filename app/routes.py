"""User endpoints."""

from fastapi import APIRouter, HTTPException, Query, status

from app import crud, schemas

router = APIRouter(prefix="/users", tags=["users"])

EMAIL_TAKEN = HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
NOT_FOUND = HTTPException(status.HTTP_404_NOT_FOUND, "User not found")


@router.post("/", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate):
    try:
        return crud.create_user(user)
    except crud.EmailTakenError:
        raise EMAIL_TAKEN


@router.get("/", response_model=list[schemas.UserOut])
def list_users(skip: int = Query(0, ge=0), limit: int = Query(20, ge=1, le=100)):
    return crud.get_users(skip, limit)


@router.get("/{user_id}", response_model=schemas.UserOut)
def read_user(user_id: str):
    user = crud.get_user(user_id)
    if user is None:
        raise NOT_FOUND
    return user


@router.put("/{user_id}", response_model=schemas.UserOut)
def update_user(user_id: str, user: schemas.UserUpdate):
    try:
        updated = crud.update_user(user_id, user)
    except crud.EmailTakenError:
        raise EMAIL_TAKEN
    if updated is None:
        raise NOT_FOUND
    return updated


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: str):
    if not crud.delete_user(user_id):
        raise NOT_FOUND
