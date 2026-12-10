import os
from PIL import Image, ImageDraw, ImageFont

output_dir = "unidad 4 yaml"
os.makedirs(output_dir, exist_ok=True)

# Cargar fuentes verdaderas Consolas de Windows
font_code = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 15)
font_bold = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 15)
font_title = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 14)

snippets = {
    "paso_01_encabezado_y_metadatos.png": {
        "title": "PASO 1: METADATOS Y CONFIGURACION INICIAL (pubspec.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# METADATOS PRINCIPALES Y COMPATIBILIDAD DEL SDK DART / FLUTTER",
            "# -----------------------------------------------------------------",
            "name: analytics_dashboard",
            "description: Sistema SCADA Master 4.0 - Hitech Ingenium (Industrial Control)",
            "publish_to: 'none'",
            "",
            "version: 1.0.5+8",
            "",
            "environment:",
            "  sdk: '>=3.3.0 <4.0.0'"
        ]
    },
    "paso_02_dependencias_core.png": {
        "title": "PASO 2: DEPENDENCIAS NUCLEO Y GESTION DE ESTADO (pubspec.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# ARQUITECTURA BASE Y ESTADO REACTIVO DE LA APLICACION",
            "# -----------------------------------------------------------------",
            "dependencies:",
            "  flutter:",
            "    sdk: flutter",
            "",
            "  provider: ^6.1.5+1            # Gestion de estado reactivo global",
            "  shared_preferences: ^2.5.5     # Persistencia local de credenciales",
            "  intl: ^0.20.2                  # Formato de fechas y horas de auditoria",
            "  http: ^1.6.0                  # Cliente HTTP REST para API",
            "  go_router: ^17.2.3             # Enrutamiento declarativo de pantallas"
        ]
    },
    "paso_03_dependencias_hardware_mqtt.png": {
        "title": "PASO 3: PROTOCOLOS IOT Y CONTROL DE HARDWARE (pubspec.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# COMUNICACION INDUSTRIAL Y PROTOCOLOS EN TIEMPO REAL",
            "# -----------------------------------------------------------------",
            "  mqtt_client: ^10.11.11         # Protocolo MQTT para placas de control",
            "  web_socket_channel: ^3.0.3     # Canales de sockets TCP en tiempo real",
            "  connectivity_plus: ^7.1.1     # Diagnostico del estado de la red WiFi",
            "  window_manager: ^0.5.1         # Gestion de ventana en Windows Desktop",
            "  webview_windows: ^0.4.0        # Renderizado de componentes web"
        ]
    },
    "paso_04_dependencias_firebase.png": {
        "title": "PASO 4: INTEGRACION CON SERVICIOS FIREBASE CLOUD (pubspec.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# SERVICIOS EN LA NUBE FIREBASE CLOUD",
            "# -----------------------------------------------------------------",
            "  firebase_core: ^4.0.0          # Inicializacion y nucleo de Firebase",
            "  cloud_firestore: ^6.5.0        # Base de datos NoSQL y auditoria en vivo",
            "  firebase_auth: ^6.5.2          # Autenticacion y seguridad de usuarios",
            "  google_sign_in: 6.2.1          # Autenticacion federada con cuenta Google"
        ]
    },
    "paso_05_dependencias_ui_y_pdf.png": {
        "title": "PASO 5: VISUALIZACION GRAFICA Y REPORTES PDF/EXCEL (pubspec.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# COMPONENTES VISUALES Y GENERACION DE DOCUMENTOS",
            "# -----------------------------------------------------------------",
            "  fl_chart: ^0.68.0              # Graficas de tendencia y telemetria",
            "  syncfusion_flutter_gauges: ^33.2.4 # Medidores analogicos de presion",
            "  syncfusion_flutter_xlsio: ^33.2.12# Exportacion de reportes a Excel",
            "  pdf: ^3.10.8                  # Generacion de documentos PDF",
            "  printing: ^5.11.1              # Exportacion e impresion directa",
            "  google_fonts: ^8.1.0          # Tipografia personalizada Material 3"
        ]
    },
    "paso_06_dev_dependencies_y_lints.png": {
        "title": "PASO 6: DEPENDENCIAS DE DESARROLLO Y LINTER (pubspec.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# HERRAMIENTAS DE ANALISIS SINTACTICO Y DESARROLLO",
            "# -----------------------------------------------------------------",
            "dev_dependencies:",
            "  flutter_test:",
            "    sdk: flutter",
            "  flutter_lints: ^4.0.0          # Reglas estaticas de codigo limpio",
            "  flutter_launcher_icons: ^0.13.1# Generacion del icono de la aplicacion",
            "",
            "flutter_launcher_icons:",
            "  android: true",
            "  ios: false",
            "  image_path: \"assets/logo.png\""
        ]
    },
    "paso_07_configuracion_assets_flutter.png": {
        "title": "PASO 7: DECLARACION DE RECURSOS Y FUENTES (pubspec.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# RECURSOS Y ASSETS DE LA APLICACION FLUTTER",
            "# -----------------------------------------------------------------",
            "flutter:",
            "  uses-material-design: true",
            "",
            "  assets:",
            "    - assets/                    # Carpeta contenedora de imagenes y logos"
        ]
    },
    "paso_08_analisis_estatico_yaml.png": {
        "title": "PASO 8: REGLAS DEL ANALIZADOR ESTATICO (analysis_options.yaml)",
        "lines": [
            "# -----------------------------------------------------------------",
            "# CONFIGURACION DEL ANALIZADOR ESTATICO (analysis_options.yaml)",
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

COLOR_BG = (15, 23, 42)         # Slate 900
COLOR_HEADER = (30, 41, 59)     # Slate 800
COLOR_BORDER = (2, 132, 199)     # Cyan
COLOR_LINENUM = (100, 116, 139)  # Slate 500
COLOR_COMMENT = (107, 114, 128)  # Grey
COLOR_KEY = (56, 189, 248)       # Light Blue
COLOR_VAL = (192, 132, 252)       # Purple
COLOR_TEXT = (248, 250, 252)     # White

def render_line(draw, text, start_x, start_y):
    s_line = text.rstrip()

    if s_line.lstrip().startswith('#'):
        draw.text((start_x, start_y), s_line, fill=COLOR_COMMENT, font=font_code)
        return

    comment_part = ""
    main_part = s_line
    if ' #' in s_line:
        idx = s_line.find(' #')
        comment_part = s_line[idx:]
        main_part = s_line[:idx]

    if ':' in main_part:
        parts = main_part.split(':', 1)
        key_str = parts[0] + ':'
        val_str = parts[1]

        # Dibujar clave en Negrita Cyan
        draw.text((start_x, start_y), key_str, fill=COLOR_KEY, font=font_bold)

        # Calcular posicion X usando TrueType getlength()
        key_w = font_bold.getlength(key_str)

        # Dibujar valor en Violeta
        draw.text((start_x + key_w, start_y), val_str, fill=COLOR_VAL, font=font_code)

        # Dibujar comentario si existe
        if comment_part:
            val_w = font_code.getlength(val_str)
            draw.text((start_x + key_w + val_w, start_y), comment_part, fill=COLOR_COMMENT, font=font_code)
    else:
        draw.text((start_x, start_y), main_part, fill=COLOR_TEXT, font=font_code)

for filename, info in snippets.items():
    raw_lines = info["lines"]

    header_h = 44
    line_h = 28  # Espaciado perfecto de 28px
    pad_x = 20
    pad_y = 18

    num_lines = len(raw_lines)
    code_height = num_lines * line_h + pad_y * 2

    max_len = max(len(l) for l in raw_lines) if raw_lines else 60
    total_w = max(max_len * 9 + 110, 880)
    total_h = header_h + code_height

    img = Image.new("RGB", (total_w, total_h), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # Dibujar Header
    draw.rectangle([0, 0, total_w, header_h], fill=COLOR_HEADER)
    draw.line([0, header_h, total_w, header_h], fill=COLOR_BORDER, width=2)

    # Botones IDE estilo macOS
    draw.ellipse([14, 15, 24, 25], fill=(239, 68, 68))
    draw.ellipse([30, 15, 40, 25], fill=(245, 158, 11))
    draw.ellipse([46, 15, 56, 25], fill=(34, 197, 94))

    # Título en Header
    draw.text((70, 13), info["title"], fill=(241, 245, 249), font=font_title)

    # Dibujar líneas de código
    y_cursor = header_h + pad_y
    for i, line_text in enumerate(raw_lines, 1):
        num_str = f"{i:2d} | "
        draw.text((pad_x, y_cursor), num_str, fill=COLOR_LINENUM, font=font_code)

        render_line(draw, line_text, pad_x + 45, y_cursor)

        y_cursor += line_h

    # Borde exterior cian
    draw.rectangle([0, 0, total_w - 1, total_h - 1], outline=COLOR_BORDER, width=1)

    filepath = os.path.join(output_dir, filename)
    img.save(filepath, quality=100)
    print(f"Generada captura definitiva perfecta: {filepath}")

print("¡Todas las capturas se generaron con la fuente Consolas oficial de Windows y cero errores de glifos!")
