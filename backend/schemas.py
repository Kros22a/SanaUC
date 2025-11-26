from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

# User Schemas
class UserBase(BaseModel):
    nombre: str
    apellido: str
    cedula: str
    telefono: str
    correo: str
    tipo_usuario: str
    dependencia: Optional[str] = None
    rol: Optional[str] = "usuario"

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    telefono: Optional[str] = None
    tipo_usuario: Optional[str] = None
    dependencia: Optional[str] = None

class UserOut(UserBase):
    id: int
    activo: bool
    created_at: datetime

    class Config:
        orm_mode = True

# Specialty Schemas
class SpecialtyBase(BaseModel):
    nombre: str
    cupo_diario: int

class SpecialtyCreate(SpecialtyBase):
    pass

class SpecialtyUpdate(BaseModel):
    nombre: Optional[str] = None
    cupo_diario: Optional[int] = None

class SpecialtyOut(SpecialtyBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

# Appointment Schemas
class AppointmentBase(BaseModel):
    usuario_id: int
    especialidad_id: int
    fecha_reserva: date
    hora_reserva: str

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(BaseModel):
    estado: Optional[str] = None
    asistio: Optional[bool] = None

class AppointmentOut(AppointmentBase):
    id: int
    asistio: bool
    estado: str
    created_at: datetime

    class Config:
        orm_mode = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None
    role: Optional[str] = None

class LoginRequest(BaseModel):
    email: str
    password: str
