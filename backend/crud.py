from sqlalchemy.orm import Session
from models import User, Specialty, Appointment
from schemas import UserCreate, SpecialtyCreate, AppointmentCreate
from utils.auth import get_password_hash
from datetime import date

# User CRUD
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, correo: str):
    return db.query(User).filter(User.correo == correo).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()

def create_user(db: Session, user: UserCreate):
    db_user = User(
        nombre=user.nombre,
        apellido=user.apellido,
        cedula=user.cedula,
        telefono=user.telefono,
        correo=user.correo,
        password=get_password_hash(user.password),
        tipo_usuario=user.tipo_usuario,
        dependencia=user.dependencia,
        rol=user.rol
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_data):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        for key, value in user_data.dict(exclude_unset=True).items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user

# Specialty CRUD
def get_specialty(db: Session, specialty_id: int):
    return db.query(Specialty).filter(Specialty.id == specialty_id).first()

def get_specialties(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Specialty).offset(skip).limit(limit).all()

def create_specialty(db: Session, specialty: SpecialtyCreate):
    db_specialty = Specialty(**specialty.dict())
    db.add(db_specialty)
    db.commit()
    db.refresh(db_specialty)
    return db_specialty

def update_specialty(db: Session, specialty_id: int, specialty_data):
    db_specialty = db.query(Specialty).filter(Specialty.id == specialty_id).first()
    if db_specialty:
        for key, value in specialty_data.dict(exclude_unset=True).items():
            setattr(db_specialty, key, value)
        db.commit()
        db.refresh(db_specialty)
    return db_specialty

# Appointment CRUD
def get_appointment(db: Session, appointment_id: int):
    return db.query(Appointment).filter(Appointment.id == appointment_id).first()

def get_appointments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Appointment).offset(skip).limit(limit).all()

def get_appointments_by_user(db: Session, user_id: int):
    return db.query(Appointment).filter(Appointment.usuario_id == user_id).all()

def get_appointments_by_date(db: Session, fecha: date):
    return db.query(Appointment).filter(Appointment.fecha_reserva == fecha).all()

def create_appointment(db: Session, appointment: AppointmentCreate):
    db_appointment = Appointment(**appointment.dict())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

def update_appointment(db: Session, appointment_id: int, appointment_data):
    db_appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if db_appointment:
        for key, value in appointment_data.dict(exclude_unset=True).items():
            setattr(db_appointment, key, value)
        db.commit()
        db.refresh(db_appointment)
    return db_appointment

def delete_appointment(db: Session, appointment_id: int):
    db_appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if db_appointment:
        db.delete(db_appointment)
        db.commit()
    return db_appointment

# Stats
def get_appointment_stats(db: Session):
    total = db.query(Appointment).count()
    asistieron = db.query(Appointment).filter(Appointment.asistio == True).count()
    pendientes = db.query(Appointment).filter(Appointment.estado == "pendiente").count()
    
    return {
        "total": total,
        "asistieron": asistieron,
        "pendientes": pendientes,
        "ausencias": total - asistieron
    }
