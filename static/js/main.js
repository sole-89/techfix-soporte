// ==========================================================================
// TechFix Soporte - JavaScript Principal
// ==========================================================================

document.addEventListener('DOMContentLoaded', function () {
    console.log('TechFix Soporte Web cargada correctamente.');

    // Activar tooltips de Bootstrap si existen
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});
