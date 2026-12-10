import os
import re
from PIL import Image, ImageDraw, ImageFont

output_dir = "unidad 4 yaml"
os.makedirs(output_dir, exist_ok=True)

snippets = {
    "paso_01_encabezado_y_metadatos.png": {
        "title": "PASO 1: METADATOS Y CONFIGURACIÓN INICIAL (pubspec.yaml)",
        "lines": [
            ("# -----------------------------------------------------------------", "comment"),
            ("# METADATOS PRINCIPALES Y COMPATIBILIDAD DEL SDK DART / FLUTTER", "comment"),
            ("# -----------------------------------------------------------------", "comment"),
            ("name:", "key"), (" analytics_dashboard", "string"),
            ("description:", "key"), (" Sistema SCADA Master 4.0 - Hitech Ingenium (Industrial Control)", "string"),
            ("publish_to:", "key"), (" 'none'", "string"),
            ("", "plain"),
            ("version:", "key"), (" 1.0.5+8", "value"),
            ("", "plain"),
            ("environment:", "key"), ("", "plain"),
            ("  sdk:", "key"), (" '>=3.3.0 <4.0.0'", "string"),
        ]
    },
    "paso_02_dependencias_core.png": {
        "title": "PASO 2: DEPENDENCIAS NÚCLEO Y GESTIÓN DE ESTADO (pubspec.yaml)",
        "lines": [
            ("# -----------------------------------------------------------------", "comment"),
            ("# ARQUITECTURA BASE Y ESTADO REACTIVO DE LA APLICACIÓN", "comment"),
            ("# -----------------------------------------------------------------", "comment"),
            ("dependencies:", "key"), ("", "plain"),
            ("  flutter:", "key"), ("", "plain"),
            ("    sdk:", "key"), (" flutter", "string"),
            ("", "plain"),
            ("  provider:", "key"), (" ^6.1.5+1", "value"), ("            # Gestión de estado reactivo global", "comment"),
            ("  shared_preferences:", "key"), (" ^2.5.5", "value"), ("     # Persistencia local de credenciales", "comment"),
            ("  intl:", "key"), (" ^0.20.2", "value"), ("                  # Formato de fechas y horas de auditoría", "comment"),
            ("  http:", "key"), (" ^1.6.0", "value"), ("                  # Cliente HTTP REST para API", "comment"),
            ("  go_router:", "key"), (" ^17.2.3", "value"), ("             # Enrutamiento declarativo de pantallas", "comment"),
        ]
    },
    "paso_03_dependencias_hardware_mqtt.png": {
        "title": "PASO 3: PROTOCOLOS IOT Y CONTROL DE HARDWARE (pubspec.yaml)",
        "code_block": [
            "# -----------------------------------------------------------------",
            "# COMUNICACIÓN INDUSTRIAL Y PROTOCOLOS EN TIEMPO REAL",
            "# -----------------------------------------------------------------",
            "  mqtt_client: ^10.11.11         # Protocolo MQTT para placas de control",
            "  web_socket_channel: ^3.0.3     # Canales de sockets TCP en tiempo real",
            "  connectivity_plus: ^7.1.1     # Diagnóstico del estado de la red WiFi",
            "  window_manager: ^0.5.1         # Gestión de ventana en Windows Desktop",
            "  webview_windows: ^0.4.0        # Renderizado de componentes web"
        ]
    },
    "paso_04_dependencias_firebase.png": {
        "title": "PASO 4: INTEGRACIÓN CON SERVICIOS FIREBASE CLOUD (pubspec.yaml)",
        "code_block": [
            "# -----------------------------------------------------------------",
            "# SERVICIOS EN LA NUBE FIREBASE CLOUD",
            "# -----------------------------------------------------------------",
            "  firebase_core: ^4.0.0          # Inicialización y núcleo de Firebase",
            "  cloud_firestore: ^6.5.0        # Base de datos NoSQL y auditoría en vivo",
            "  firebase_auth: ^6.5.2          # Autenticación y seguridad de usuarios",
            "  google_sign_in: 6.2.1          # Autenticación federada con cuenta Google"
        ]
    },
    "paso_05_dependencias_ui_y_pdf.png": {
        "title": "PASO 5: VISUALIZACIÓN GRÁFICA Y REPORTES PDF/EXCEL (pubspec.yaml)",
        "code_block": [
            "# -----------------------------------------------------------------",
            "# COMPONENTES VISUALES Y GENERACIÓN DE DOCUMENTOS",
            "# -----------------------------------------------------------------",
            "  fl_chart: ^0.68.0              # Gráficas de tendencia y telemetría",
            "  syncfusion_flutter_gauges: ^33.2.4 # Medidores analógicos de presión",
            "  syncfusion_flutter_xlsio: ^33.2.12# Exportación de reportes a Excel",
            "  pdf: ^3.10.8                  # Generación de documentos PDF",
            "  printing: ^5.11.1              # Exportación e impresión directa",
            "  google_fonts: ^8.1.0          # Tipografía personalizada Material 3"
        ]
    },
    "paso_06_dev_dependencies_y_lints.png": {
        "title": "PASO 6: DEPENDENCIAS DE DESARROLLO Y LINTER (pubspec.yaml)",
        "code_block": [
            "# -----------------------------------------------------------------",
            "# HERRAMIENTAS DE ANÁLISIS SINTÁCTICO Y DESARROLLO",
            "# -----------------------------------------------------------------",
            "dev_dependencies:",
            "  flutter_test:",
            "    sdk: flutter",
            "  flutter_lints: ^4.0.0          # Reglas estáticas de código limpio",
            "  flutter_launcher_icons: ^0.13.1# Generación del icono de la aplicación",
            "",
            "flutter_launcher_icons:",
            "  android: true",
            "  ios: false",
            "  image_path: \"assets/logo.png\""
        ]
    },
    "paso_07_configuracion_assets_flutter.png": {
        "title": "PASO 7: DECLARACIÓN DE RECURSOS Y FUENTES (pubspec.yaml)",
        "code_block": [
            "# -----------------------------------------------------------------",
            "# RECURSOS Y ASSETS DE LA APLICACIÓN FLUTTER",
            "# -----------------------------------------------------------------",
            "flutter:",
            "  uses-material-design: true",
            "",
            "  assets:",
            "    - assets/                    # Carpeta contenedora de imágenes y logos"
        ]
    },
    "paso_08_analisis_estatico_yaml.png": {
        "title": "PASO 8: REGLAS DEL ANALIZADOR ESTÁTICO (analysis_options.yaml)",
        "code_block": [
            "# -----------------------------------------------------------------",
            "# CONFIGURACIÓN DEL ANALIZADOR ESTÁTICO (analysis_options.yaml)",
            "# -----------------------------------------------------------------",
            "include: package:flutter_lints/flutter.yaml",
            "",
            "linter:",
            "  rules:",
            "    avoid_print: false           # Permitir impresiones de consola",
            "    prefer_single_quotes: true   # Estandarizar comillas simples"
        ]
    }
}

# Cargar fuentes monoespaciadas
try:
    font = ImageFont.truetype("consolas.ttf", 16)
    font_bold = ImageFont.truetype("consolab.ttf", 16)
except:
    try:
        font = ImageFont.truetype("arial.ttf", 16)
        font_bold = font
    except:
        font = ImageFont.load_default()
        font_bold = font

COLOR_BG = (15, 23, 42)        # Slate 900
COLOR_HEADER = (30, 41, 59)    # Slate 800
COLOR_BORDER = (2, 132, 199)    # Cyan
COLOR_LINENUM = (100, 116, 139) # Slate 500
COLOR_COMMENT = (107, 114, 128) # Grey
COLOR_KEY = (56, 189, 248)      # Light Blue
COLOR_VAL = (168, 85, 247)      # Purple
COLOR_STRING = (52, 211, 153)   # Green
COLOR_TEXT = (226, 232, 240)    # White/Light

def draw_yaml_line(draw, text, x, y):
    if text.strip().startswith('#'):
        draw.text((x, y), text, fill=COLOR_COMMENT, font=font)
        return

    # Separar comentario final si existe
    comment_part = ""
    if ' #' in text:
        idx = text.find(' #')
        comment_part = text[idx:]
        text = text[:idx]

    # Palabras clave y valores en YAML
    if ':' in text:
        parts = text.split(':', 1)
        key_part = parts[0] + ':'
        val_part = parts[1]

        draw.text((x, y), key_part, fill=COLOR_KEY, font=font_bold)

        # Calcular ancho de la clave
        try:
            bbox = font_bold.getbbox(key_part)
            key_w = bbox[2] - bbox[0]
        except:
            key_w = len(key_part) * 10

        if '^' in val_part or '~' in val_part or re.search(r'\d', val_part):
            draw.text((x + key_w, y), val_part, fill=COLOR_VAL, font=font)
        else:
            draw.text((x + key_w, y), val_part, fill=COLOR_STRING, font=font)

        if comment_part:
            try:
                bbox_val = font.getbbox(val_part)
                val_w = bbox_val[2] - bbox_val[0]
            except:
                val_w = len(val_part) * 10
            draw.text((x + key_w + val_w, y), comment_part, fill=COLOR_COMMENT, font=font)
    else:
        draw.text((x, y), text, fill=COLOR_TEXT, font=font)

for filename, info in snippets.items():
    if "code_block" in info:
        lines = info["code_block"]
    else:
        lines = []

    header_h = 44
    line_h = 26
    pad_x = 24
    pad_y = 16

    num_lines = len(lines)
    code_area_h = num_lines * line_h + pad_y * 2

    # Calcular ancho de lienzo
    max_line_len = max(len(l) for l in lines) if lines else 60
    total_w = max(max_line_len * 10 + 120, 850)
    total_h = header_h + code_area_h

    img = Image.new("RGB", (total_w, total_h), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # Dibujar Header
    draw.rectangle([0, 0, total_w, header_h], fill=COLOR_HEADER)
    draw.line([0, header_h, total_w, header_h], fill=COLOR_BORDER, width=2)

    # Círculos IDE
    draw.ellipse([14, 15, 24, 25], fill=(239, 68, 68))
    draw.ellipse([30, 15, 40, 25], fill=(245, 158, 11))
    draw.ellipse([46, 15, 56, 25], fill=(34, 197, 94))

    # Título en Header
    draw.text((70, 13), info["title"], fill=(241, 245, 249), font=font_bold)

    # Dibujar área de código limpia línea por línea con espaciado uniforme de 26px
    curr_y = header_h + pad_y
    for i, line_text in enumerate(lines, 1):
        # Número de línea
        num_str = f"{i:2d} | "
        draw.text((pad_x, curr_y), num_str, fill=COLOR_LINENUM, font=font)

        # Código
        draw_yaml_line(draw, line_text, pad_x + 45, curr_y)

        curr_y += line_h

    # Borde exterior cian
    draw.rectangle([0, 0, total_w - 1, total_h - 1], outline=COLOR_BORDER, width=1)

    filepath = os.path.join(output_dir, filename)
    img.save(filepath, quality=100)
    print(f"Captura nítida perfecta generada: {filepath}")

print("¡Todas las capturas se generaron sin superposición!")
