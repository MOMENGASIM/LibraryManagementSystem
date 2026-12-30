from sqlalchemy import String, Integer, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column , relationship

from app.database import Base
from datetime import datetime , timezone



class Book(Base):
    __tablename__ = "books"

    id:Mapped[int] = mapped_column(Integer, primary_key= True )
    title: Mapped[str] = mapped_column(String(200), nullable= False)
    author:Mapped[str] = mapped_column (String(150), nullable= False)
    isbn : Mapped[str] = mapped_column (String(13), unique= True , nullable= False)
    is_available : Mapped[bool] = mapped_column(Boolean, default= True , nullable= False )
    loans: Mapped[list["Loan"]] = relationship(back_populates="book")


class Member (Base):
    __tablename__ = "members"

    id : Mapped[int] = mapped_column(Integer, primary_key= True )
    name : Mapped[str] = mapped_column(String(200), nullable= False)
    email : Mapped[str] = mapped_column(String(255) ,unique= True  ,nullable= False )
    is_active : Mapped[bool] = mapped_column(Boolean, default= True , nullable= False )
    loans: Mapped[list["Loan"]] = relationship(back_populates= "member")


class Loan(Base):
    __tablename__ = "loans"

    id : Mapped[int] = mapped_column(Integer, primary_key= True)
    member_id : Mapped[int] = mapped_column( ForeignKey("members.id"),nullable= False)
    book_id : Mapped[int] = mapped_column(ForeignKey("books.id"), nullable= False)
    borrow_date: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)
    return_date: Mapped[datetime | None] = mapped_column( DateTime(timezone=True), nullable=True)
    member: Mapped["Member"] = relationship(back_populates= "loans")
    book: Mapped["Book"] = relationship(back_populates="loans")
