import uuid
from werkzeug.security import generate_password_hash

USERS_DB = {
    "admin@tienda.com": {
        "username": "Admin",
        "password": generate_password_hash("admin123")
    }
}

SOLICITUDES_REPARACION = [
    {
        'id': '9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d',
        'usuario_email': 'cliente_prueba@correo.com',
        'usuario_nombre': 'Carlos Cliente',
        'dispositivo': 'Laptop HP Pavillion',
        'falla': 'No da video, parpadea la luz del bloq mayús',
        'estado': 'Pendiente de Revisión',
        'presupuesto': 0, # 0 significa que aún no se presupuestó
        'aprobado': 'Pendiente'    # 'Pendiente', 'Aceptado', 'Rechazado'
    }
]

# Catálogo actualizado con tus 9 imágenes .webp locales
PRODUCTOS = [
    {"id": 1, "nombre": "Mouse gamer Raptor Storm Grip", "categoria": "Componentes", "precio": 22000, "stock": 5, "imagen": "producto1.webp"},
    {"id": 2, "nombre": "Teclado Redragon Ucal K673 RGB", "categoria": "Componentes", "precio": 78000, "stock": 2, "imagen": "producto2.webp"},
    {"id": 3, "nombre": "Auriculares Redragon Zeus Pro Wireless H510-PRO", "categoria": "Componentes", "precio": 132000, "stock": 0, "imagen": "producto3.webp"},
    {"id": 4, "nombre": "Gabinete Noxi Gaming Zowi", "categoria": "Componentes", "precio": 51000, "stock": 10, "imagen": "producto4.webp"},
    {"id": 5, "nombre": "Mother Gigabyte B760M Gaming Plus WiFi DDR4", "categoria": "Componentes", "precio": 286000, "stock": 0, "imagen": "producto5.webp"},
    {"id": 6, "nombre": "AMD Ryzen 5 Serie 8000", "categoria": "Periféricos", "precio": 279000, "stock": 4, "imagen": "producto6.webp"},
    {"id": 7, "nombre": "RAM Kingston FURY Beast DDR5 RGB", "categoria": "Componentes", "precio": 530500, "stock": 3, "imagen": "producto7.webp"},
    {"id": 8, "nombre": "Gigabyte GeForce RTX 5070 Windforce OC SFF 12GB GDDR7", "categoria": "Componentes", "precio": 1740000, "stock": 7, "imagen": "producto8.webp"},
    {"id": 9, "nombre": "EVGA 1000 GQ 80 Plus Gold 1000W", "categoria": "Componentes", "precio": 345000, "stock": 1, "imagen": "producto9.webp"}
]
