import os

output_dir = "unidad 4 yaml"
os.makedirs(output_dir, exist_ok=True)

html_file = os.path.join(output_dir, "4.1_Yaml_22070012_LEONELDIAZCAMPUZANO.html")

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Reporte de Práctica 4.1 Archivos YAML - Leonel Diaz Campuzano</title>
<style>
  @page {
    size: letter portrait;
    margin: 15mm 18mm 15mm 18mm;
  }
  * {
    box-sizing: border-box;
  }
  body {
    font-family: Arial, Helvetica, sans-serif;
    color: #000000;
    line-height: 1.45;
    font-size: 11pt;
    margin: 0;
    padding: 0;
  }

  .running-header {
    text-align: center;
    font-weight: bold;
    font-size: 11pt;
    margin-bottom: 16px;
    padding-bottom: 8px;
    border-bottom: 1.5px solid #000000;
    line-height: 1.3;
  }

  .meta-info {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 16px;
    font-size: 10.5pt;
  }
  .meta-info td {
    padding: 3px 0;
    vertical-align: top;
  }

  .section-heading {
    font-size: 12pt;
    font-weight: bold;
    margin-top: 14px;
    margin-bottom: 8px;
    color: #000000;
  }

  .subtitle {
    font-size: 11pt;
    font-weight: bold;
    margin-bottom: 12px;
  }

  .step-box {
    margin-bottom: 20px;
    page-break-inside: avoid;
    break-inside: avoid;
  }

  .step-title {
    font-weight: bold;
    font-size: 11pt;
    margin-bottom: 4px;
    color: #000000;
  }

  .step-desc {
    text-align: justify;
    font-size: 10.5pt;
    margin-bottom: 10px;
    color: #111111;
  }

  .img-container {
    text-align: center;
    margin: 8px 0 14px 0;
  }

  .img-container img {
    max-width: 92%;
    height: auto;
    border: 1px solid #222222;
    border-radius: 4px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.15);
    display: inline-block;
  }

  .rp-section {
    margin-top: 22px;
    margin-bottom: 16px;
    page-break-inside: avoid;
    break-inside: avoid;
  }

  .rp-title {
    font-weight: bold;
    font-size: 11.5pt;
    margin-bottom: 6px;
    color: #000000;
  }

  .rp-text {
    text-align: justify;
    font-size: 10.5pt;
    margin-bottom: 10px;
  }

  @media print {
    body { background: #ffffff; }
    .step-box { page-break-inside: avoid; break-inside: avoid; }
    .rp-section { page-break-inside: avoid; break-inside: avoid; }
  }
</style>
</head>
<body>

  <!-- ENCABEZADO RECURRENTE DEL REPORTE -->
  <div class="running-header">
    REPORTE DE PRÁCTICA<br>
    INSTITUTO TECNOLÓGICO SUPERIOR DE HUETAMO<br>
    INGENIERÍA EN SISTEMAS COMPUTACIONALES
  </div>

  <!-- METADATOS DE IDENTIFICACIÓN DE LA PRÁCTICA -->
  <table class="meta-info">
    <tr>
      <td style="width: 60%;"><strong>Nombre del alumno:</strong> Leonel Diaz Campuzano</td>
      <td style="width: 40%;"><strong>No. de control:</strong> 22070012</td>
    </tr>
    <tr>
      <td><strong>Práctica No.:</strong> 4.1</td>
      <td><strong>Fecha de realización:</strong> 25-11-2026</td>
    </tr>
    <tr>
      <td colspan="2"><strong>Asignatura:</strong> Desarrollo de Aplicaciones Móviles (Docente: Edgar Ramírez Viveros)</td>
    </tr>
  </table>

  <div class="section-heading">Resultados</div>
  <div class="subtitle">Práctica de Configuración de Archivos YAML en Flutter (SCADA Master 4.0)</div>

  <!-- PASO 1 -->
  <div class="step-box">
    <div class="step-title">Paso 1. Configuración de Metadatos y Entorno SDK en pubspec.yaml</div>
    <div class="step-desc">
      En este primer paso se configuraron los metadatos principales del proyecto SCADA Master 4.0 en el archivo <code>pubspec.yaml</code>. Se estableció el nombre del paquete como <code>analytics_dashboard</code>, se agregó la descripción oficial del sistema de control industrial, se bloqueó la publicación pública con <code>publish_to: 'none'</code> y se definió la versión semántica <code>1.0.5+8</code> junto con las restricciones de compatibilidad del SDK de Dart (<code>>=3.3.0 &lt;4.0.0</code>).
    </div>
    <div class="img-container">
      <img src="paso_01_encabezado_y_metadatos.png" alt="Paso 1 Metadatos y SDK">
    </div>
  </div>

  <!-- PASO 2 -->
  <div class="step-box">
    <div class="step-title">Paso 2. Inclusión de Dependencias Núcleo y Gestión de Estado</div>
    <div class="step-desc">
      A continuación, dentro del bloque <code>dependencies:</code>, se añadieron los paquetes esenciales del framework Flutter. Se incluyó <code>provider</code> para la gestión del estado reactivo global en toda la aplicación, <code>shared_preferences</code> para guardar el inicio de sesión automático de forma persistente, <code>intl</code> para formatear las fechas de auditoría y <code>go_router</code> para el enrutamiento declarativo de pantallas.
    </div>
    <div class="img-container">
      <img src="paso_02_dependencias_core.png" alt="Paso 2 Dependencias Core">
    </div>
  </div>

  <!-- PASO 3 -->
  <div class="step-box">
    <div class="step-title">Paso 3. Configuración de Protocolos IoT y Control de Hardware</div>
    <div class="step-desc">
      Para lograr la comunicación en tiempo real con las maquetas físicas del laboratorio (Neumático, Robot 3 Ejes, Maquinados y Prensado), se configuraron los paquetes de red <code>mqtt_client</code> y <code>web_socket_channel</code>. También se integró <code>connectivity_plus</code> para diagnosticar el estado de la conexión WiFi y <code>window_manager</code> para el soporte de la aplicación en escritorio Windows.
    </div>
    <div class="img-container">
      <img src="paso_03_dependencias_hardware_mqtt.png" alt="Paso 3 IoT y Hardware">
    </div>
  </div>

  <!-- PASO 4 -->
  <div class="step-box">
    <div class="step-title">Paso 4. Integración de Servicios Cloud con Firebase</div>
    <div class="step-desc">
      Seguidamente, se incorporaron las librerías oficiales de Firebase para la sincronización remota de datos. Se agregó <code>firebase_core</code> para la inicialización del servicio, <code>cloud_firestore</code> para almacenar la base de datos NoSQL y el historial de eventos en vivo, así como <code>firebase_auth</code> y <code>google_sign_in</code> para gestionar el acceso seguro de usuarios.
    </div>
    <div class="img-container">
      <img src="paso_04_dependencias_firebase.png" alt="Paso 4 Firebase Cloud">
    </div>
  </div>

  <!-- PASO 5 -->
  <div class="step-box">
    <div class="step-title">Paso 5. Visualización Gráfica y Exportación de Reportes PDF/Excel</div>
    <div class="step-desc">
      En este paso se configuraron los componentes de interfaz gráfica avanzada. Se añadió <code>fl_chart</code> y <code>syncfusion_flutter_gauges</code> para mostrar gráficas de tendencia y medidores analógicos de presión. Para la generación de reportes industriales se integraron <code>pdf</code>, <code>printing</code> y <code>syncfusion_flutter_xlsio</code>.
    </div>
    <div class="img-container">
      <img src="paso_05_dependencias_ui_y_pdf.png" alt="Paso 5 UI y PDF">
    </div>
  </div>

  <!-- PASO 6 -->
  <div class="step-box">
    <div class="step-title">Paso 6. Herramientas de Desarrollo y Linter en dev_dependencies</div>
    <div class="step-desc">
      En la sección <code>dev_dependencies:</code> se declararon las bibliotecas necesarias durante el desarrollo. Se incluyó <code>flutter_test</code> para pruebas unitarias, <code>flutter_lints</code> para validar las reglas estáticas de código limpio y <code>flutter_launcher_icons</code> para la generación automática del logotipo oficial de la aplicación.
    </div>
    <div class="img-container">
      <img src="paso_06_dev_dependencies_y_lints.png" alt="Paso 6 Dev Dependencies">
    </div>
  </div>

  <!-- PASO 7 -->
  <div class="step-box">
    <div class="step-title">Paso 7. Declaración de Recursos e Imágenes en el Bloque Flutter</div>
    <div class="step-desc">
      En la parte final del archivo <code>pubspec.yaml</code>, dentro de la sección <code>flutter:</code>, se activó la opción <code>uses-material-design: true</code> y se especificó la ruta de la carpeta contenedora <code>assets/</code> para incluir automáticamente todas las imágenes, gráficos y logos del proyecto.
    </div>
    <div class="img-container">
      <img src="paso_07_configuracion_assets_flutter.png" alt="Paso 7 Assets Flutter">
    </div>
  </div>

  <!-- PASO 8 -->
  <div class="step-box">
    <div class="step-title">Paso 8. Configuración del Analizador Estático en analysis_options.yaml</div>
    <div class="step-desc">
      Por último, se configuró el archivo <code>analysis_options.yaml</code> para definir las reglas de análisis estático del código Dart y la estructura sintáctica en YAML. Se habilitaron las reglas de <code>flutter_lints</code> asegurando un código limpio, estandarizado y libre de advertencias al compilar.
    </div>
    <div class="img-container">
      <img src="paso_08_analisis_estatico_yaml.png" alt="Paso 8 Analizador Estático">
    </div>
  </div>

  <!-- CAMPOS OBLIGATORIOS RP -->
  <div class="rp-section">
    <div class="rp-title">Conclusiones</div>
    <div class="rp-text">
      Para terminar, en esta práctica quedó completamente claro que los archivos YAML (como <code>pubspec.yaml</code> y <code>analysis_options.yaml</code>) constituyen el pilar central de configuración en proyectos desarrollados con Flutter. Se comprendió que mantener una indentación estricta por espacios es fundamental para prevenir errores sintácticos al compilar, y que la correcta administración de dependencias de hardware (MQTT, Sockets TCP) y nube (Firebase Firestore) permite construir aplicaciones industriales robustas, escalables y multiplataforma.
    </div>
  </div>

  <div class="rp-section">
    <div class="rp-title">Observaciones</div>
    <div class="rp-text">
      También se observó que la herramienta <code>flutter pub get</code> valida automáticamente las restricciones de versión especificadas en el archivo YAML, informando inmediatamente si existe algún conflicto entre paquetes. Asimismo, la inclusión de <code>analysis_options.yaml</code> ayuda a detectar malas prácticas de programación desde la etapa de desarrollo, ahorrando tiempo durante las pruebas de integración con el hardware real.
    </div>
  </div>

  <div class="rp-section">
    <div class="rp-title">Anexos</div>
    <div class="rp-text">
      • Repositorio GitHub del Proyecto SCADA Master: <code>https://github.com/LEONEL01295/scada-master</code><br>
      • Portal Web Oficial de Descargas: <code>https://maqueta-de-industrial.web.app</code><br>
      • Documentación Oficial de YAML en Flutter: <code>https://docs.flutter.dev/tools/pubspec</code>
    </div>
  </div>

</body>
</html>
"""

with open(html_file, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Creado archivo HTML idéntico al PDF de referencia:", html_file)
