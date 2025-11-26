from sqlalchemy.orm import Session
from crud import (
    get_appointments, get_appointment, create_appointment, 
    update_appointment, delete_appointment, get_appointments_by_user,
    get_appointments_by_date
)
from schemas import AppointmentCreate, AppointmentUpdate
from datetime import date

class AppointmentService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_appointments(self, skip: int = 0, limit: int = 100):
        return get_appointments(self.db, skip=skip, limit=limit)
    
    def get_appointment_by_id(self, appointment_id: int):
        return get_appointment(self.db, appointment_id=appointment_id)
    
    def create_appointment_service(self, appointment_data: AppointmentCreate):
        return create_appointment(self.db, appointment=appointment_data)
    
    def update_appointment_service(self, appointment_id: int, appointment_data: AppointmentUpdate):
        return update_appointment(self.db, appointment_id=appointment_id, appointment_data=appointment_data)
    
    def delete_appointment_service(self, appointment_id: int):
        return delete_appointment(self.db, appointment_id=appointment_id)
    
    def get_user_appointments(self, user_id: int):
        return get_appointments_by_user(self.db, user_id=user_id)
    
    def get_appointments_by_date_service(self, fecha: date):
        return get_appointments_by_date(self.db, fecha=fecha)
    
    def get_pending_appointments(self):
        from models import Appointment
        return self.db.query(Appointment).filter(Appointment.estado == "pendiente").all()
    
    def get_completed_appointments(self):
        from models import Appointment
        return self.db.query(Appointment).filter(Appointment.estado == "confirmada").all()
