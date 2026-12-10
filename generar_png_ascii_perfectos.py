import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PIL import Image, ImageDraw, ImageFont

output_dir = "unidad 4 yaml"
os.makedirs(output_dir, exist_ok=True)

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

try:
    font_code = ImageFont.truetype("consolas.ttf", 15)
    font_bold = ImageFont.truetype("consolab.ttf", 15)
    font_title = ImageFont.truetype("arial.ttf", 13)
except:
    font_code = ImageFont.load_default()
    font_bold = font_code
    font_title = font_code

COLOR_BG = (15, 23, 42)         # Slate 900
COLOR_HEADER = (30, 41, 59)     # Slate 800
COLOR_BORDER = (2, 132, 199)     # Cyan
COLOR_LINENUM = (100, 116, 139)  # Slate 500
COLOR_COMMENT = (107, 114, 128)  # Grey
COLOR_KEY = (56, 189, 248)       # Cyan Light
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

        draw.text((start_x, start_y), key_str, fill=COLOR_KEY, font=font_bold)

        try:
            key_w = font_bold.getbbox(key_str)[2]
        except:
            key_w = len(key_str) * 9

        draw.text((start_x + key_w, start_y), val_str, fill=COLOR_VAL, font=font_code)

        if comment_part:
            try:
                val_w = font_code.getbbox(val_str)[2]
            except:
                val_w = len(val_str) * 9
            draw.text((start_x + key_w + val_w, start_y), comment_part, fill=COLOR_COMMENT, font=font_code)
    else:
        draw.text((start_x, start_y), main_part, fill=COLOR_TEXT, font=font_code)

for filename, info in snippets.items():
    raw_lines = info["lines"]

    header_h = 42
    line_h = 28
    pad_x = 20
    pad_y = 16

    num_lines = len(raw_lines)
    code_height = num_lines * line_h + pad_y * 2

    max_len = max(len(l) for l in raw_lines) if raw_lines else 60
    total_w = max(max_len * 9.5 + 100, 850)
    total_w = int(total_w)
    total_h = header_h + code_height

    img = Image.new("RGB", (total_w, total_h), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # Header bar
    draw.rectangle([0, 0, total_w, header_h], fill=COLOR_HEADER)
    draw.line([0, header_h, total_w, header_h], fill=COLOR_BORDER, width=2)

    # Botones IDE
    draw.ellipse([14, 14, 24, 24], fill=(239, 68, 68))
    draw.ellipse([30, 14, 40, 24], fill=(245, 158, 11))
    draw.ellipse([46, 14, 56, 24], fill=(34, 197, 94))

    # Título en Header
    draw.text((70, 12), info["title"], fill=(241, 245, 249), font=font_title)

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
    print(f"Generada imagen ASCII limpia sin glifos rotos: {filepath}")

# Re-generar documento Word (.docx)
doc = docx.Document()

sections = doc.sections
for section in sections:
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

style_normal = doc.styles['Normal']
font = style_normal.font
font.name = 'Arial'
font.size = Pt(10.5)
font.color.rgb = RGBColor(0, 0, 0)

p_header = doc.add_paragraph()
p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_header.paragraph_format.space_after = Pt(14)

r_h1 = p_header.add_run("REPORTE DE PRÁCTICA\n")
r_h1.bold = True
r_h1.font.size = Pt(11)

r_h2 = p_header.add_run("INSTITUTO TECNOLÓGICO SUPERIOR DE HUETAMO\n")
r_h2.bold = True
r_h2.font.size = Pt(11)

r_h3 = p_header.add_run("INGENIERÍA EN SISTEMAS COMPUTACIONALES")
r_h3.bold = True
r_h3.font.size = Pt(11)

p_meta1 = doc.add_paragraph()
p_meta1.paragraph_format.space_after = Pt(4)
r_m1 = p_meta1.add_run("Nombre del alumno: ")
r_m1.bold = True
p_meta1.add_run("Leonel Diaz Campuzano               ")
r_m2 = p_meta1.add_run("No. de control: ")
r_m2.bold = True
p_meta1.add_run("22070012")

p_meta2 = doc.add_paragraph()
p_meta2.paragraph_format.space_after = Pt(4)
r_m3 = p_meta2.add_run("Práctica No.: ")
r_m3.bold = True
p_meta2.add_run("4.1                                         ")
r_m4 = p_meta2.add_run("Fecha de realización: ")
r_m4.bold = True
p_meta2.add_run("25-11-2026")

p_meta3 = doc.add_paragraph()
p_meta3.paragraph_format.space_after = Pt(14)
r_m5 = p_meta3.add_run("Asignatura: ")
r_m5.bold = True
p_meta3.add_run("Desarrollo de Aplicaciones Móviles (Docente: Edgar Ramírez Viveros)")

p_res = doc.add_paragraph()
p_res.paragraph_format.space_after = Pt(4)
r_res = p_res.add_run("Resultados")
r_res.bold = True
r_res.font.size = Pt(12)

p_sub = doc.add_paragraph()
p_sub.paragraph_format.space_after = Pt(14)
r_sub = p_sub.add_run("Práctica de Configuración de Archivos YAML en Flutter (SCADA Master 4.0)")
r_sub.bold = True
r_sub.font.size = Pt(11)

pasos = [
    {
        "title": "Paso 1. Configuración de Metadatos y Entorno SDK en pubspec.yaml",
        "desc": "En este primer paso se configuraron los metadatos principales del proyecto SCADA Master 4.0 en el archivo pubspec.yaml. Se estableció el nombre del paquete como analytics_dashboard, se agregó la descripción oficial del sistema de control industrial, se bloqueó la publicación pública con publish_to: 'none' y se definió la versión semántica 1.0.5+8 junto con las restricciones de compatibilidad del SDK de Dart (>=3.3.0 <4.0.0).",
        "img": "paso_01_encabezado_y_metadatos.png"
    },
    {
        "title": "Paso 2. Inclusión de Dependencias Núcleo y Gestión de Estado",
        "desc": "A continuación, dentro del bloque dependencies:, se añadieron los paquetes esenciales del framework Flutter. Se incluyó provider para la gestión del estado reactivo global en toda la aplicación, shared_preferences para guardar el inicio de sesión automático de forma persistente, intl para formatear las fechas de auditoría y go_router para el enrutamiento declarativo de pantallas.",
        "img": "paso_02_dependencias_core.png"
    },
    {
        "title": "Paso 3. Configuración de Protocolos IoT y Control de Hardware",
        "desc": "Para lograr la comunicación en tiempo real con las maquetas físicas del laboratorio (Neumático, Robot 3 Ejes, Maquinados y Prensado), se configuraron los paquetes de red mqtt_client y web_socket_channel. También se integró connectivity_plus para diagnosticar el estado de la conexión WiFi y window_manager para el soporte de la aplicación en escritorio Windows.",
        "img": "paso_03_dependencias_hardware_mqtt.png"
    },
    {
        "title": "Paso 4. Integración de Servicios Cloud con Firebase",
        "desc": "Seguidamente, se incorporaron las librerías oficiales de Firebase para la sincronización remota de datos. Se agregó firebase_core para la inicialización del servicio, cloud_firestore para almacenar la base de datos NoSQL y el historial de eventos en vivo, así como firebase_auth y google_sign_in para gestionar el acceso seguro de usuarios.",
        "img": "paso_04_dependencias_firebase.png"
    },
    {
        "title": "Paso 5. Visualización Gráfica y Exportación de Reportes PDF/Excel",
        "desc": "En este paso se configuraron los componentes de interfaz gráfica avanzada. Se añadió fl_chart y syncfusion_flutter_gauges para mostrar gráficas de tendencia y medidores analógicos de presión. Para la generación de reportes industriales se integraron pdf, printing y syncfusion_flutter_xlsio.",
        "img": "paso_05_dependencias_ui_y_pdf.png"
    },
    {
        "title": "Paso 6. Herramientas de Desarrollo y Linter en dev_dependencies",
        "desc": "En la sección dev_dependencies: se declararon las bibliotecas necesarias durante el desarrollo. Se incluyó flutter_test para pruebas unitarias, flutter_lints para validar las reglas estáticas de código limpio y flutter_launcher_icons para la generación automática del logotipo oficial de la aplicación.",
        "img": "paso_06_dev_dependencies_y_lints.png"
    },
    {
        "title": "Paso 7. Declaración de Recursos e Imágenes en el Bloque Flutter",
        "desc": "En la parte final del archivo pubspec.yaml, dentro de la sección flutter:, se activó la opción uses-material-design: true y se especificó la ruta de la carpeta contenedora assets/ para incluir automáticamente todas las imágenes, gráficos y logos del proyecto.",
        "img": "paso_07_configuracion_assets_flutter.png"
    },
    {
        "title": "Paso 8. Configuración del Analizador Estático en analysis_options.yaml",
        "desc": "Por último, se configuró el archivo analysis_options.yaml para definir las reglas de análisis estático del código Dart y la estructura sintáctica en YAML. Se habilitaron las reglas de flutter_lints asegurando un código limpio, estandarizado y libre de advertencias al compilar.",
        "img": "paso_08_analisis_estatico_yaml.png"
    }
]

for paso in pasos:
    p_step_title = doc.add_paragraph()
    p_step_title.paragraph_format.space_before = Pt(8)
    p_step_title.paragraph_format.space_after = Pt(3)
    r_st = p_step_title.add_run(paso["title"])
    r_st.bold = True
    r_st.font.size = Pt(11)

    p_step_desc = doc.add_paragraph()
    p_step_desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_step_desc.paragraph_format.space_after = Pt(8)
    p_step_desc.add_run(paso["desc"])

    img_path = os.path.join(output_dir, paso["img"])
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_after = Pt(14)
        p_img.add_run().add_picture(img_path, width=Inches(5.8))

p_c_title = doc.add_paragraph()
p_c_title.paragraph_format.space_before = Pt(14)
p_c_title.paragraph_format.space_after = Pt(4)
r_ct = p_c_title.add_run("Conclusiones")
r_ct.bold = True
r_ct.font.size = Pt(11.5)

p_c_text = doc.add_paragraph()
p_c_text.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_c_text.paragraph_format.space_after = Pt(12)
p_c_text.add_run("Para terminar, en esta práctica quedó completamente claro que los archivos YAML (como pubspec.yaml y analysis_options.yaml) constituyen el pilar central de configuración en proyectos desarrollados con Flutter. Se comprendió que mantener una indentación estricta por espacios es fundamental para prevenir errores sintácticos al compilar, y que la correcta administración de dependencias de hardware (MQTT, Sockets TCP) y nube (Firebase Firestore) permite construir aplicaciones industriales robustas, escalables y multiplataforma.")

p_o_title = doc.add_paragraph()
p_o_title.paragraph_format.space_after = Pt(4)
r_ot = p_o_title.add_run("Observaciones")
r_ot.bold = True
r_ot.font.size = Pt(11.5)

p_o_text = doc.add_paragraph()
p_o_text.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p_o_text.paragraph_format.space_after = Pt(12)
p_o_text.add_run("También se observó que la herramienta flutter pub get valida automáticamente las restricciones de versión especificadas en el archivo YAML, informando inmediatamente si existe algún conflicto entre paquetes. Asimismo, la inclusión de analysis_options.yaml ayuda a detectar malas prácticas de programación desde la etapa de desarrollo, ahorrando tiempo durante las pruebas de integración con el hardware real.")

p_a_title = doc.add_paragraph()
p_a_title.paragraph_format.space_after = Pt(4)
r_at = p_a_title.add_run("Anexos")
r_at.bold = True
r_at.font.size = Pt(11.5)

p_a_text = doc.add_paragraph()
p_a_text.paragraph_format.space_after = Pt(12)
p_a_text.add_run("• Repositorio GitHub del Proyecto SCADA Master: https://github.com/LEONEL01295/scada-master\n• Portal Web Oficial de Descargas: https://maqueta-de-industrial.web.app\n• Documentación Oficial de YAML en Flutter: https://docs.flutter.dev/tools/pubspec")

docx_path = os.path.join(output_dir, "4.1_Yaml_22070012_LEONELDIAZCAMPUZANO.docx")
doc.save(docx_path)
print(f"Creado documento Word (.docx) con imágenes 100% nítidas: {docx_path}")
