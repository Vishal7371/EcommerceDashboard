from sqlalchemy import Column, Integer, String, Float, Date
from .database import Base

class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String)
    category = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
    sale_date = Column(Date)
