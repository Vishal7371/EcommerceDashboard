from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import SessionLocal, engine
from backend import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-Commerce Sales API")


# -------- DATABASE DEPENDENCY --------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------- ROOT --------
@app.get("/")
def root():
    return {"message": "E-Commerce Sales API running"}


# -------- CREATE SALE --------
@app.post("/sales/", response_model=schemas.SaleResponse)
def add_sale(
    sale: schemas.SaleCreate,
    db: Session = Depends(get_db)
):
    return crud.create_sale(db, sale)


# -------- READ SALES --------
@app.get("/sales/")
def read_sales(db: Session = Depends(get_db)):
    return crud.get_sales(db)


# -------- UPDATE SALE --------
@app.put("/sales/{sale_id}", response_model=schemas.SaleResponse)
def update_sale(
    sale_id: int,
    sale: schemas.SaleCreate,
    db: Session = Depends(get_db)
):
    updated = crud.update_sale(db, sale_id, sale)
    if not updated:
        raise HTTPException(status_code=404, detail="Sale not found")
    return updated


# -------- DELETE SALE --------
@app.delete("/sales/{sale_id}")
def delete_sale(
    sale_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_sale(db, sale_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Sale not found")
    return {"message": "Sale deleted successfully"}
