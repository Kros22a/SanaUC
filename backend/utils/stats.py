from sqlalchemy.orm import Session
from models import Appointment, User, Specialty
from datetime import datetime, timedelta

def get_appointment_stats(db: Session):
    """Obtener estadísticas generales de reservas"""
    total = db.query(Appointment).count()
    attended = db.query(Appointment).filter(Appointment.asistio == True).count()
    pending = db.query(Appointment).filter(Appointment.estado == "pendiente").count()
    cancelled = db.query(Appointment).filter(Appointment.estado == "cancelada").count()
    
    return {
        "total_appointments": total,
        "attended": attended,
        "pending": pending,
        "cancelled": cancelled,
        "absences": total - attended if total > 0 else 0,
        "attendance_rate": (attended / total * 100) if total > 0 else 0
    }

def get_user_stats(db: Session):
    """Obtener estadísticas de usuarios"""
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.activo == True).count()
    
    # Usuarios por rol
    admins = db.query(User).filter(User.rol == "admin").count()
    operadores = db.query(User).filter(User.rol == "operador").count()
    usuarios = db.query(User).filter(User.rol == "usuario").count()
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "admins": admins,
        "operadores": operadores,
        "usuarios": usuarios
    }

def get_specialty_stats(db: Session):
    """Obtener estadísticas por especialidad"""
    specialties = db.query(Specialty).all()
    stats = []
    
    for specialty in specialties:
        appointment_count = db.query(Appointment).filter(
            Appointment.especialidad_id == specialty.id
        ).count()
        
        stats.append({
            "id": specialty.id,
            "name": specialty.nombre,
            "appointments": appointment_count,
            "daily_limit": specialty.cupo_diario
        })
    
    return stats

def get_monthly_stats(db: Session, months: int = 6):
    """Obtener estadísticas mensuales"""
    stats = []
    today = datetime.now()
    
    for i in range(months):
        # Calcular inicio y fin del mes
        if i == 0:
            month_start = today.replace(day=1)
            month_end = today
        else:
            month_start = (today.replace(day=1) - timedelta(days=i*30)).replace(day=1)
            next_month = (month_start + timedelta(days=32)).replace(day=1)
            month_end = next_month - timedelta(days=1)
        
        count = db.query(Appointment).filter(
            Appointment.created_at >= month_start,
            Appointment.created_at <= month_end
        ).count()
        
        stats.append({
            "month": month_start.strftime("%B %Y"),
            "year": month_start.year,
            "month_number": month_start.month,
            "count": count
        })
    
    return sorted(stats, key=lambda x: (x['year'], x['month_number']))

def get_daily_stats(db: Session, days: int = 30):
    """Obtener estadísticas diarias"""
    stats = []
    today = datetime.now()
    
    for i in range(days):
        target_date = (today - timedelta(days=i)).date()
        
        count = db.query(Appointment).filter(
            Appointment.fecha_reserva == target_date
        ).count()
        
        stats.append({
            "date": target_date.strftime("%Y-%m-%d"),
            "count": count
        })
    
    return sorted(stats, key=lambda x: x['date'])
