import pandas as pd
from datetime import datetime
from models import Appointment, User, Specialty
from sqlalchemy.orm import Session

def export_appointments_to_excel(db: Session):
    # Obtener todas las reservas con información relacionada
    appointments = db.query(
        Appointment.id,
        Appointment.fecha_reserva,
        Appointment.hora_reserva,
        Appointment.asistio,
        Appointment.estado,
        User.nombre.label('usuario_nombre'),
        User.apellido.label('usuario_apellido'),
        User.cedula.label('usuario_cedula'),
        Specialty.nombre.label('especialidad_nombre')
    ).join(User).join(Specialty).all()
    
    # Convertir a lista de diccionarios
    data = []
    for appointment in appointments:
        data.append({
            'ID': appointment.id,
            'Fecha': appointment.fecha_reserva,
            'Hora': appointment.hora_reserva,
            'Paciente': f"{appointment.usuario_nombre} {appointment.usuario_apellido}",
            'Cédula': appointment.usuario_cedula,
            'Especialidad': appointment.especialidad_nombre,
            'Asistió': 'Sí' if appointment.asistio else 'No',
            'Estado': appointment.estado
        })
    
    # Crear DataFrame
    df = pd.DataFrame(data)
    
    # Generar nombre de archivo
    filename = f"reporte_sanaUC_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    
    # Exportar a Excel
    df.to_excel(filename, index=False, sheet_name='Reservas')
    
    return filename

def export_users_to_excel(db: Session):
    """Exportar usuarios a Excel"""
    users = db.query(User).all()
    
    data = []
    for user in users:
        data.append({
            'ID': user.id,
            'Nombre': user.nombre,
            'Apellido': user.apellido,
            'Cédula': user.cedula,
            'Teléfono': user.telefono,
            'Correo': user.correo,
            'Tipo Usuario': user.tipo_usuario,
            'Dependencia': user.dependencia or 'N/A',
            'Rol': user.rol,
            'Activo': 'Sí' if user.activo else 'No',
            'Fecha Registro': user.created_at.strftime('%Y-%m-%d %H:%M:%S') if user.created_at else 'N/A'
        })
    
    df = pd.DataFrame(data)
    filename = f"usuarios_sanaUC_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False, sheet_name='Usuarios')
    
    return filename

def export_specialties_to_excel(db: Session):
    """Exportar especialidades a Excel"""
    specialties = db.query(Specialty).all()
    
    data = []
    for specialty in specialties:
        # Contar reservas por especialidad
        appointment_count = db.query(Appointment).filter(
            Appointment.especialidad_id == specialty.id
        ).count()
        
        data.append({
            'ID': specialty.id,
            'Nombre': specialty.nombre,
            'Cupo Diario': specialty.cupo_diario,
            'Total Reservas': appointment_count,
            'Fecha Creación': specialty.created_at.strftime('%Y-%m-%d %H:%M:%S') if specialty.created_at else 'N/A'
        })
    
    df = pd.DataFrame(data)
    filename = f"especialidades_sanaUC_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False, sheet_name='Especialidades')
    
    return filename
