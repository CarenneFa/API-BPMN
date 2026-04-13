from fastapi import APIRouter
from models.reservation import Reservation

router = APIRouter()

reservations = []

@router.get("/reservations")
def get_reservations():
    return reservations

@router.post("/reservations")
def create_reservation(reservation: Reservation):
    reservations.append(reservation)
    return reservation