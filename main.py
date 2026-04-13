from fastapi import FastAPI
from database import engine, Base
from routes.client_routes import router as client_router

# Création des tables dans la base de données
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Hotel et Restaurant",
    description="Web service basé sur le processus BPMN Hotel & Restaurant",
    version="1.0"
)


# Route principale
@app.get("/")
def read_root():
    return {"message": "Bienvenue dans l'API Hotel et Restaurant"}


# Inclusion des routes
app.include_router(client_router)
