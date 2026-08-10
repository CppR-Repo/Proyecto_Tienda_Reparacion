/**
 * uiEffects.js - Gestión de Micro-interacciones y Efectos Visuales
 * Responsabilidad: Manejar comportamientos estéticos de la UI global.
 */

export function initUiEffects() {
    // Busca la caja de alertas flash inyectada por Flask
    const alertBox = document.getElementById('alert-box');
    
    if (alertBox) {
        // Temporizador para desvanecer la alerta automáticamente tras 4 segundos
        setTimeout(() => {
            alertBox.style.opacity = '0';
            alertBox.style.transition = 'opacity 0.5s ease';
            
            // Remueve el elemento del DOM completamente tras la animación
            setTimeout(() => alertBox.remove(), 500);
        }, 4000);
    }
}