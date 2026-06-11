from fastapi import FastAPI
from database import engine
from models import Base
from routers.ofertas import router as ofertas_router

app = FastAPI()

app.include_router(
    ofertas_router,
    prefix="/ofertas",
    tags=["Ofertas"]
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def inicio():
    return {"mensaje": "Backend funcionando"}