from pydantic import BaseModel, ConfigDict


# --- Members ---
class MemberCreate(BaseModel):
    full_name: str
    email: str
    membership_type: str = "Standard"


class MemberUpdate(BaseModel):
    full_name: str | None = None
    email: str | None = None
    membership_type: str | None = None


class MemberResponse(MemberCreate):
    member_id: int
    model_config = ConfigDict(from_attributes=True)


# --- Books ---
class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    is_available: int = 1
    borrower_id: int | None = None


class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    price: float | None = None
    is_available: int | None = None
    borrower_id: int | None = None


class BookResponse(BookCreate):
    book_id: int
    model_config = ConfigDict(from_attributes=True)