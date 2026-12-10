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
        "title": "Paso 1: Metadatos y Configuración Inicial (pubspec.yaml)",
        "code": """# ---------------------------------------------------------
# METADATOS DEL PROYECTO SCADA MASTER
# ---------------------------------------------------------
name: analytics_dashboard
description: Sistema SCADA 4.0 - Hitech Ingenium (Industrial Control)
publish_to: 'none'

version: 1.0.5+8

environment:
  sdk: '>=3.3.0 <4.0.0'"""
    },
    "paso_02_dependencias_core.png": {
        "title": "Paso 2: Dependencias Núcleo y Gestión de Estado (pubspec.yaml)",
        "code": """# ---------------------------------------------------------
# DEPENDENCIAS CORE Y ESTADO
# ---------------------------------------------------------
dependencies:
  flutter:
    sdk: flutter

  provider: ^6.1.5+1            # Gestión de estado reactivo global
  shared_preferences: ^2.5.5     # Persistencia local de sesión
  intl: ^0.20.2                  # Formato de fechas y horas de auditoría
  http: ^1.6.0                  # Cliente HTTP REST
  go_router: ^17.2.3             # Enrutamiento declarativo de pantallas"""
    },
    "paso_03_dependencias_hardware_mqtt.png": {
        "title": "Paso 3: Protocolos de Comunicación IoT y Hardware (pubspec.yaml)",
        "code": """# ---------------------------------------------------------
# COMUNICACIÓN IOT Y CONTROL DE HARDWARE
# ---------------------------------------------------------
  mqtt_client: ^10.11.11         # Protocolo MQTT para placas de control
  web_socket_channel: ^3.0.3     # Canales de comunicación en tiempo real
  connectivity_plus: ^7.1.1     # Diagnóstico de estado de red
  window_manager: ^0.5.1         # Configuración de ventana de escritorio
  webview_windows: ^0.4.0        # Renderizado de componentes web"""
    },
    "paso_04_dependencias_firebase.png": {
        "title": "Paso 4: Integración con Servicios Firebase Cloud (pubspec.yaml)",
        "code": """# ---------------------------------------------------------
# SERVICIOS DE NUBE FIREBASE
# ---------------------------------------------------------
  firebase_core: ^4.0.0          # Núcleo de sincronización Firebase
  cloud_firestore: ^6.5.0        # Base de datos NoSQL en tiempo real
  firebase_auth: ^6.5.2          # Autenticación y seguridad de usuarios
  google_sign_in: 6.2.1          # Autenticación federada con Google"""
    },
    "paso_05_dependencias_ui_y_pdf.png": {
        "title": "Paso 5: Visualización de Datos, Gráficos e Reportes PDF/Excel (pubspec.yaml)",
        "code": """# ---------------------------------------------------------
# INTERFAZ GRÁFICA Y GENERACIÓN DE REPORTES
# ---------------------------------------------------------
  fl_chart: ^0.68.0              # Gráficas industriales de tendencia
  syncfusion_flutter_gauges: ^33.2.4 # Medidores analógicos de presión/latencia
  syncfusion_flutter_xlsio: ^33.2.12# Generación de reportes Excel
  pdf: ^3.10.8                  # Generación de documentos PDF
  printing: ^5.11.1              # Exportación e impresión de reportes
  google_fonts: ^8.1.0          # Tipografía personalizada Material 3"""
    },
    "paso_06_dev_dependencies_y_lints.png": {
        "title": "Paso 6: Dependencias de Desarrollo y Linter (pubspec.yaml)",
        "code": """# ---------------------------------------------------------
# HERRAMIENTAS DE DESARROLLO Y ANÁLISIS SINTÁCTICO
# ---------------------------------------------------------
dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^4.0.0          # Reglas estáticas de código limpio
  flutter_launcher_icons: ^0.13.1# Generación de iconos de aplicación

flutter_launcher_icons:
  android: true
  ios: false
  image_path: "assets/logo.png" """
    },
    "paso_07_configuracion_assets_flutter.png": {
        "title": "Paso 7: Declaración de Recursos y Fuentes (pubspec.yaml)",
        "code": """# ---------------------------------------------------------
# CONFIGURACIÓN DE RECURSOS DEL PROYECTO
# ---------------------------------------------------------
flutter:
  uses-material-design: true

  assets:
    - assets/                    # Carpeta de imágenes, logos y gráficos"""
    },
    "paso_08_analisis_estatico_yaml.png": {
        "title": "Paso 8: Configuración del Analizador Estático (analysis_options.yaml)",
        "code": """# ---------------------------------------------------------
# ANÁLISIS ESTRÍCTO DE CÓDIGO Y LINTER (analysis_options.yaml)
# ---------------------------------------------------------
include: package:flutter_lints/flutter.yaml

linter:
  rules:
    avoid_print: false           # Permitir logs de depuración
    prefer_single_quotes: true   # Estandarizar uso de comillas simples"""
    }
}

formatter = ImageFormatter(
    font_name="DejaVu Sans Mono",
    font_size=16,
    line_numbers=True,
    style="monokai",
    line_pad=6,
)

for filename, info in snippets.items():
    raw_img_bytes = highlight(info["code"], YamlLexer(), formatter)
    code_img = Image.open(io.BytesIO(raw_img_bytes))

    # Crear marco contenedor con título
    header_height = 44
    padding = 20
    total_w = max(code_img.width + padding * 2, 750)
    total_h = code_img.height + header_height + padding * 2

    final_img = Image.new("RGB", (total_w, total_h), (20, 26, 38))
    draw = ImageDraw.Draw(final_img)

    # Header bar
    draw.rectangle([0, 0, total_w, header_height], fill=(30, 41, 59))
    draw.line([0, header_height, total_w, header_height], fill=(56, 189, 248), width=2)

    # Título en header
    try:
        font = ImageFont.truetype("arial.ttf", 15)
    except:
        font = ImageFont.load_default()

    draw.text((16, 12), info["title"], fill=(255, 255, 255), font=font)

    # Pegar código centrado
    offset_x = (total_w - code_img.width) // 2
    offset_y = header_height + padding
    final_img.paste(code_img, (offset_x, offset_y))

    # Borde final
    draw.rectangle([0, 0, total_w - 1, total_h - 1], outline=(56, 189, 248), width=1)

    filepath = os.path.join(output_dir, filename)
    final_img.save(filepath)
    print(f"Generada imagen: {filepath}")

print("¡Todas las capturas legibles y editadas fueron generadas con éxito!")
