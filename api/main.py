from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from sqlalchemy import text

app = FastAPI(title="API Ventas")

@app.get("/ventas/categoria")
def ventas_por_categoria(db: Session = Depends(get_db)):
    query = text("""
        SELECT p.categoria, SUM(v.cantidad * p.precio) AS total
        FROM ventas v
        JOIN productos p ON v.id_producto = p.id_producto
        GROUP BY p.categoria
    """)

    result = db.execute(query).mappings().all()
    return result
