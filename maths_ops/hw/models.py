from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Member(Base):
    __tablename__ = "members"

    member_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    membership_type = Column(String(30), nullable=False, default="Standard")

    books = relationship("Book", back_populates="borrower")


class Book(Base):
    __tablename__ = "books"

    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    author = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    is_available = Column(Integer, nullable=False, default=1)
    borrower_id = Column(Integer, ForeignKey("members.member_id"), nullable=True)

    borrower = relationship("Member", back_populates="books")