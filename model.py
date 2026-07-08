from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

class DiscountModel(Base):
    __tablename__ = "discounts"
    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(50), nullable=False)
    percent = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True)