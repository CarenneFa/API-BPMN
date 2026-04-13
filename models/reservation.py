from pydantic import BaseModel

class Reservation(BaseModel):
    id: int
    client_id: int
    chambre_id: int
    date: str