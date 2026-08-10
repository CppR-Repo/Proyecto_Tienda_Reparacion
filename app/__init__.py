import os
from flask import Flask, session
from app.database import SOLICITUDES_REPARACION

def create_app():
    app = Flask(__name__)
    
    # Token criptográfico aleatorio seguro
    app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24))

    # Registro de los Blueprints modulares del Backend
    from app.routes_auth import auth_bp
    from app.routes_shop import shop_bp
    from app.routes_tech import tech_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(shop_bp)
    app.register_blueprint(tech_bp)

    # PRO-TIP SENIOR: Procesador de contexto para calcular el contador global en tiempo real
    @app.context_processor
    def inject_cart_counter():
        if 'email' in session:
            # 1. Contamos las unidades de productos físicos en el carrito
            cant_productos = sum(item['cantidad'] for item in session.get('carrito', []))
            
            # 2. Contamos las reparaciones técnicas aceptadas por este usuario específico
            cant_reparaciones = sum(
                1 for o in SOLICITUDES_REPARACION 
                if o['usuario_email'] == session['email'] and o['aprobado'] == 'Aceptado'
            )
            return dict(total_items_carrito = cant_productos + cant_reparaciones)
        return dict(total_items_carrito = 0)

    return app