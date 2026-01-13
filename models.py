from sqlalchemy import Column, Integer, String,Float,ForeignKey,TIMESTAMP
from sqlalchemy.orm import relationship
from db import Base
from sqlalchemy.sql import func

class Users(Base):
    __tablename__="users"
    
    id = Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    email=Column(String(150),unique=True,nullable=False)
    password=Column(String(200),nullable=False)
    created_at=Column(TIMESTAMP,server_default=func.now())

class Artist(Base):
    __tablename__="artists"

    id=Column(Integer , primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    country=Column(String(100))

    albums = relationship("Album", back_populates="artist")


class Album(Base):
    __tablename__ = "albums"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    release_year = Column(Integer)

    artist_id = Column(Integer, ForeignKey("artists.id"), nullable=False)

    artist = relationship("Artist", back_populates="albums")

