# TechFix Soporte - Servicio Técnico Computacional
## Proyecto Django para Evaluación N.º 1 Back-End (INACAP)

---

## 1. EL SITIO

### Tema del Proyecto
**TechFix Soporte** es una plataforma web para un taller técnico especializado en computación, soporte informático, recuperación forense de datos y redes de telecomunicaciones. El sitio presenta el catálogo oficial de servicios, ofrece un simulador de presupuestos en tiempo real y permite a los clientes solicitar atención presencial, remota o de urgencia.

### Objetivo
El objetivo principal del proyecto es brindar una interfaz moderna, limpia y funcional para la gestión y visualización de servicios técnicos de computación, cumpliendo rigurosamente los lineamientos pedagógicos de la **Evaluación N.º 1 de Programación Back-End de INACAP**:
- Operación 100% basada en lectura de archivos de datos estructurados en formato **JSON** (`data/servicios.json`).
- **Sin uso de bases de datos relacionales** (sin modelos SQLite ni ORM para el almacenamiento del negocio).
- Implementación de lógica de programación en Python en el lado del servidor (variables, operaciones matemáticas, condicionales `if`, ciclos `for` y formateo de datos).
- Arquitectura limpia en Django con separación de responsabilidades: vistas, plantillas modulares (`base.html`), archivos estáticos y rutas vinculadas mediante `include()`.

### Público al que está Dirigido
- **Clientes particulares y estudiantes:** que necesitan mantención preventiva, cambio de pasta térmica, reparación de pantallas/teclados o reinstalación de sistemas operativos.
- **Profesionales y creadores de contenido:** que requieren armado de estaciones de trabajo (Workstations/PC Gamer) y optimización de rendimiento.
- **Pequeñas y medianas empresas (PYMEs):** que requieren soporte urgente para caídas de red, copias de seguridad en la nube (backups 3-2-1) o recuperación de datos en discos dañados.

### Páginas que Contiene el Sitio Web
El sitio cuenta con **5 páginas web completas** (superando el mínimo de 4 exigido por la pauta), todas extendiendo la plantilla principal `base.html` mediante `{% extends %}` y `{% block %}`, con un menú de navegación dinámico mediante `{% url %}`:

1. **Inicio (`/`):**
   - Presentación institucional del taller y garantías técnicas.
   - **Panel de Estadísticas Técnicas en Tiempo Real:** procesado con lógica de Python en `views.py` (total de servicios activos, contador de servicios urgentes, precio promedio y tarifa inicial más accesible).
   - Acceso rápido a las 4 categorías técnicas principales.
   - Muestra de servicios destacados con el ciclo `{% for %}`.

2. **Catálogo de Servicios Técnicos (`/servicios/`):**
   - Catálogo interactivo de 13 servicios técnicos cargados directamente desde el archivo `data/servicios.json`.
   - Sistema de filtros por categoría en tiempo real (Hardware, Software, Datos, Redes, Todos).
   - Banner de contingencia con contador de servicios con atención prioritaria urgente.
   - Tarjetas responsivas con badges dinámicos, tiempos de entrega y precios en pesos chilenos (CLP).
   - Modal interactivo para solicitar presupuestos técnicos.

3. **Cotizador Online de Presupuestos (`/cotizador/`):**
   - Calculadora de presupuestos técnicos que ejecuta operaciones matemáticas en Python en el servidor.
   - Selección de servicio, cantidad de equipos (1 a 20) y tipo de cliente/convenio.
   - **Lógica de cálculo implementada:**
     - Multiplicación: `Subtotal = Precio Unitario * Cantidad`.
     - Condiciones `if`: 10% de descuento por 2 equipos, 15% por 3 o más equipos, o 10% por convenio estudiante INACAP.
     - Cálculo de IVA chileno del 19%: `IVA = Subtotal Neto * 0.19`.
     - Cálculo de total general: `Total = Subtotal Neto + IVA`.
   - Visualización de desglose detallado en tabla con badges y mensajes condicionales.

4. **Nosotros y Laboratorio (`/nosotros/`):**
   - Historia y visión del laboratorio técnico.
   - **Métricas de distribución por especialidad:** calculadas mediante un ciclo `for` y un diccionario contador en Python (`categorias_conteo`).
   - Protocolo de atención técnica en 4 etapas (Recepción, Diagnóstico, Reparación y Pruebas de estrés).
   - Certificaciones del equipo (Cisco CCNA, CompTIA A+, IPC Micro-soldering).

5. **Mesa de Ayuda y Contacto (`/contacto/`):**
   - Formulario de contacto directo (procesado en `views.py` con retroalimentación en template).
   - Datos físicos del taller (dirección en Providencia, Santiago, teléfonos y horarios).
   - Indicador de estado del laboratorio ("En Operación").
   - Acceso directo a WhatsApp técnico.

---

## 2. CÓMO EJECUTARLO

Sigue estos pasos para poner en marcha el proyecto en cualquier computadora:

### Paso 1: Clonar o descargar el proyecto
Asegúrate de encontrarte en la carpeta principal del proyecto (donde está ubicado `manage.py`):
```bash
cd servicio_tecnico
```

### Paso 2: Crear el Entorno Virtual
Crea un entorno virtual aislado con Python:

- **En Windows (PowerShell o CMD):**
  ```powershell
  python -m venv venv
  ```
- **En Linux / macOS:**
  ```bash
  python3 -m venv venv
  ```

### Paso 3: Activar el Entorno Virtual
- **En Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
  *(Si PowerShell restringe scripts, ejecuta primero: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)*

- **En Windows (CMD):**
  ```cmd
  .\venv\Scripts\activate.bat
  ```

- **En Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```

### Paso 4: Instalar las Dependencias
Instala Django y el paquete externo `humanize` registrados en `requirements.txt`:
```bash
pip install -r requirements.txt
```

### Paso 5: Ejecutar el Servidor de Desarrollo
Inicia el servidor local de Django:
```bash
python manage.py runserver
```

### Paso 6: Abrir en el Navegador
Abre tu navegador web e ingresa a cualquiera de las siguientes direcciones:
- Portada de Inicio: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Catálogo de Servicios: [http://127.0.0.1:8000/servicios/](http://127.0.0.1:8000/servicios/)
- Cotizador Online: [http://127.0.0.1:8000/cotizador/](http://127.0.0.1:8000/cotizador/)
- Sobre Nosotros: [http://127.0.0.1:8000/nosotros/](http://127.0.0.1:8000/nosotros/)
- Contacto y Soporte: [http://127.0.0.1:8000/contacto/](http://127.0.0.1:8000/contacto/)

---

## 3. USO DE INTELIGENCIA ARTIFICIAL

Durante el desarrollo y adecuación del proyecto se utilizaron herramientas de asistencia con Inteligencia Artificial (**Antigravity** y **OpenCode**) para apoyar en la arquitectura, redacción de vistas y diseño de interfaz. A continuación se detalla la interacción realizada:

### Prompts Principales Utilizados

1. **Diagnóstico inicial y cumplimiento de pauta:**
   > *"Revisa toda la estructura del proyecto Django existente. Compara cada archivo contra los requisitos de la Evaluación N.º 1 de INACAP (sin base de datos, con JSON, vistas modulares, include, mínimo 4 páginas, lógica matemática, paquete externo y Bootstrap). No comiences desde cero ni borres funcionalidades existentes."*

2. **Estructuración modular de URLs:**
   > *"Configura urls.py en la aplicación 'api' y conéctalo en core/urls.py mediante include(). Actualiza base.html para que todos los enlaces del menú y pie de página utilicen la etiqueta {% url %} de Django."*

3. **Lógica de programación Python y paquete externo:**
   > *"Crea una vista interactiva de cotizador en api/views.py que tome los datos de data/servicios.json usando json.load(). Aplica cálculos reales en Python: multiplicación por cantidad, condiciones if para descuentos (por volumen y convenio estudiante) e IVA del 19%. Utiliza el paquete externo humanize para formatear los números a pesos chilenos."*

4. **Diseño de plantillas e interfaz visual:**
   > *"Diseña las plantillas faltantes (inicio.html, cotizador.html, nosotros.html, contacto.html) extendiendo base.html. Emplea Bootstrap 5 con la paleta de colores de TechFix, badges temáticos, mensajes condicionales y tablas limpias que una estudiante principiante pueda entender y explicar."*

### Propuestas Aceptadas
- **Incorporación de la biblioteca externa `humanize`:** Se aceptó su integración para dar formato legible a los números (`humanize.intcomma`), adaptándolo a la nomenclatura chilena de moneda (puntos de miles). Cumple con el requisito de paquete externo sin dependencias complejas ni requerimiento de conexión a internet.
- **Estructura con `include()`:** Se aceptó centralizar las rutas de la aplicación en `api/urls.py` e incluirlas en `core/urls.py`.
- **Página de Cotizador Técnico:** Se aceptó crear esta vista ya que reúne en un solo lugar todas las exigencias de lógica de programación (variables, operaciones aritméticas `*`, `/`, `+`, `-`, condicionales `if/elif/else`, ciclos `for` y formateo de datos).
- **Métricas calculadas en Inicio y Nosotros:** Se aceptó calcular métricas reales como el precio promedio del taller, el precio mínimo/máximo y la cantidad de servicios por categoría directamente desde el JSON.

### Propuestas Corregidas
- **Sustitución de enlaces fijos por etiquetas dinámicas:** Inicialmente el menú de navegación tenía enlaces con rutas fijas (`href="/"` o `href="/servicios/"`). Se corrigieron todos los enlaces en `base.html` y en las plantillas hijas para utilizar obligatoriamente `{% url 'nombre_ruta' %}`.
- **Formato de moneda chilena:** La propuesta inicial de `humanize` usaba comas para miles (`$25,000`). Se corrigió mediante manipulación de cadenas en Python (`.replace(',', '.')`) para que muestre el formato oficial chileno (`$25.000 CLP`).
- **Comentarios en plantillas HTML:** Se corrigieron comentarios tipo HTML que contenían etiquetas Django (`<!-- {% for %} -->`), los cuales causaban errores de sintaxis en el motor de plantillas, reemplazándolos por comentarios estándar sin etiquetas activas.

### Propuestas Descartadas
- **Uso de modelos Django / SQLite:** Se descartó cualquier sugerencia de crear tablas con `models.Model` o usar SQLite para almacenar los servicios, respetando estrictamente la regla obligatoria de la pauta de evaluación de no utilizar bases de datos.
- **Complejidad innecesaria con librerías pesadas:** Se descartaron librerías como Pandas, ReportLab o APIs externas en línea (ej. `requests` hacia servicios web externos) que pudieran fallar si el profesor evalúa el proyecto sin conexión a internet en los laboratorios de INACAP.
