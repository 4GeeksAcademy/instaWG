from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

db = SQLAlchemy()

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key = True)
    email: Mapped[str] = mapped_column(String(120), unique = True, nullable = False)
    username: Mapped[str] = mapped_column(String(120), unique = True, nullable = False)
    firstname: Mapped[str] = mapped_column(String(120), nullable= False)
    lastname: Mapped[str] = mapped_column(String(120),  nullable= False)

    posts: Mapped[List["Post"]] = relationship()
    comment: Mapped[List["Comment"]] = relationship()



    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }
    
class Post(db.Model):
    id: Mapped[int] = mapped_column(primary_key = True)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))

    media: Mapped[List["Media"]] = relationship()

    def serialize(self):
        return {
            "id": self.id,
            
        }

class Comment(db.Model):
    id: Mapped[int] = mapped_column(primary_key = True)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))

    def serialize(self):
        return {
            "id": self.id,
            
        }
    
class Media(db.Model):
    id: Mapped[int] = mapped_column(primary_key = True)
    type: Mapped[str] = mapped_column(Enum("image", "video", "audio", name="media_type"))
    url: Mapped[str] = mapped_column(String, nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"), nullable=False)


    post: Mapped[int] = mapped_column(ForeignKey("post.id"))


    
    def serialize(self):
        return {
            "id": self.id,
            'type': self.type,
            'url': self.url,
            
        }
