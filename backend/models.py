from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Date, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    apellido = Column(String)
    cedula = Column(String, unique=True, index=True)
    telefono = Column(String)
    correo = Column(String, unique=True, index=True)
    password = Column(String)
    tipo_usuario = Column(String)
    dependencia = Column(String, nullable=True)
    rol = Column(String, default="usuario")
    activo = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Specialty(Base):
    __tablename__ = "specialties"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    cupo_diario = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

class Appointment(Base):
    __tablename__ = "appointments"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("users.id"))
    especialidad_id = Column(Integer, ForeignKey("specialties.id"))
    fecha_reserva = Column(Date)
    hora_reserva = Column(String)  # Formato HH:MM
    asistio = Column(Boolean, default=False)
    estado = Column(String, default="pendiente")  # pendiente, confirmada, cancelada
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User")
    specialty = relationship("Specialty")
