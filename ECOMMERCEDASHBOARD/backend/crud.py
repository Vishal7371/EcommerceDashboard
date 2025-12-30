from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import Sale


# ✅ CREATE
def create_sale(db: Session, sale):
    db_sale = Sale(**sale.dict())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale


# ✅ READ
def get_sales(db: Session):
    return db.query(Sale).all()


# ✅ UPDATE
def update_sale(db: Session, sale_id: int, sale_data):
    sale = db.query(Sale).filter(Sale.id == sale_id).first()
    if not sale:
        return None
    for key, value in sale_data.dict().items():
        setattr(sale, key, value)
    db.commit()
    db.refresh(sale)
    return sale


# ✅ DELETE
def delete_sale(db: Session, sale_id: int):
    sale = db.query(Sale).filter(Sale.id == sale_id).first()
    if not sale:
        return None
    db.delete(sale)
    db.commit()
    return sale


# ✅ ANALYTICS (ADVANCED)
def sales_summary(db: Session):
    return db.query(
        Sale.category,
        func.sum(Sale.quantity).label("total_quantity"),
        func.sum(Sale.price * Sale.quantity).label("revenue")
    ).group_by(Sale.category).all()
