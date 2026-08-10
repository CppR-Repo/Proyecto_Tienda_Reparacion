"""
routes_tech.py - Controlador ERP/CRM del Taller Técnico
Responsabilidad: Gestionar el flujo de órdenes, presupuestos e interacciones de la API del administrador.
"""
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from app.database import SOLICITUDES_REPARACION

tech_bp = Blueprint('tech', __name__)

@tech_bp.route('/servicios', methods=['GET', 'POST'])
def servicios():
    if 'user' not in session:
        flash('Debes iniciar sesión para solicitar servicio técnico.', 'warning')
        return redirect(url_for('auth.login'))
        
    if request.method == 'POST':
        solicitud = {
            'id': str(uuid.uuid4()), # ID Único Universal Inmutable
            'usuario_email': session['email'],
            'usuario_nombre': session['user'],
            'dispositivo': request.form.get('dispositivo'),
            'falla': request.form.get('falla'),
            'estado': 'Pendiente de Revisión',
            'presupuesto': 0,
            'aprobado': 'Pendiente'
        }
        SOLICITUDES_REPARACION.append(solicitud)
        flash('Orden de reparación registrada correctamente en los servidores de TechCppR.', 'success')
        return redirect(url_for('tech.mis_reparaciones'))
        
    return render_template('servicios.html')

@tech_bp.route('/mis-reparaciones')
def mis_reparaciones():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
        
    if session.get('email') == 'admin@tienda.com':
        mis_ordenes = SOLICITUDES_REPARACION
    else:
        mis_ordenes = [o for o in SOLICITUDES_REPARACION if o['usuario_email'] == session['email']]
        
    return render_template('mis_reparaciones.html', ordenes=mis_ordenes)

@tech_bp.route('/api/reparaciones/actualizar', methods=['POST'])
def actualizar_reparacion():
    if session.get('email') != 'admin@tienda.com':
        return jsonify({'success': False, 'message': 'No autorizado'}), 403
    
    data = request.get_json()
    orden_id = data.get('id')
    nuevo_estado = data.get('estado')
    nuevo_presupuesto = data.get('presupuesto')
    nueva_falla = data.get('falla')

    orden = next((o for o in SOLICITUDES_REPARACION if o['id'] == orden_id), None)
    
    if orden:
        if nueva_falla and orden['estado'] == 'Pendiente de Revisión':
            orden['falla'] = nueva_falla
        if nuevo_estado:
            orden['estado'] = nuevo_estado
        if nuevo_presupuesto is not None:
            if float(nuevo_presupuesto) != orden['presupuesto']:
                orden['presupuesto'] = float(nuevo_presupuesto)
                orden['aprobado'] = 'Pendiente'
        return jsonify({'success': True})
    return jsonify({'success': False, 'message': 'No encontrado'}), 404

@tech_bp.route('/reparaciones/eliminar/<string:orden_id>', methods=['POST'])
def eliminar_reparacion(orden_id):
    if session.get('email') != 'admin@tienda.com':
        return redirect(url_for('tech.mis_reparaciones'))
    
    global SOLICITUDES_REPARACION
    orden = next((o for o in SOLICITUDES_REPARACION if o['id'] == orden_id), None)
    if orden and (orden['aprobado'] == 'Rechazado' or 'Listo' in orden['estado']):
        # Sobreescritura segura de la lista en memoria eliminando el UUID coincidente
        SOLICITUDES_REPARACION[:] = [o for o in SOLICITUDES_REPARACION if o['id'] != orden_id]
        flash('Registro de orden eliminado con éxito de los archivos log.', 'success')
    return redirect(url_for('tech.mis_reparaciones'))

@tech_bp.route('/reparaciones/responder/<string:orden_id>/<string:decision>')
def responder_presupuesto(orden_id, decision):
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    orden = next((o for o in SOLICITUDES_REPARACION if o['id'] == orden_id), None)
    if orden and orden['usuario_email'] == session['email']:
        if decision == 'aceptar':
            orden['aprobado'] = 'Aceptado'
            flash('¡Presupuesto aprobado! Se ha cargado a tu carrito de compras unificado.', 'success')
        elif decision == 'rechazar':
            orden['aprobado'] = 'Rechazado'
            flash('Presupuesto rechazado correctamente.', 'info')
    return redirect(url_for('tech.mis_reparaciones'))

@tech_bp.route('/reparaciones/cancelar-aprobacion/<string:orden_id>')
def cancelar_aprobacion(orden_id):
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    orden = next((o for o in SOLICITUDES_REPARACION if o['id'] == orden_id), None)
    if orden and orden['usuario_email'] == session['email']:
        if orden['estado'] == 'Pendiente de Revisión':
            orden['aprobado'] = 'Pendiente'
            flash('Se removió la reparación del carrito de TechCppR.', 'info')
        else:
            flash('Acción bloqueada por sistema: El equipo ya se encuentra desarmado en Taller.', 'danger')
    return redirect(url_for('tech.mis_reparaciones'))

@tech_bp.route('/reparaciones/confirmar-pago-manual/<string:orden_id>', methods=['POST'])
def confirmar_pago_manual(orden_id):
    if session.get('email') != 'admin@tienda.com':
        return redirect(url_for('shop.index'))
    
    orden = next((o for o in SOLICITUDES_REPARACION if o['id'] == orden_id), None)
    if orden:
        orden['aprobado'] = 'Pagado'
        orden['estado'] = 'Listo para Retirar (Pagado)'
        flash('Pago manual en efectivo/transferencia confirmado y asentado con éxito.', 'success')
    return redirect(url_for('tech.mis_reparaciones'))
