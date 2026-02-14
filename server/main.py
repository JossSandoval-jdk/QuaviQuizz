from fastapi import FastAPI
from server.configs.database import Base, engine
from server.routers.usuario_router import router as usuario_router

app = FastAPI()

# Crear tablas en la BD
Base.metadata.create_all(bind=engine)

app.include_router(usuario_router)

@app.get("/")
def home():
    return {"mensaje": "API funcionando"}
