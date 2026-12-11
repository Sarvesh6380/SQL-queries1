from sqlalchemy.orm import Session
import models
import schemas


# ================= MEMBERS =================
def create_member(db: Session, member: schemas.MemberCreate):
    db_member = models.Member(**member.model_dump())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member


def get_members(db: Session):
    return db.query(models.Member).all()


def get_member_by_id(db: Session, member_id: int):
    return db.query(models.Member).filter(models.Member.member_id == member_id).first()


def update_member(db: Session, member_id: int, member_data: schemas.MemberUpdate):
    db_member = get_member_by_id(db, member_id)
    if not db_member:
        return None
    for key, value in member_data.model_dump(exclude_unset=True).items():
        setattr(db_member, key, value)
    db.commit()
    db.refresh(db_member)
    return db_member


def delete_member(db: Session, member_id: int):
    db_member = get_member_by_id(db, member_id)
    if not db_member:
        return None
    db.delete(db_member)
    db.commit()
    return db_member


# ================= BOOKS =================
def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def get_books(db: Session):
    return db.query(models.Book).all()


def get_book_by_id(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.book_id == book_id).first()


def update_book(db: Session, book_id: int, book_data: schemas.BookUpdate):
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return None
    for key, value in book_data.model_dump(exclude_unset=True).items():
        setattr(db_book, key, value)
    db.commit()
    db.refresh(db_book)
    return db_book


def delete_book(db: Session, book_id: int):
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return None
    db.delete(db_book)
    db.commit()
    return db_book