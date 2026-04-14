from fastapi import APIRouter, Depends

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
def get_current_user(name: str):
    return f"Hello, {name}"

