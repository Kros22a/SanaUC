from datetime import datetime, timedelta, date
from typing import List, Dict, Any
import random
import string

def generate_random_password(length: int = 12) -> str:
    """Generar contraseña aleatoria"""
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(characters) for _ in range(length))

def format_datetime(dt: datetime) -> str:
    """Formatear fecha y hora"""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def format_date(d: date) -> str:
    """Formatear fecha"""
    return d.strftime("%Y-%m-%d")

def calculate_age(birth_date: date) -> int:
    """Calcular edad a partir de fecha de nacimiento"""
    today = date.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

def get_date_range(start_date: date, end_date: date) -> List[date]:
    """Obtener rango de fechas entre dos fechas"""
    dates = []
    current_date = start_date
    while current_date <= end_date:
        dates.append(current_date)
        current_date += timedelta(days=1)
    return dates

def get_week_dates(target_date: date) -> Dict[str, date]:
    """Obtener fechas de la semana para una fecha dada"""
    # Encontrar el lunes de la semana
    monday = target_date - timedelta(days=target_date.weekday())
    
    week_dates = {}
    days = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
    
    for i, day_name in enumerate(days):
        week_dates[day_name] = monday + timedelta(days=i)
    
    return week_dates

def is_weekend(target_date: date) -> bool:
    """Verificar si una fecha es fin de semana"""
    return target_date.weekday() >= 5  # 5 = sábado, 6 = domingo

def get_next_working_day(start_date: date) -> date:
    """Obtener el próximo día hábil"""
    next_day = start_date + timedelta(days=1)
    while is_weekend(next_day):
        next_day += timedelta(days=1)
    return next_day

def format_currency(amount: float) -> str:
    """Formatear monto como moneda"""
    return f"Bs. {amount:,.2f}"

def calculate_percentage(part: int, total: int) -> float:
    """Calcular porcentaje"""
    return (part / total * 100) if total > 0 else 0

def paginate_list(items: List[Any], page: int, page_size: int) -> Dict[str, Any]:
    """Paginar una lista"""
    total_items = len(items)
    total_pages = (total_items + page_size - 1) // page_size
    
    start_index = (page - 1) * page_size
    end_index = start_index + page_size
    
    paginated_items = items[start_index:end_index]
    
    return {
        "items": paginated_items,
        "total_items": total_items,
        "current_page": page,
        "total_pages": total_pages,
        "page_size": page_size
    }

def sort_dict_by_value(dictionary: Dict[str, Any], reverse: bool = True) -> Dict[str, Any]:
    """Ordenar diccionario por valor"""
    return dict(sorted(dictionary.items(), key=lambda x: x[1], reverse=reverse))

def get_month_name(month_number: int) -> str:
    """Obtener nombre del mes por número"""
    months = [
        "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
        "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
    ]
    return months[month_number - 1] if 1 <= month_number <= 12 else "Mes inválido"

def is_valid_time_slot(time_str: str, start_time: str = "08:00", end_time: str = "18:00") -> bool:
    """Verificar si un horario está dentro del rango válido"""
    try:
        from datetime import datetime
        time_obj = datetime.strptime(time_str, "%H:%M").time()
        start_obj = datetime.strptime(start_time, "%H:%M").time()
        end_obj = datetime.strptime(end_time, "%H:%M").time()
        
        return start_obj <= time_obj <= end_obj
    except ValueError:
        return False
