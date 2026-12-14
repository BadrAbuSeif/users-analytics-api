"""Post endpoints, including image upload."""

from fastapi import APIRouter, File, Form, HTTPException, Query, UploadFile, status

from app import crud_posts, schemas, storage

router = APIRouter(prefix="/posts", tags=["posts"])

NOT_FOUND = HTTPException(status.HTTP_404_NOT_FOUND, "Post not found")


@router.post("/", response_model=schemas.PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(
    title: str = Form(...),
    content: str = Form(...),
    image: UploadFile | None = File(None),
):
    # This is multipart form data (not JSON) because it can carry a file.
    image_url = storage.save_image(image) if image else None
    post = schemas.PostCreate(title=title, content=content, images=image_url)
    return crud_posts.create_post(post)


@router.get("/", response_model=list[schemas.PostResponse])
def list_posts(skip: int = Query(0, ge=0), limit: int = Query(20, ge=1, le=100)):
    return crud_posts.get_posts(skip, limit)


@router.get("/{post_id}", response_model=schemas.PostResponse)
def read_post(post_id: str):
    post = crud_posts.get_post(post_id)
    if post is None:
        raise NOT_FOUND
    return post


@router.put("/{post_id}", response_model=schemas.PostResponse)
def update_post(post_id: str, data: schemas.PostUpdate):
    post = crud_posts.update_post(post_id, data)
    if post is None:
        raise NOT_FOUND
    return post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: str):
    post = crud_posts.delete_post(post_id)
    if post is None:
        raise NOT_FOUND
    storage.delete_image(post.get("images"))
