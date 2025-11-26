from fastapi import HTTPException, status

class SanaUCException(HTTPException):
    """Excepción base para SanaUC"""
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)

class UserNotFoundException(SanaUCException):
    """Usuario no encontrado"""
    def __init__(self, user_id: int = None):
        if user_id:
            detail = f"Usuario con ID {user_id} no encontrado"
        else:
            detail = "Usuario no encontrado"
        super().__init__(detail, status.HTTP_404_NOT_FOUND)

class SpecialtyNotFoundException(SanaUCException):
    """Especialidad no encontrada"""
    def __init__(self, specialty_id: int = None):
        if specialty_id:
            detail = f"Especialidad con ID {specialty_id} no encontrada"
        else:
            detail = "Especialidad no encontrada"
        super().__init__(detail, status.HTTP_404_NOT_FOUND)

class AppointmentNotFoundException(SanaUCException):
    """Reserva no encontrada"""
    def __init__(self, appointment_id: int = None):
        if appointment_id:
            detail = f"Reserva con ID {appointment_id} no encontrada"
        else:
            detail = "Reserva no encontrada"
        super().__init__(detail, status.HTTP_404_NOT_FOUND)

class UserAlreadyExistsException(SanaUCException):
    """Usuario ya existe"""
    def __init__(self, email: str):
        detail = f"Usuario con correo {email} ya registrado"
        super().__init__(detail, status.HTTP_409_CONFLICT)

class InvalidCredentialsException(SanaUCException):
    """Credenciales inválidas"""
    def __init__(self):
        detail = "Credenciales inválidas"
        super().__init__(detail, status.HTTP_401_UNAUTHORIZED)

class UnauthorizedException(SanaUCException):
    """No autorizado"""
    def __init__(self, detail: str = "No autorizado para realizar esta acción"):
        super().__init__(detail, status.HTTP_403_FORBIDDEN)

class ValidationErrorException(SanaUCException):
    """Error de validación"""
    def __init__(self, detail: str):
        super().__init__(detail, status.HTTP_422_UNPROCESSABLE_ENTITY)

class DatabaseException(SanaUCException):
    """Error de base de datos"""
    def __init__(self, detail: str = "Error en la base de datos"):
        super().__init__(detail, status.HTTP_500_INTERNAL_SERVER_ERROR)

class QuotaExceededException(SanaUCException):
    """Cuota excedida"""
    def __init__(self, specialty: str, date: str):
        detail = f"Cuota diaria excedida para {specialty} en la fecha {date}"
        super().__init__(detail, status.HTTP_400_BAD_REQUEST)

class InvalidDateException(SanaUCException):
    """Fecha inválida"""
    def __init__(self, date: str):
        detail = f"Fecha inválida: {date}"
        super().__init__(detail, status.HTTP_400_BAD_REQUEST)

class TimeSlotUnavailableException(SanaUCException):
    """Horario no disponible"""
    def __init__(self, time: str, date: str):
        detail = f"Horario {time} no disponible para la fecha {date}"
        super().__init__(detail, status.HTTP_400_BAD_REQUEST)

# Exception handlers
def user_not_found_handler(request, exc):
    return {"error": "Usuario no encontrado", "message": exc.detail}

def validation_error_handler(request, exc):
    return {"error": "Error de validación", "message": exc.detail}

def unauthorized_handler(request, exc):
    return {"error": "No autorizado", "message": exc.detail}
