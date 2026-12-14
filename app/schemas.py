"""Request and response models."""

from pydantic import BaseModel, EmailStr, Field


# ---------- Users ----------
class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    age: int | None = Field(default=None, ge=0, le=120)


class UserUpdate(BaseModel):
    # Every field is optional, so a client can change just one of them.
    name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None
    age: int | None = Field(default=None, ge=0, le=120)


class UserOut(BaseModel):
    id: str
    name: str
    email: EmailStr
    age: int | None = None


# ---------- Posts ----------
class PostCreate(BaseModel):
    title: str
    content: str
    images: str | None = None  # URL of the uploaded image, if any


class PostUpdate(BaseModel):
    # The image is not editable here; it is only set through the upload.
    title: str | None = None
    content: str | None = None


class PostResponse(BaseModel):
    id: str
    title: str
    content: str
    images: str | None = None
