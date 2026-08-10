"""
routes_auth.py - Controlador de Seguridad y Autenticación
Responsabilidad: Gestionar el ciclo de vida de las sesiones de usuario (Login, Register, Logout).
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from app.database import USERS_DB

# Definición del Blueprint independiente de autenticación
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email in USERS_DB:
            flash('El correo electrónico ya está registrado.', 'danger')
            return redirect(url_for('auth.register'))
            
        # Hashing criptográfico seguro antes de persistir en memoria
        USERS_DB[email] = {'username': username, 'password': generate_password_hash(password)}
        flash('Registro exitoso. Ya puedes iniciar sesión en TechCppR.', 'success')
        return redirect(url_for('auth.login'))
        
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = USERS_DB.get(email)
        
        if user and check_password_hash(user['password'], password):
            session['user'] = user['username']
            session['email'] = email
            if 'carrito' not in session:
                session['carrito'] = []
            flash(f'¡Bienvenido, {user["username"]} a TechCppR!', 'success')
            return redirect(url_for('shop.index')) # Redirecciona al Blueprint de la tienda
            
        flash('Credenciales incorrectas. Inténtalo de nuevo.', 'danger')
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente.', 'info')
    return redirect(url_for('shop.index'))