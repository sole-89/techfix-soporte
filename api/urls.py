from django.urls import path
from . import views

# Rutas de la aplicación 'api' para TechFix Soporte
urlpatterns = [
    # 1. Página de Inicio / Bienvenida
    path('', views.inicio, name='inicio'),

    # 2. Catálogo de Servicios Técnicos
    path('servicios/', views.lista_servicios, name='servicios'),

    # 3. Cotizador Online de Reparaciones y Mantenimiento
    path('cotizador/', views.cotizador, name='cotizador'),

    # 4. Información Institucional del Laboratorio Técnico
    path('nosotros/', views.nosotros, name='nosotros'),

    # 5. Mesa de Ayuda y Contacto Directo
    path('contacto/', views.contacto, name='contacto'),
]
