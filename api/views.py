import json
from pathlib import Path
from django.conf import settings
from django.shortcuts import render

# Importamos el paquete externo 'humanize' para formatear números y montos de manera legible
import humanize


def cargar_servicios_desde_json():
    """
    Función auxiliar para leer el archivo de datos JSON de forma segura.
    Cumple con el requisito de no usar bases de datos y utilizar json.load().
    """
    ruta_json = settings.BASE_DIR / 'data' / 'servicios.json'
    servicios = []

    if ruta_json.exists():
        try:
            with open(ruta_json, mode='r', encoding='utf-8') as archivo:
                # Lectura de datos desde archivo JSON
                servicios = json.load(archivo)
        except (json.JSONDecodeError, OSError) as error:
            print(f"Error al abrir el archivo JSON: {error}")
            servicios = []
    else:
        print(f"No se encontró el archivo JSON en: {ruta_json}")

    # Formateamos los precios usando el paquete externo 'humanize'
    for servicio in servicios:
        precio_num = servicio.get('precio', 0)
        # humanize.intcomma formatea números con separador (ej: 25000 -> 25,000)
        # Adaptamos el formato con punto para pesos chilenos ($25.000 CLP)
        precio_legible = humanize.intcomma(precio_num).replace(',', '.')
        servicio['precio_formateado'] = f"${precio_legible}"

    return servicios


# ==============================================================================
# 1. PÁGINA DE INICIO (HOME)
# ==============================================================================
def inicio(request):
    """
    Vista de la página principal de TechFix Soporte.
    Calcula estadísticas en tiempo real usando ciclos for, condiciones if y
    operaciones matemáticas de Python a partir de los datos del archivo JSON.
    """
    servicios = cargar_servicios_desde_json()

    # Variables para cálculos estadísticos
    total_servicios = len(servicios)
    contador_urgentes = 0
    suma_precios = 0
    precio_minimo = None
    precio_maximo = None

    # Ciclo for para recorrer la lista y realizar cálculos
    for servicio in servicios:
        precio = servicio.get('precio', 0)
        suma_precios += precio

        # Condición if para contar servicios con prioridad urgente
        if servicio.get('urgente') is True:
            contador_urgentes += 1

        # Identificar precio mínimo y máximo mediante comparaciones
        if precio_minimo is None or precio < precio_minimo:
            precio_minimo = precio

        if precio_maximo is None or precio > precio_maximo:
            precio_maximo = precio

    # Operación matemática: promedio de precios
    if total_servicios > 0:
        precio_promedio = round(suma_precios / total_servicios)
    else:
        precio_promedio = 0

    # Usamos humanize para formatear los valores numéricos calculados
    precio_promedio_txt = f"${humanize.intcomma(precio_promedio).replace(',', '.')}"
    precio_minimo_txt = f"${humanize.intcomma(precio_minimo or 0).replace(',', '.')}"
    precio_maximo_txt = f"${humanize.intcomma(precio_maximo or 0).replace(',', '.')}"

    # Seleccionamos los primeros 4 servicios como destacados para la portada
    servicios_destacados = servicios[:4]

    contexto = {
        'total_servicios': total_servicios,
        'contador_urgentes': contador_urgentes,
        'precio_promedio': precio_promedio_txt,
        'precio_minimo': precio_minimo_txt,
        'precio_maximo': precio_maximo_txt,
        'servicios_destacados': servicios_destacados,
    }

    return render(request, 'inicio.html', contexto)


# ==============================================================================
# 2. PÁGINA DEL CATÁLOGO DE SERVICIOS
# ==============================================================================
def lista_servicios(request):
    """
    Vista del catálogo completo de servicios técnicos.
    Permite filtrar por categoría (Hardware, Software, Datos, Redes) y
    muestra las tarjetas de servicio con su información detallada.
    """
    servicios_todos = cargar_servicios_desde_json()

    # Obtener el parámetro de categoría enviado por la URL (GET)
    categoria_filtro = request.GET.get('categoria', 'Todos').strip()

    contador_urgentes = 0
    servicios_filtrados = []

    # Ciclo for con condiciones if para filtrar servicios y contar urgencias
    for servicio in servicios_todos:
        # Contar urgencias en la totalidad de servicios
        if servicio.get('urgente') is True:
            contador_urgentes += 1

        # Filtrar según la categoría solicitada
        if not categoria_filtro or categoria_filtro.lower() == 'todos':
            servicios_filtrados.append(servicio)
        else:
            cat_item = servicio.get('categoria', '')
            if cat_item.lower() == categoria_filtro.lower():
                servicios_filtrados.append(servicio)

    # Cálculo adicional: total de servicios resultantes en la vista
    total_filtrados = len(servicios_filtrados)

    contexto = {
        'servicios': servicios_filtrados,
        'contador_urgentes': contador_urgentes,
        'categoria_actual': categoria_filtro if categoria_filtro else 'Todos',
        'categoria_seleccionada': categoria_filtro if categoria_filtro else 'Todos',
        'total_filtrados': total_filtrados,
    }

    return render(request, 'servicios.html', contexto)


# ==============================================================================
# 3. PÁGINA DEL COTIZADOR ONLINE
# ==============================================================================
def cotizador(request):
    """
    Vista de la calculadora de presupuestos para reparaciones y mantención.
    Implementa lógica matemática completa:
    - Multiplicaciones (precio * cantidad)
    - Descuentos condicionales según cantidad de equipos y tipo de cliente
    - Cálculo de IVA chileno (19%)
    - Sumas y restas para el total final
    """
    servicios = cargar_servicios_desde_json()
    resultado_cotizacion = None

    # Procesar si el usuario envía parámetros para cotizar
    id_servicio_str = request.GET.get('servicio_id')
    cantidad_str = request.GET.get('cantidad', '1')
    tipo_cliente = request.GET.get('tipo_cliente', 'particular')

    if id_servicio_str:
        try:
            servicio_id = int(id_servicio_str)
            cantidad = int(cantidad_str)
            if cantidad < 1:
                cantidad = 1
        except ValueError:
            servicio_id = None
            cantidad = 1

        # Buscar el servicio seleccionado en la lista usando un ciclo for
        servicio_seleccionado = None
        for s in servicios:
            if s.get('id') == servicio_id:
                servicio_seleccionado = s
                break

        # Si encontramos el servicio, realizamos los cálculos matemáticos
        if servicio_seleccionado:
            precio_unitario = servicio_seleccionado.get('precio', 0)

            # 1. Operación matemática: Subtotal = precio unitario * cantidad
            subtotal = precio_unitario * cantidad

            # 2. Condiciones if para aplicar porcentaje de descuento
            porcentaje_descuento = 0.0
            motivo_descuento = "Sin descuento aplicado"

            if cantidad >= 3:
                # 15% de descuento por 3 o más equipos
                porcentaje_descuento = 0.15
                motivo_descuento = "15% de descuento por volumen (3+ equipos)"
            elif cantidad == 2:
                # 10% de descuento por 2 equipos
                porcentaje_descuento = 0.10
                motivo_descuento = "10% de descuento por 2 equipos"
            elif tipo_cliente == 'estudiante':
                # 10% de descuento para estudiantes
                porcentaje_descuento = 0.10
                motivo_descuento = "10% de descuento Estudiante / Convenio INACAP"
            elif tipo_cliente == 'empresa':
                # 5% de descuento para empresas
                porcentaje_descuento = 0.05
                motivo_descuento = "5% de descuento Corporativo"

            # 3. Operación matemática: Monto de descuento
            monto_descuento = round(subtotal * porcentaje_descuento)

            # 4. Operación matemática: Subtotal neto con descuento
            subtotal_neto = subtotal - monto_descuento

            # 5. Operación matemática: IVA (19% en Chile)
            iva = round(subtotal_neto * 0.19)

            # 6. Operación matemática: Total final estimado
            total_final = subtotal_neto + iva

            # Empaquetamos los datos del cálculo en un diccionario con formato legible
            resultado_cotizacion = {
                'servicio': servicio_seleccionado,
                'cantidad': cantidad,
                'tipo_cliente': tipo_cliente.capitalize(),
                'precio_unitario': f"${humanize.intcomma(precio_unitario).replace(',', '.')}",
                'subtotal': f"${humanize.intcomma(subtotal).replace(',', '.')}",
                'porcentaje_descuento': int(porcentaje_descuento * 100),
                'motivo_descuento': motivo_descuento,
                'monto_descuento': f"${humanize.intcomma(monto_descuento).replace(',', '.')}",
                'subtotal_neto': f"${humanize.intcomma(subtotal_neto).replace(',', '.')}",
                'iva': f"${humanize.intcomma(iva).replace(',', '.')}",
                'total_final': f"${humanize.intcomma(total_final).replace(',', '.')}",
                'total_final_num': total_final,
            }

    contexto = {
        'servicios': servicios,
        'cotizacion': resultado_cotizacion,
        'servicio_seleccionado_id': int(id_servicio_str) if id_servicio_str and id_servicio_str.isdigit() else None,
        'cantidad_seleccionada': int(cantidad_str) if cantidad_str and cantidad_str.isdigit() else 1,
        'tipo_cliente_seleccionado': tipo_cliente,
    }

    return render(request, 'cotizador.html', contexto)


# ==============================================================================
# 4. PÁGINA INSTITUCIONAL: NOSOTROS Y LABORATORIO
# ==============================================================================
def nosotros(request):
    """
    Vista institucional de TechFix Soporte.
    Agrupa servicios por categoría para mostrar las capacidades técnicas del laboratorio.
    """
    servicios = cargar_servicios_desde_json()

    # Contar cuántos servicios hay por categoría utilizando un ciclo for y diccionario
    categorias_conteo = {}
    for servicio in servicios:
        cat = servicio.get('categoria', 'Otros')
        if cat in categorias_conteo:
            categorias_conteo[cat] += 1
        else:
            categorias_conteo[cat] = 1

    contexto = {
        'total_servicios': len(servicios),
        'categorias_conteo': categorias_conteo,
    }

    return render(request, 'nosotros.html', contexto)


# ==============================================================================
# 5. PÁGINA DE CONTACTO Y MESA DE AYUDA
# ==============================================================================
def contacto(request):
    """
    Vista de contacto y soporte técnico directo.
    Recibe consultas y muestra confirmación sin necesidad de base de datos.
    """
    mensaje_enviado = False
    nombre_contacto = ""

    if request.method == 'POST':
        # Simulación de recepción de mensaje del cliente
        nombre_contacto = request.POST.get('nombre', '').strip()
        mensaje_enviado = True

    contexto = {
        'mensaje_enviado': mensaje_enviado,
        'nombre_contacto': nombre_contacto,
    }

    return render(request, 'contacto.html', contexto)
