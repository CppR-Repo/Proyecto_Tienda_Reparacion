/**
 * modalManager.js - Motor Unificado de la Ventana Modal Premium
 * Responsabilidad: Centralizar las reconfirmaciones del taller y del carrito de TechCppR.
 */

export function initModalManager() {
    const modalOverlay = document.getElementById('custom-confirm-modal');
    const modalTitle = document.getElementById('modal-title-content');
    const modalText = document.getElementById('modal-text-content');
    const modalConfirmBtn = document.getElementById('modal-btn-confirm');
    const modalCancelBtn = document.getElementById('modal-btn-cancel');
    
    // Captura todos los botones de enlaces del Taller y Carrito (Aceptar/Rechazar/Quitar)
    const triggerButtons = document.querySelectorAll('.trigger-modal-btn');
    let checkoutSubmitActive = false; // Bandera para interceptar el formulario de pago

    // Mapeo dinámico para botones basados en atributos DATA
    triggerButtons.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault(); // Cancela la navegación inmediata del enlace
            checkoutSubmitActive = false;

            const targetUrl = btn.getAttribute('data-url');
            const customTitle = btn.getAttribute('data-title') || '⚠️ Confirmación';
            const customMessage = btn.getAttribute('data-mensaje');

            // Inyección dinámica de datos en el esqueleto de la modal
            modalTitle.innerText = customTitle;
            modalText.innerText = customMessage;
            modalConfirmBtn.setAttribute('href', targetUrl);
            modalConfirmBtn.style.display = 'inline-block';

            modalOverlay.classList.add('active'); // Despliega la modal con desenfoque CSS
        });
    });

    // Intercepción dedicada para el botón de Checkout con tarjeta
    const checkoutBtn = document.getElementById('trigger-checkout-payment');
    if (checkoutBtn) {
        checkoutBtn.addEventListener('click', () => {
            checkoutSubmitActive = true;

            const customTitle = checkoutBtn.getAttribute('data-title');
            const customMessage = checkoutBtn.getAttribute('data-mensaje');

            modalTitle.innerText = customTitle;
            modalText.innerText = customMessage;
            modalConfirmBtn.removeAttribute('href'); // Desactiva redirección directa

            modalOverlay.classList.add('active');
        });
    }

    // Escuchador del clic de confirmación final dentro de la modal
    if (modalConfirmBtn) {
        modalConfirmBtn.addEventListener('click', (e) => {
            if (checkoutSubmitActive) {
                e.preventDefault();
                modalOverlay.classList.remove('active');
                // Dispara el envío del formulario oculto de Flask para procesar stock
                document.getElementById('hidden-payment-form').submit();
            }
        });
    }

    // Funciones de cierre (Al presionar Cancelar o hacer clic en el fondo oscuro)
    if (modalCancelBtn) {
        modalCancelBtn.addEventListener('click', () => { modalOverlay.classList.remove('active'); });
    }
    if (modalOverlay) {
        modalOverlay.addEventListener('click', (e) => { 
            if (e.target === modalOverlay) modalOverlay.classList.remove('active'); 
        });
    }
}