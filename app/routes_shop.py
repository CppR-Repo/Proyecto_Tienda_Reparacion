"""
routes_shop.py - Controlador Comercial E-Commerce
Responsabilidad: Administrar la galería de componentes, carrito de compras y control de stock.
"""
from flask import Blueprint, render_template, redirect, url_for, flash, session, request
from app.database import PRODUCTOS, SOLICITUDES_REPARACION

shop_bp = Blueprint('shop', __name__)

@shop_bp.route('/')
def index():
    return render_template('index.html', productos=PRODUCTOS)

@shop_bp.route('/comprar/<int:producto_id>', methods=['POST'])
def comprar(producto_id):
    if 'user' not in session:
        flash('Inicia sesión para añadir componentes a tu carrito.', 'warning')
        return redirect(url_for('auth.login'))

    prod = next((p for p in PRODUCTOS if p['id'] == producto_id), None)
    if prod and prod['stock'] > 0:
        carrito = session.get('carrito', [])
        item = next((i for i in carrito if i['id'] == producto_id), None)
        
        if item:
            if item['cantidad'] < prod['stock']:
                item['cantidad'] += 1
                flash(f'Agregaste otra unidad de {prod["nombre"]}.', 'success')
            else:
                flash('Máximo stock disponible alcanzado.', 'warning')
        else:
            carrito.append({'id': prod['id'], 'nombre': prod['nombre'], 'precio': prod['precio'], 'cantidad': 1})
            flash(f'{prod["nombre"]} añadido al carrito.', 'success')
            
        session['carrito'] = carrito
    return redirect(url_for('shop.index'))

@shop_bp.route('/carrito')
def ver_carrito():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    carrito_productos = session.get('carrito', [])
    
    # CORRECCIÓN: Filtramos y traemos directamente el objeto de la orden sin usar enumerate()
    mis_reparaciones_aprobadas = [
        o for o in SOLICITUDES_REPARACION
        if o['usuario_email'] == session['email'] and o['aprobado'] == 'Aceptado'
    ]
    
    # Cálculo preciso de totales combinados
    total_productos = sum(item['precio'] * item['cantidad'] for item in carrito_productos)
    total_reparaciones = sum(o['presupuesto'] for o in mis_reparaciones_aprobadas)
    
    return render_template('carrito.html', 
                           productos=carrito_productos, 
                           reparaciones=mis_reparaciones_aprobadas,
                           total=total_productos + total_reparaciones)


@shop_bp.route('/carrito/modificar/<int:prod_id>/<string:accion>')
def modificar_cantidad_carrito(prod_id, accion):
    carrito = session.get('carrito', [])
    prod = next((p for p in PRODUCTOS if p['id'] == prod_id), None)
    
    for item in carrito:
        if item['id'] == prod_id:
            if accion == 'sumar':
                if prod and item['cantidad'] < prod['stock']:
                    item['cantidad'] += 1
                else:
                    flash('No hay más stock físico en góndola.', 'warning')
            elif accion == 'restar':
                item['cantidad'] -= 1
                if item['cantidad'] <= 0:
                    carrito = [i for i in carrito if i['id'] != prod_id]
            break
            
    session['carrito'] = carrito
    return redirect(url_for('shop.ver_carrito'))

@shop_bp.route('/carrito/eliminar/<int:prod_id>')
def eliminar_carrito(prod_id):
    carrito = session.get('carrito', [])
    session['carrito'] = [i for i in carrito if i['id'] != prod_id]
    flash('Producto removido de la orden de compra.', 'info')
    return redirect(url_for('shop.ver_carrito'))

@shop_bp.route('/carrito/pagar', methods=['POST'])
def pagar_todo():
    carrito = session.get('carrito', [])
    
    # Descontamos el stock físico de la base de datos al impactar el pago bancario
    for item in carrito:
        prod = next((p for p in PRODUCTOS if p['id'] == item['id']), None)
        if prod:
            prod['stock'] = max(0, prod['stock'] - item['cantidad'])

    # Seteamos las órdenes técnicas vinculadas como liquidadas
    for o in SOLICITUDES_REPARACION:
        if o['usuario_email'] == session.get('email') and o['aprobado'] == 'Aceptado':
            o['aprobado'] = 'Pagado'
            o['estado'] = 'Listo para Retirar (Pagado)'
            
    session['carrito'] = []
    flash('¡Pago con tarjeta procesado con éxito en la pasarela de TechCppR!', 'success')
    return redirect(url_for('shop.index'))