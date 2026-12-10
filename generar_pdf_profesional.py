import os

output_html = "unidad 4 yaml/4.1 Yaml_L22070012_LeonelDiaz.html"

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>4.1 RP: Archivos YAML — Leonel Díaz</title>
<style>
  @page {
    size: A4 portrait;
    margin: 12mm 14mm 12mm 14mm;
  }
  * {
    box-sizing: border-box;
  }
  body {
    font-family: 'Segoe UI', Arial, Helvetica, sans-serif;
    line-height: 1.5;
    color: #1e293b;
    background: #f8fafc;
    margin: 0;
    padding: 20px;
    font-size: 13.5px;
  }
  .page-container {
    max-width: 820px;
    margin: 0 auto;
    background: #ffffff;
    padding: 35px 45px;
    border-radius: 10px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.06);
    border: 1px solid #cbd5e1;
  }

  /* ENCABEZADO INSTITUCIONAL */
  .header-card {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 24px;
    border: 2px solid #0284c7;
    border-radius: 6px;
    overflow: hidden;
  }
  .header-card td {
    padding: 8px 12px;
    border: 1px solid #cbd5e1;
    font-size: 13px;
  }
  .header-main-title {
    background: #0284c7;
    color: #ffffff;
    font-weight: 700;
    text-align: center;
    font-size: 16px;
    letter-spacing: 0.5px;
    padding: 10px !important;
  }
  .badge-tag {
    background: #e0f2fe;
    color: #0369a1;
    padding: 2px 8px;
    border-radius: 4px;
    font-weight: 600;
    font-size: 12px;
  }

  /* SECCIONES PRINCIPALES */
  h2.sec-title {
    color: #0284c7;
    font-size: 16px;
    border-bottom: 2px solid #0284c7;
    padding-bottom: 4px;
    margin-top: 28px;
    margin-bottom: 14px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  p, li {
    font-size: 13.5px;
    text-align: justify;
    color: #334155;
  }

  /* TARJETAS DE PASOS INDIVIDUALES CON PROTECCIÓN DE SALTO DE PÁGINA */
  .step-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 16px 20px;
    margin-bottom: 22px;
    page-break-inside: avoid;
    break-inside: avoid;
    box-shadow: 0 2px 8px rgba(0,0,0,0.03);
  }
  .step-header {
    display: flex;
    align-items: center;
    margin-bottom: 10px;
  }
  .step-num {
    background: #0284c7;
    color: #ffffff;
    font-weight: bold;
    font-size: 13px;
    padding: 4px 10px;
    border-radius: 4px;
    margin-right: 12px;
  }
  .step-title {
    font-weight: 700;
    font-size: 14.5px;
    color: #0f172a;
  }
  .step-desc {
    margin: 8px 0 14px 0;
    color: #475569;
    font-size: 13px;
  }

  /* CONTENEDOR DE IMAGEN CENTRADA Y CORREGIDA */
  .img-container {
    text-align: center;
    margin-top: 12px;
  }
  .img-container img {
    max-width: 95%;
    width: auto;
    height: auto;
    max-height: 380px;
    border-radius: 6px;
    border: 1px solid #0284c7;
    box-shadow: 0 4px 14px rgba(0,0,0,0.12);
    display: inline-block;
  }

  /* BLOQUES DE CAMPOS DE RP */
  .rp-box {
    background: #f0f9ff;
    border-left: 4px solid #0284c7;
    padding: 14px 18px;
    margin-bottom: 18px;
    border-radius: 0 6px 6px 0;
    page-break-inside: avoid;
    break-inside: avoid;
  }
  .rp-box h4 {
    margin: 0 0 8px 0;
    color: #0369a1;
    font-size: 14px;
    text-transform: uppercase;
  }

  code {
    background: #f1f5f9;
    color: #0369a1;
    padding: 2px 6px;
    border-radius: 4px;
    font-family: 'Consolas', monospace;
    font-size: 12.5px;
  }

  @media print {
    body { background: #ffffff; padding: 0; }
    .page-container { box-shadow: none; border: none; padding: 0; max-width: 100%; }
    .step-card { page-break-inside: avoid; break-inside: avoid; }
    .rp-box { page-break-inside: avoid; break-inside: avoid; }
  }
</style>
</head>
<body>

<div class="page-container">

  <!-- ── ENCABEZADO OFICIAL DE LA PRÁCTICA ── -->
  <table class="header-card">
    <tr>
      <td colspan="2" class="header-main-title">REPORTE DE PRÁCTICA (RP) — TEMA 4.1 ARCHIVOS YAML</td>
    </tr>
    <tr>
      <td><strong>Institución:</strong> Instituto Tecnológico de Huetamo (TecNM)</td>
      <td><strong>Materia:</strong> Desarrollo de Aplicaciones Móviles</td>
    </tr>
    <tr>
      <td><strong>Carrera:</strong> Ing. en Sistemas Computacionales</td>
      <td><strong>Docente:</strong> Edgar Ramírez Viveros</td>
    </tr>
    <tr>
      <td><strong>Alumno:</strong> Leonel Díaz</td>
      <td><strong>N° Control:</strong> <span class="badge-tag">L22070012</span></td>
    </tr>
    <tr>
      <td><strong>Proyecto:</strong> SCADA Master 4.0 (Industrial Control)</td>
      <td><strong>Fecha:</strong> 25 de Noviembre de 2026</td>
    </tr>
  </table>

  <!-- ── 1. DESCRIPCIÓN TÉCNICA GENERAL ── -->
  <h2 class="sec-title">1. Descripción Técnica General</h2>
  <p>
    El archivo <code>YAML</code> (<em>YAML Ain't Markup Language</em>) es el formato estándar de serialización de datos legible por humanos utilizado en el ecosistema de <strong>Flutter y Dart</strong> para la gestión de metadatos, la declaración de versión, la inclusión de paquetes de desarrollo (dependencias de pub.dev) y la configuración de recursos estáticos (<em>assets</em>).
  </p>
  <p>
    Su estructura se basa en <strong>pares clave-valor</strong> organizados con estricta indentación por espacios. En el proyecto <strong>SCADA Master 4.0</strong>, los archivos YAML controlan la arquitectura del cliente de escritorio y móvil, conectando la lógica de control en tiempo real (MQTT/TCP Sockets), la persistencia en la nube (Firebase Firestore y Auth) y el renderizado de gráficos industriales.
  </p>

  <!-- ── 2. DESCRIPCIÓN PASO A PASO CON IMÁGENES CENTRADAS ── -->
  <h2 class="sec-title">2. Descripción Paso a Paso de la Configuración YAML</h2>

  <!-- PASO 1 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 1</span>
      <span class="step-title">Metadatos y Configuración Inicial (pubspec.yaml)</span>
    </div>
    <div class="step-desc">
      En la sección inicial del archivo <code>pubspec.yaml</code> se establece el nombre del paquete (<code>name</code>), la descripción oficial del sistema SCADA industrial, la restricción de publicación (<code>publish_to: 'none'</code>), la versión semántica (<code>version: 1.0.5+8</code>) y el rango compatible del SDK de Dart.
    </div>
    <div class="img-container">
      <img src="paso_01_encabezado_y_metadatos.png" alt="Paso 1: Metadatos en pubspec.yaml">
    </div>
  </div>

  <!-- PASO 2 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 2</span>
      <span class="step-title">Dependencias Núcleo y Gestión de Estado (pubspec.yaml)</span>
    </div>
    <div class="step-desc">
      Se declaran las librerías base de Flutter, incluyendo <code>provider</code> para la gestión del estado reactivo global del sistema SCADA, <code>shared_preferences</code> para almacenamiento local de sesión, <code>intl</code> para formateo de tiempos y <code>go_router</code> para navegación declarativa.
    </div>
    <div class="img-container">
      <img src="paso_02_dependencias_core.png" alt="Paso 2: Dependencias Core">
    </div>
  </div>

  <!-- PASO 3 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 3</span>
      <span class="step-title">Protocolos de Comunicación IoT y Hardware (pubspec.yaml)</span>
    </div>
    <div class="step-desc">
      Configuración de los paquetes para comunicación industrial: <code>mqtt_client</code> y <code>web_socket_channel</code> para conectar las placas físicas (ESP32) de las maquetas en tiempo real, <code>connectivity_plus</code> para diagnóstico de red y <code>window_manager</code> para soporte de escritorio.
    </div>
    <div class="img-container">
      <img src="paso_03_dependencias_hardware_mqtt.png" alt="Paso 3: IoT y Hardware">
    </div>
  </div>

  <!-- PASO 4 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 4</span>
      <span class="step-title">Integración con Servicios Firebase Cloud (pubspec.yaml)</span>
    </div>
    <div class="step-desc">
      Inclusión de los SDKs oficiales de Firebase: <code>cloud_firestore</code> para base de datos NoSQL y auditoría de eventos en vivo, y <code>firebase_auth</code> para autenticación segura de usuarios.
    </div>
    <div class="img-container">
      <img src="paso_04_dependencias_firebase.png" alt="Paso 4: Servicios Firebase">
    </div>
  </div>

  <!-- PASO 5 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 5</span>
      <span class="step-title">Visualización de Datos, Gráficos e Reportes PDF/Excel (pubspec.yaml)</span>
    </div>
    <div class="step-desc">
      Inclusión de medidores e indicadores gráficos de presión/latencia (<code>fl_chart</code>, <code>syncfusion_flutter_gauges</code>) y generadores de reportes impresos en PDF (<code>pdf</code>, <code>printing</code>) y hojas de cálculo Excel (<code>syncfusion_flutter_xlsio</code>).
    </div>
    <div class="img-container">
      <img src="paso_05_dependencias_ui_y_pdf.png" alt="Paso 5: Gráficos y PDF">
    </div>
  </div>

  <!-- PASO 6 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 6</span>
      <span class="step-title">Dependencias de Desarrollo y Linter (pubspec.yaml)</span>
    </div>
    <div class="step-desc">
      Declaración de bibliotecas exclusivas para el entorno de desarrollo como <code>flutter_lints</code> para mantenimiento de código estándar y generadores automáticos de iconos de aplicación.
    </div>
    <div class="img-container">
      <img src="paso_06_dev_dependencies_y_lints.png" alt="Paso 6: Dev Dependencies">
    </div>
  </div>

  <!-- PASO 7 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 7</span>
      <span class="step-title">Declaración de Recursos y Assets (pubspec.yaml)</span>
    </div>
    <div class="step-desc">
      Configuración de la carpeta <code>assets/</code> para la carga automática de imágenes, logotipos y recursos multimedia en la interfaz del usuario.
    </div>
    <div class="img-container">
      <img src="paso_07_configuracion_assets_flutter.png" alt="Paso 7: Assets Flutter">
    </div>
  </div>

  <!-- PASO 8 -->
  <div class="step-card">
    <div class="step-header">
      <span class="step-num">PASO 8</span>
      <span class="step-title">Configuración del Analizador Estático (analysis_options.yaml)</span>
    </div>
    <div class="step-desc">
      Documentación de las reglas estáticas del analizador de sintaxis para garantizar la calidad y limpieza del código en el proyecto.
    </div>
    <div class="img-container">
      <img src="paso_08_analisis_estatico_yaml.png" alt="Paso 8: Analizador Estático">
    </div>
  </div>

  <!-- ── 3. CAMPOS OBLIGATORIOS DEL REPORTE DE PRÁCTICA ── -->
  <h2 class="sec-title">3. Campos del Reporte de Práctica (RP)</h2>

  <div class="rp-box">
    <h4>CONCLUSIONES</h4>
    <p>
      El archivo <code>pubspec.yaml</code> representa el núcleo administrativo y de configuración en aplicaciones Flutter. Su correcto diseño asegura que todas las dependencias necesarias para la operación física de los módulos SCADA (Sockets TCP, MQTT, Firebase y Reportes PDF) estén vinculadas sin conflictos. Se demostró que mantener una estructura limpia y ordenada en YAML previene errores de compilación y facilita la escalabilidad de software industrial.
    </p>
  </div>

  <div class="rp-box">
    <h4>OBSERVACIONES</h4>
    <ul>
      <li><strong>Indentación Estricta:</strong> Los archivos YAML no admiten tabuladores. Se debe utilizar sangría de 2 espacios por nivel.</li>
      <li><strong>Mapeo de Assets:</strong> Declarar la ruta de carpetas raíz (<code>assets/</code>) agiliza la inclusión de imágenes sin necesidad de especificar cada archivo por separado.</li>
      <li><strong>Verificación de Lints:</strong> La integración de <code>analysis_options.yaml</code> advierte tempranamente sobre errores comunes de tipo o sintaxis.</li>
    </ul>
  </div>

  <div class="rp-box">
    <h4>ANEXOS</h4>
    <ul>
      <li><strong>Repositorio GitHub del Proyecto:</strong> <code>https://github.com/LEONEL01295/scada-master</code></li>
      <li><strong>Portal Oficial de Descargas:</strong> <code>https://maqueta-de-industrial.web.app</code></li>
      <li><strong>Documentación Oficial de Flutter pubspec:</strong> <code>https://docs.flutter.dev/tools/pubspec</code></li>
    </ul>
  </div>

</div>

</body>
</html>
"""

with open(output_html, "w", encoding="utf-8") as f:
    f.write(html_content)

print("¡Creado HTML profesional con protección de saltos de página e imágenes sin deformación!")
