/**
 * main.js - Punto de Entrada General de JavaScript (Orquestador Principal)
 * Responsabilidad: Inicializar de forma ordenada los submódulos de la app TechCppR.
 */

import { initUiEffects } from './modules/uiEffects.js';
import { initModalManager } from './modules/modalManager.js';
import { initAdminPanel } from './modules/adminPanel.js';

// Asegura que los scripts se ejecuten una vez que el árbol HTML (DOM) esté completamente cargado
document.addEventListener('DOMContentLoaded', () => {
    
    // Inicialización del módulo de micro-interacciones estéticas
    initUiEffects();
    
    // Inicialización del motor unificado de ventanas modales
    initModalManager();
    
    // Inicialización del panel de administración asíncrono
    initAdminPanel();
    
    console.log('🚀 Sistema modular JavaScript inicializado con éxito en TechCppR.');
});