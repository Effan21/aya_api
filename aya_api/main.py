
from aya_api.database.base import Base
from fastapi import FastAPI
from aya_api.database.session import engine
from aya_api.auth import router as auth_router

app = FastAPI(title="AYA-API")

# Inclure les routes d'authentification
app.include_router(auth_router)

# Initialiser la base de données au démarrage
@app.on_event("startup")
def on_startup():
    init_db()

def init_db():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message": "AYA API - Authentication Service"}
