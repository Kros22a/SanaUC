from sqlalchemy.orm import Session
from models import Appointment, User, Specialty
from datetime import datetime, timedelta

class ReportService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_appointment_statistics(self):
        total = self.db.query(Appointment).count()
        attended = self.db.query(Appointment).filter(Appointment.asistio == True).count()
        pending = self.db.query(Appointment).filter(Appointment.estado == "pendiente").count()
        
        return {
            "total_appointments": total,
            "attended": attended,
            "pending": pending,
            "absences": total - attended
        }
    
    def get_user_statistics(self):
        total_users = self.db.query(User).count()
        active_users = self.db.query(User).filter(User.activo == True).count()
        
        # Usuarios por rol
        admin_count = self.db.query(User).filter(User.rol == "admin").count()
        operador_count = self.db.query(User).filter(User.rol == "operador").count()
        usuario_count = self.db.query(User).filter(User.rol == "usuario").count()
        
        return {
            "total_users": total_users,
            "active_users": active_users,
            "admins": admin_count,
            "operadores": operador_count,
            "usuarios": usuario_count
        }
    
    def get_specialty_statistics(self):
        specialties = self.db.query(Specialty).all()
        stats = []
        
        for specialty in specialties:
            appointment_count = self.db.query(Appointment).filter(
                Appointment.especialidad_id == specialty.id
            ).count()
            
            stats.append({
                "specialty": specialty.nombre,
                "count": appointment_count
            })
        
        return stats
    
    def get_monthly_statistics(self, months: int = 6):
        """Obtener estadísticas de los últimos N meses"""
        stats = []
        today = datetime.now()
        
        for i in range(months):
            month_start = today.replace(day=1) - timedelta(days=30 * i)
            month_end = (month_start.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)
            
            count = self.db.query(Appointment).filter(
                Appointment.created_at >= month_start,
                Appointment.created_at <= month_end
            ).count()
            
            stats.append({
                "month": month_start.strftime("%B %Y"),
                "count": count
            })
        
        return stats
