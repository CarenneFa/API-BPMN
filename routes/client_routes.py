from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.client import Client
from database import get_db

router = APIRouter()


# Créer un client
@router.post("/clients")
def create_client(nom: str, prenom: str, piece_identite: str, db: Session = Depends(get_db)):
    nouveau_client = Client(
        nom=nom,
        prenom=prenom,
        piece_identite=piece_identite
    )

    db.add(nouveau_client)
    db.commit()
    db.refresh(nouveau_client)

    return nouveau_client


# Lister les clients
@router.get("/clients")
def get_clients(db: Session = Depends(get_db)):
    clients = db.query(Client).all()
    return clients


# Obtenir un client par ID
@router.get("/clients/{client_id}")
def get_client(client_id: int, db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.id == client_id).first()

    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")

    return client


# Supprimer un client
@router.delete("/clients/{client_id}")
def delete_client(client_id: int, db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.id == client_id).first()

    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")

    db.delete(client)
    db.commit()

    return {"message": "Client supprimé"}
