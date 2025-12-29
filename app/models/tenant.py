from sqlalchemy import Column, Integer, String, Text, BigInt, Boolean, TIMESTAMP
from sqlalchemy.sql import func
from app.db.base_class import Base

class Tenant(Base):
    __tablename__ = "tenants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    api_key = Column(String(64), nullable=False, index=True)
    status = Column(String(50), default="active", index=True)
    business = Column(String(255), nullable=False)
    storage_quota = Column(BigInt, default=10737418240, nullable=False)
    storage_used = Column(BigInt, default=0, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())
    deleted_at = Column(TIMESTAMP(timezone=True))
