from flask import request, g
import json

def init_audit_middleware(app):
    @app.after_request
    def audit_log_action(response):
        # Solo auditar acciones de modificación y si la petición fue exitosa
        if request.method in ['POST', 'PUT', 'DELETE'] and response.status_code < 400:
            user_id = getattr(g, 'user_id', None) # Obtenido del JWT
            
            # Guardar en la tabla audit_log
            # Nota: Aquí invocarías a tu función de db_config.py
            log_data = {
                "user_id": user_id,
                "action": request.method,
                "path": request.path,
                "payload": request.get_json()
            }
            print(f"Auditoría registrada: {log_data}") 
        return response