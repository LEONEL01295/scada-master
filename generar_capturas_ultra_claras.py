import os
import io
from PIL import Image, ImageDraw, ImageFont
from pygments import highlight
from pygments.lexers import YamlLexer
from pygments.formatters import ImageFormatter

output_dir = "unidad 4 yaml"
os.makedirs(output_dir, exist_ok=True)

snippets = {
    "paso_01_encabezado_y_metadatos.png": {
        "title": "PASO 1: METADATOS Y CONFIGURACIÓN INICIAL (pubspec.yaml)",
        "code": """# -----------------------------------------------------------------
# METADATOS PRINCIPALES Y COMPATIBILIDAD DEL SDK DART/FLUTTER
# -----------------------------------------------------------------
name: analytics_dashboard
description: Sistema SCADA Master 4.0 - Hitech Ingenium (Industrial Control)
publish_to: 'none'

version: 1.0.5+8

environment:
  sdk: '>=3.3.0 <4.0.0' """
    },
    "paso_02_dependencias_core.png": {
        "title": "PASO 2: DEPENDENCIAS NÚCLEO Y GESTIÓN DE ESTADO (pubspec.yaml)",
        "code": """# -----------------------------------------------------------------
# ARQUITECTURA BASE Y ESTADO REACTIVO
# -----------------------------------------------------------------
dependencies:
  flutter:
    sdk: flutter

  provider: ^6.1.5+1            # Gestión de estado reactivo global
  shared_preferences: ^2.5.5     # Persistencia local de credenciales
  intl: ^0.20.2                  # Formato de fechas y horas de auditoría
  http: ^1.6.0                  # Cliente HTTP REST
  go_router: ^17.2.3             # Enrutamiento declarativo de pantallas """
    },
    "paso_03_dependencias_hardware_mqtt.png": {
        "title": "PASO 3: PROTOCOLOS IOT Y CONTROL DE HARDWARE (pubspec.yaml)",
        "code": """# -----------------------------------------------------------------
# COMUNICACIÓN INDUSTRIAL Y PROTOCOLOS EN TIEMPO REAL
# -----------------------------------------------------------------
  mqtt_client: ^10.11.11         # Protocolo MQTT para placas de control
  web_socket_channel: ^3.0.3     # Canales de sockets TCP en tiempo real
  connectivity_plus: ^7.1.1     # Diagnóstico del estado de la red WiFi
  window_manager: ^0.5.1         # Gestión de ventana en Windows Desktop
  webview_windows: ^0.4.0        # Renderizado de componentes web """
    },
    "paso_04_dependencias_firebase.png": {
        "title": "PASO 4: INTEGRACIÓN CON SERVICIOS FIREBASE CLOUD (pubspec.yaml)",
        "code": """# -----------------------------------------------------------------
# SERVICIOS EN LA NUBE FIREBASE CLOUD
# -----------------------------------------------------------------
  firebase_core: ^4.0.0          # Inicialización y núcleo de Firebase
  cloud_firestore: ^6.5.0        # Base de datos NoSQL y auditoría en vivo
  firebase_auth: ^6.5.2          # Autenticación y seguridad de usuarios
  google_sign_in: 6.2.1          # Autenticación federada con cuenta Google """
    },
    "paso_05_dependencias_ui_y_pdf.png": {
        "title": "PASO 5: VISUALIZACIÓN GRÁFICA Y REPORTES PDF/EXCEL (pubspec.yaml)",
        "code": """# -----------------------------------------------------------------
# COMPONENTES VISUALES Y GENERACIÓN DE DOCUMENTOS
# -----------------------------------------------------------------
  fl_chart: ^0.68.0              # Gráficas de tendencia y telemetría
  syncfusion_flutter_gauges: ^33.2.4 # Medidores analógicos de presión
  syncfusion_flutter_xlsio: ^33.2.12# Exportación de reportes a Excel
  pdf: ^3.10.8                  # Generación de documentos PDF
  printing: ^5.11.1              # Exportación e impresión directa
  google_fonts: ^8.1.0          # Tipografía personalizada Material 3 """
    },
    "paso_06_dev_dependencies_y_lints.png": {
        "title": "PASO 6: DEPENDENCIAS DE DESARROLLO Y LINTER (pubspec.yaml)",
        "code": """# -----------------------------------------------------------------
# HERRAMIENTAS DE ANÁLISIS SINTÁCTICO Y DESARROLLO
# -----------------------------------------------------------------
dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^4.0.0          # Reglas estáticas de código limpio
  flutter_launcher_icons: ^0.13.1# Generación del icono de la aplicación

flutter_launcher_icons:
  android: true
  ios: false
  image_path: "assets/logo.png" """
    },
    "paso_07_configuracion_assets_flutter.png": {
        "title": "PASO 7: DECLARACIÓN DE RECURSOS Y FUENTES (pubspec.yaml)",
        "code": """# -----------------------------------------------------------------
# RECURSOS Y ASSETS DE LA APLICACIÓN FLUTTER
# -----------------------------------------------------------------
flutter:
  uses-material-design: true

  assets:
    - assets/                    # Carpeta contenedora de imágenes y logos """
    },
    "paso_08_analisis_estatico_yaml.png": {
        "title": "PASO 8: REGLAS DEL ANALIZADOR ESTÁTICO (analysis_options.yaml)",
        "code": """# -----------------------------------------------------------------
# CONFIGURACIÓN DEL ANALIZADOR ESTÁTICO DART/YAML (analysis_options.yaml)
# -----------------------------------------------------------------
include: package:flutter_lints/flutter.yaml

linter:
  rules:
    avoid_print: false           # Permitir impresiones de consola
    prefer_single_quotes: true   # Estandarizar comillas simples """
    }
}

# Usar ImageFormatter con fuente Consolas de mayor tamaño para máxima claridad
formatter = ImageFormatter(
    font_name="Consolas",
    font_size=20,
    line_numbers=True,
    style="monokai",
    line_pad=8,
)

for filename, info in snippets.items():
    raw_img_bytes = highlight(info["code"], YamlLexer(), formatter)
    code_img = Image.open(io.BytesIO(raw_img_bytes))

    # Crear marco elegante con encabezado y bordes nítidos
    header_height = 52
    padding = 24
    total_w = max(code_img.width + padding * 2, 920)
    total_h = code_img.height + header_height + padding * 2

    # Fondo oscuro de alta definición (Slate 900)
    final_img = Image.new("RGB", (total_w, total_h), (15, 23, 42))
    draw = ImageDraw.Draw(final_img)

    # Header bar superior estilo VS Code
    draw.rectangle([0, 0, total_w, header_height], fill=(30, 41, 59))
    draw.line([0, header_height, total_w, header_height], fill=(56, 189, 248), width=3)

    # Círculos estilo ventana macOS/VS Code
    draw.ellipse([16, 18, 28, 30], fill=(239, 68, 68))
    draw.ellipse([34, 18, 46, 30], fill=(245, 158, 11))
    draw.ellipse([52, 18, 64, 30], fill=(34, 197, 94))

    # Título en header
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except:
        font = ImageFont.load_default()

    draw.text((80, 16), info["title"], fill=(255, 255, 255), font=font)

    # Pegar fragmento de código centrado
    offset_x = (total_w - code_img.width) // 2
    offset_y = header_height + padding
    final_img.paste(code_img, (offset_x, offset_y))

    # Borde exterior cian de alta definición
    draw.rectangle([0, 0, total_w - 1, total_h - 1], outline=(56, 189, 248), width=2)

    filepath = os.path.join(output_dir, filename)
    final_img.save(filepath, quality=100)
    print(f"Captura ultra nítida generada: {filepath}")

print("¡Todas las capturas ultra nítidas en HD fueron generadas!")
