from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Conexión de las URLs de la aplicación api mediante include()
    path('', include('api.urls')),
]
