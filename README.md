# ⚙️ TechCppR - ERP/CRM de Servicio Técnico y E-Commerce Modular

![TechCppR Home Showcase](/docs/screenshot-home.png)

¡Bienvenido a **TechCppR**! Esta aplicación web Full Stack es un entorno de software integrado diseñado para la administración avanzada de una tienda de servicio técnico y soporte técnico (PCs, laptops, tablets y celulares) unificado con una pasarela comercial de venta de componentes y periféricos de hardware.

Este proyecto demuestra un dominio senior en ingeniería de software, implementando patrones de arquitectura desacoplados y modulares tanto en el Backend (Blueprints en Python/Flask) como en el Frontend (módulos ES6 en JavaScript y maquetación CSS por componentes).

---

## 🚀 Características Avanzadas y Reglas de Negocio Implementadas

### 🔒 Autenticación Segura y Capa Controladora Separada
* **Criptografía OWASP:** Registro e inicio de sesión seguro con contraseñas encriptadas mediante hashes criptográficos en el servidor utilizando **Werkzeug Security**.
* **Filtros de Intercepción:** Rutas totalmente protegidas mediante control de variables de estado en sesión, redirigiendo intrusos al Login de forma automatizada.

### 📦 Catálogo de Hardware y Automatización de Inventarios
* **Regla de Stock Cero:** Si un periférico agota sus unidades, la interfaz visual activa de forma reactiva la clase `.disabled-card`, mutando los botones a "Sin Stock" y deshabilitando la interacción física.
* **Cierre Automático de Caja:** Al confirmarse un cobro con tarjeta o registrar un pago manual en efectivo por el administrador, las cantidades en inventario disminuyen con precisión matemática en el backend.

### 🛠️ Taller Técnico con Flujo ERP/CRM de Seis Columnas
* **Identificadores UUID:** Cada solicitud genera un ID único universal inmutable (`uuid4`) eliminando vulnerabilidades por indexación y permitiendo operar múltiples presupuestos simultáneos de forma aislada.
* **Control Dual por Roles:**
  * **Vista Cliente (5 Columnas):** Visualiza fallas, monitorea estados de taller y aprueba/rechaza cotizaciones a través de una ventana modal moderna. Si el equipo ingresa a líneas de taller, el sistema bloquea los botones protegiendo las horas de trabajo.
  * **Vista Administrador (6 Columnas):** El panel maestro añade una columna exclusiva para auditoría de pagos (Tarjeta / Efectivo), permitiendo además la corrección de fallas reportadas y presupuestos sobre órdenes activas.

### 🛒 Carrito Combinado y Contador de Contexto Global
* **Procesador de Contexto:** Flask calcula dinámicamente en cada petición la suma de periféricos de hardware y órdenes técnicas aprobadas por el cliente, reflejando el total en el Navbar global de forma ininterrumpida.
* **Checkout Integrado:** La caja compila subtotales de hardware y mano de obra del soporte técnico en una única liquidación bancaria.

### 📱 Diseño Elástico Responsivo y Control de Escala (Zoom Fix)
* **Mobile-First Tables:** Mediante Media Queries y mapeo de atributos `data-label`, las pesadas tablas corporativas mutan de forma fluida a bloques de tarjetas verticales adaptadas para smartphones y tablets.
* **Zoom-Fix Layout:** El encabezado y pie de página cuentan con contenedores rígidos con tope de ancho a `1200px` alineados con el cuerpo, asegurando que la interfaz mantenga simetría de grilla impecable al alejarse el zoom para auditorías visuales o capturas de pantalla.

---

## 📂 Arquitectura Detallada de Archivos

```text
tienda-reparaciones-py/
│
├── app/
│   ├── __init__.py          # Inicializador Core, inyección de variables de contexto y Blueprints
│   ├── database.py          # Persistencia simulada y Mock DB con asignación UUID
│   │
│   ├── routes_auth.py       # Controlador desacoplado de Sesiones y Seguridad
│   ├── routes_shop.py       # Controlador de e-Commerce, Carrito y Pasarela Comercial
│   ├── routes_tech.py       # Controlador ERP del Taller y API Maestra del Administrador
│   │
│   ├── static/
│   │   ├── css/
│   │   │   ├── styles.css   # Índice orquestador maestro de estilos mediante @import
│   │   │   └── modules/     # Submódulos CSS desacoplados por componentes
│   │   │       ├── variables.css, navbar.css, catalog.css, forms.css, panels.css, footer.css, responsive.css
│   │   └── js/
│   │       ├── main.js      # Punto de entrada de JavaScript (Orquestador ES6 module)
│   │       └── modules/     # Submódulos de comportamiento interactivo aislados
│   │           ├── uiEffects.js, modalManager.js, adminPanel.js
│   │
│   └── templates/           # Vistas dinámicas basadas en herencia de bloques Jinja2
│       └── base.html, index.html, login.html, register.html, servicios.html, mis_reparaciones.html, carrito.html
│
├── .gitignore
├── requirements.txt
└── run.py
```

---

## 💻 Puesta en Marcha Local

1. **Clonar e Ingresar:**
   ```bash
   git clone https://github.com
   cd tienda-reparaciones-py
   ```
2. **Activar Entorno e Instalar Requerimientos:**
   ```bash
   python -m venv venv
   # En Windows:
   .\venv\Scripts\Activate.ps1
   # Instalar:
   pip install -r requirements.txt
   ```
3. **Ejecutar:**
   ```bash
   python run.py
   ```
   Navegar a: `http://127.0.0.1:5000`

---

## 🔑 Credenciales Maestras del Administrador
* **Email:** `admin@tienda.com`
* **Contraseña:** `admin123`

---
Desarrollado con estándares profesionales de arquitectura limpia y diseño responsivo para portafolio Full Stack. ⚙️
