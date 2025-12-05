
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Float
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(64), unique=True, nullable=False)
    password_hash = Column(String(256), nullable=False)
    role = Column(String(20), default="pensioner")
    created_at = Column(DateTime, default=datetime.utcnow)

class Announcement(Base):
    __tablename__ = "announcements"
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    body = Column(Text, nullable=False)
    published_at = Column(DateTime, default=datetime.utcnow)
    is_published = Column(Boolean, default=True)

class FileAsset(Base):
    __tablename__ = "files"
    id = Column(Integer, primary_key=True)
    filename = Column(String(300), nullable=False)
    original_name = Column(String(300), nullable=False)
    size_bytes = Column(Integer)
    category = Column(String(50))
    uploaded_by = Column(Integer, ForeignKey("users.id"))
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    uploader = relationship("User")

class Pensioner(Base):
    __tablename__ = "pensioners"
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    emp_no = Column(String(100), unique=True)
    status = Column(String(30), default="Active")
    contact = Column(String(200))
    updated_at = Column(DateTime, default=datetime.utcnow)

class Disbursement(Base):
    __tablename__ = "disbursements"
    id = Column(Integer, primary_key=True)
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    amount = Column(Float, nullable=False)
    source_file = Column(String(300))
    uploaded_at = Column(DateTime, default=datetime.utcnow)
