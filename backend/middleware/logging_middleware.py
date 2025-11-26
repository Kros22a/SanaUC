import time
import logging
from fastapi import Request, Response
from fastapi.logger import logger

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def logging_middleware(request: Request, call_next):
    """Middleware para logging de todas las solicitudes"""
    
    # Registrar inicio de la solicitud
    start_time = time.time()
    client_host = request.client.host
    method = request.method
    url = request.url.path
    query_params = dict(request.query_params)
    
    logger.info(f"Inicio de solicitud: {method} {url}")
    logger.info(f"Cliente: {client_host}")
    if query_params:
        logger.info(f"Parámetros: {query_params}")
    
    # Procesar la solicitud
    try:
        response: Response = await call_next(request)
        process_time = time.time() - start_time
        
        # Registrar respuesta exitosa
        logger.info(f"Respuesta exitosa: {response.status_code} - Tiempo: {process_time:.2f}s")
        
        # Agregar headers de procesamiento
        response.headers["X-Process-Time"] = str(process_time)
        
        return response
        
    except Exception as e:
        process_time = time.time() - start_time
        logger.error(f"Error en solicitud: {method} {url} - {str(e)} - Tiempo: {process_time:.2f}s")
        raise e

class RequestLoggingMiddleware:
    """Clase para middleware de logging más avanzado"""
    
    def __init__(self, app):
        self.app = app
        
    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
            
        request = Request(scope, receive)
        
        # Registrar información detallada
        logger.info(f"""
=== NUEVA SOLICITUD ===
Método: {request.method}
URL: {request.url}
Headers: {dict(request.headers)}
Cliente: {request.client.host if request.client else 'Desconocido'}
Fecha: {time.strftime('%Y-%m-%d %H:%M:%S')}
======================
        """.strip())
        
        start_time = time.time()
        
        async def send_wrapper(message):
            if message["type"] == "http.response.start":
                process_time = time.time() - start_time
                logger.info(f"Solicitud completada en {process_time:.3f} segundos")
            await send(message)
            
        await self.app(scope, receive, send_wrapper)
