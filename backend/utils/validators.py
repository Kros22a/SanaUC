import re
from typing import Optional

def validate_email(email: str) -> bool:
    """Validar formato de correo electrónico"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_cedula(cedula: str) -> bool:
    """Validar formato de cédula venezolana"""
    # Formato: V-12345678 o E-12345678
    pattern = r'^[VE]-\d{5,9}$'
    return re.match(pattern, cedula.upper()) is not None

def validate_phone(phone: str) -> bool:
    """Validar formato de teléfono venezolano"""
    # Formato: +58 412 1234567 o 0412 1234567
    patterns = [
        r'^\+58\s?\d{3}\s?\d{7}$',
        r'^0\d{3}\s?\d{7}$',
        r'^\d{11}$'
    ]
    return any(re.match(pattern, phone) for pattern in patterns)

def validate_password(password: str) -> tuple[bool, str]:
    """Validar fortaleza de contraseña"""
    if len(password) < 8:
        return False, "La contraseña debe tener al menos 8 caracteres"
    
    if not re.search(r'[A-Z]', password):
        return False, "La contraseña debe contener al menos una mayúscula"
    
    if not re.search(r'[a-z]', password):
        return False, "La contraseña debe contener al menos una minúscula"
    
    if not re.search(r'\d', password):
        return False, "La contraseña debe contener al menos un número"
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "La contraseña debe contener al menos un carácter especial"
    
    return True, "Contraseña válida"

def validate_time_format(time_str: str) -> bool:
    """Validar formato de hora HH:MM"""
    pattern = r'^([01]?[0-9]|2[0-3]):[0-5][0-9]$'
    return re.match(pattern, time_str) is not None

def validate_date_format(date_str: str) -> bool:
    """Validar formato de fecha YYYY-MM-DD"""
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    if not re.match(pattern, date_str):
        return False
    
    try:
        from datetime import datetime
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def sanitize_input(text: str) -> str:
    """Sanitizar entrada de texto"""
    if not text:
        return ""
    
    # Eliminar caracteres peligrosos
    sanitized = re.sub(r'[<>"\']', '', text)
    # Eliminar espacios extra
    sanitized = ' '.join(sanitized.split())
    
    return sanitized.strip()

def validate_specialty_name(name: str) -> bool:
    """Validar nombre de especialidad"""
    if not name or len(name.strip()) < 3:
        return False
    
    # Solo letras, espacios y algunos caracteres especiales
    pattern = r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\-\.]+$'
    return re.match(pattern, name.strip()) is not None

def validate_user_type(user_type: str) -> bool:
    """Validar tipo de usuario"""
    valid_types = ['personal_uc', 'familiar_sismeu', 'estudiante', 'externo']
    return user_type.lower() in valid_types

def validate_role(role: str) -> bool:
    """Validar rol de usuario"""
    valid_roles = ['usuario', 'operador', 'admin']
    return role.lower() in valid_roles
