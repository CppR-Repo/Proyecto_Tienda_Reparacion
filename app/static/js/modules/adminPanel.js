/**
 * adminPanel.js - Endpoints Asíncronos de la Consola Maestra
 * Responsabilidad: Comunicar los cambios de fallas, estados y precios vía Fetch API (AJAX)
 * sin interrumpir la experiencia de navegación del Administrador.
 */

export function initAdminPanel() {
    // 1. Selector de Estados de Taller (Pendiente, Taller, Listo)
    const adminSelects = document.querySelectorAll('.admin-select-status');
    adminSelects.forEach(select => {
        select.addEventListener('change', async () => {
            const ordenId = select.getAttribute('data-id'); // Captura el ID Único Universal (UUID)
            const nuevoEstado = select.value;
            select.style.opacity = '0.5'; // Feedback visual de carga
            
            try {
                await fetch('/api/reparaciones/actualizar', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ id: ordenId, estado: nuevoEstado })
                });
            } catch (e) { 
                console.error('Error de comunicación con el servidor TechCppR:', e); 
            }
            select.style.opacity = '1';
        });
    });

    // 2. Modificación en Tiempo Real de Presupuestos (Precios)
    const adminPrices = document.querySelectorAll('.admin-input-price');
    adminPrices.forEach(input => {
        input.addEventListener('change', async () => {
            const ordenId = input.getAttribute('data-id');
            const nuevoPrecio = input.value;
            
            try {
                await fetch('/api/reparaciones/actualizar', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ id: ordenId, presupuesto: nuevoPrecio })
                });
            } catch (err) { 
                console.error('Error al guardar el nuevo precio:', err); 
            }
        });
    });

    // 3. Modificación en Tiempo Real de descripciones de Fallas Reportadas
    const adminFallas = document.querySelectorAll('.admin-input-falla');
    adminFallas.forEach(input => {
        input.addEventListener('change', async () => {
            const ordenId = input.getAttribute('data-id');
            const nuevaFalla = input.value;
            
            try {
                await fetch('/api/reparaciones/actualizar', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ id: ordenId, falla: nuevaFalla })
                });
            } catch (err) { 
                console.error('Error al actualizar la descripción de la falla:', err); 
            }
        });
    });
}