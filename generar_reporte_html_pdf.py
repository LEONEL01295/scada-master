import os

output_md = "unidad 4 yaml/4.1 Yaml_L22070012_LeonelDiaz.md"
output_html = "unidad 4 yaml/4.1 Yaml_L22070012_LeonelDiaz.html"

md_content = """# REPORTE DE PRÁCTICA (RP)
## TEMA 4.1 ARCHIVOS YAML EN FLUTTER

---

### **DATOS DE IDENTIFICACIÓN**
* **Institución:** Instituto Tecnológico de Huetamo / TecNM
* **Carrera:** Ingeniería en Sistemas Computacionales
* **Materia:** Desarrollo de Aplicaciones Móviles
* **Docente:** Edgar Ramírez Viveros
* **Alumno:** Leonel Díaz
* **Número de Control:** L22070012
* **SubTema:** 4.1 Archivo YAML
* **Proyecto:** SCADA Master 4.0 (Hitech Ingenium)
* **Fecha de Entrega:** 25 de Noviembre de 2026

---

### **1. DESCRIPCIÓN TÉCNICA GENERAL**

El archivo **YAML** (*YAML Ain't Markup Language*) es el formato estándar de serialización de datos legible por humanos utilizado en el ecosistema de **Flutter** y **Dart** para gestionar la configuración global del proyecto, la versión de la aplicación, el rango de compatibilidad del SDK, la declaración de dependencias externas (paquetes de pub.dev) y la inclusión de recursos multimedia (*assets*, imágenes y fuentes).

A diferencia de XML o JSON, YAML utiliza **indentación por espacios** (sin caracteres de tabulación) para definir la estructura jerárquica de datos. En el desarrollo de la aplicación industrial **SCADA Master 4.0**, los archivos YAML principales son:
1. `pubspec.yaml`: Define los metadatos, paquetes de comunicación IoT (MQTT), servicios en la nube (Firebase Firestore y Auth), interfaz gráfica (FlChart, Syncfusion Gauges) y exportación de documentos (PDF y Excel).
2. `analysis_options.yaml`: Configura las reglas estáticas del linter para asegurar código limpio y libre de errores.

---

### **2. DESCRIPCIÓN PASO A PASO DE LA CONFIGURACIÓN YAML**

#### **Paso 1: Metadatos y Configuración Inicial (`pubspec.yaml`)**
En la sección inicial se establece el nombre del paquete (`name`), la descripción corta de la aplicación SCADA industrial, el bloqueo de publicación pública (`publish_to: 'none'`), el número de versión semántica (`version: 1.0.5+8`) y el rango de versión compatible del SDK de Dart.

<div align="center">
  <img src="paso_01_encabezado_y_metadatos.png" alt="Metadatos pubspec.yaml" width="700"/>
</div>

---

#### **Paso 2: Dependencias Núcleo y Gestión de Estado (`pubspec.yaml`)**
Se especifican las bibliotecas esenciales del framework Flutter. Se incluye `provider` para la gestión del estado reactivo global del sistema SCADA, `shared_preferences` para la persistencia local de credenciales e inicio de sesión automático, `intl` para formatear fechas de auditoría y `go_router` para la navegación declarativa.

<div align="center">
  <img src="paso_02_dependencias_core.png" alt="Dependencias Core" width="700"/>
</div>

---

#### **Paso 3: Protocolos de Comunicación IoT y Hardware (`pubspec.yaml`)**
Para conectar la aplicación en tiempo real con los microcontroladores físicos (ESP32/PLC de las maquetas de Neumático, Robot 3 Ejes, Maquinados y Prensado), se configuran los paquetes `mqtt_client` y `web_socket_channel`. Además, se integra `window_manager` para adaptar la interfaz a pantallas de escritorio en Windows.

<div align="center">
  <img src="paso_03_dependencias_hardware_mqtt.png" alt="Comunicación IoT" width="700"/>
</div>

---

#### **Paso 4: Integración con Servicios Firebase Cloud (`pubspec.yaml`)**
Se agregan los SDK oficiales de Firebase para la sincronización remota en la nube. `firebase_core` inicializa el servicio, `cloud_firestore` almacena la base de datos de usuarios y registros de auditoría en vivo, mientras que `firebase_auth` gestiona el acceso seguro.

<div align="center">
  <img src="paso_04_dependencias_firebase.png" alt="Firebase Cloud" width="700"/>
</div>

---

#### **Paso 5: Visualización de Datos, Gráficos e Reportes PDF/Excel (`pubspec.yaml`)**
Para monitorear el rendimiento industrial se configuran `fl_chart` y `syncfusion_flutter_gauges`, permitiendo renderizar medidores analógicos y gráficas de tendencia. Para la generación de reportes oficiales se incluyen los paquetes `pdf`, `printing` y `syncfusion_flutter_xlsio`.

<div align="center">
  <img src="paso_05_dependencias_ui_y_pdf.png" alt="Gráficos y PDF" width="700"/>
</div>

---

#### **Paso 6: Dependencias de Desarrollo y Linter (`pubspec.yaml`)**
En la sección `dev_dependencies` se declaran las herramientas utilizadas exclusivamente durante el proceso de desarrollo y pruebas, como `flutter_test`, `flutter_lints` para análisis de código limpio y `flutter_launcher_icons` para empaquetar el logo oficial del sistema.

<div align="center">
  <img src="paso_06_dev_dependencies_y_lints.png" alt="Dev Dependencies" width="700"/>
</div>

---

#### **Paso 7: Declaración de Recursos y Assets (`pubspec.yaml`)**
En la raíz del bloque `flutter:` se habilita Material Design (`uses-material-design: true`) y se declaran las rutas de archivos estáticos (imágenes, gráficos y logotipos) ubicados en la carpeta `assets/`.

<div align="center">
  <img src="paso_07_configuracion_assets_flutter.png" alt="Assets Flutter" width="700"/>
</div>

---

#### **Paso 8: Configuración del Analizador Estático (`analysis_options.yaml`)**
Se documenta el archivo `analysis_options.yaml` que incluye las reglas recomendadas de `flutter_lints` para hacer validación estática de sintaxis en Dart y YAML, evitando malas prácticas de programación.

<div align="center">
  <img src="paso_08_analisis_estatico_yaml.png" alt="Análisis Estático" width="700"/>
</div>

---

### **3. CAMPOS DEL REPORTE DE PRÁCTICA (RP)**

#### **CONCLUSIONES**
En la realización de esta práctica se analizó a fondo la estructura y utilidad de los archivos YAML dentro del ecosistema de desarrollo móvil con Flutter. Se concluye que el archivo `pubspec.yaml` es el pilar de configuración del proyecto, actuando como el registro central que orquesta las dependencias de hardware (MQTT, Sockets TCP), los servicios en la nube (Firebase Firestore y Auth) y los componentes visuales de la interfaz de usuario. La correcta declaración de versiones y la jerarquía mediante indentación resulta indispensable para garantizar que el proyecto compile de forma limpia y estable en múltiples plataformas (Android y Windows).

#### **OBSERVACIONES**
1. **Sensibilidad a la Indentación:** Durante la edición de archivos YAML es crítico utilizar exactamente 2 espacios para cada nivel jerárquico. El uso inadvertido de tabuladores provoca errores sintácticos inmediatos al compilar con Flutter.
2. **Compatibilidad de Paquetes:** Al actualizar dependencias en el bloque `dependencies:`, es necesario verificar las restricciones de compatibilidad del SDK de Dart (`environment: sdk`), evitando conflictos entre librerías.
3. **Optimización de Assets:** Declarar la carpeta contenedora `assets/` permite incluir automáticamente todos los recursos de imágenes del sistema SCADA sin necesidad de listar cada archivo individualmente.

#### **ANEXOS**
* **Repositorio del Proyecto SCADA Master:** `https://github.com/LEONEL01295/scada-master`
* **Portal de Descargas Oficial:** `https://maqueta-de-industrial.web.app`
* **Documentación Oficial de Flutter (pubspec):** `https://docs.flutter.dev/tools/pubspec`
* **Especificación Oficial de YAML 1.2:** `https://yaml.org/spec/1.2.2/`
"""

with open(output_md, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"Creado archivo Markdown: {output_md}")

# Generar HTML elegante para impresión en PDF en formato centrado e impoluto
html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>4.1 RP Archivos YAML - Leonel Diaz</title>
<style>
  body {{
    font-family: 'Segoe UI', Arial, sans-serif;
    line-height: 1.6;
    color: #1e293b;
    background: #f8fafc;
    margin: 0;
    padding: 40px 20px;
  }}
  .container {{
    max-width: 850px;
    margin: 0 auto;
    background: #ffffff;
    padding: 45px 55px;
    border-radius: 12px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.08);
    border: 1px solid #e2e8f0;
  }}
  .header-table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 25px;
    border: 2px solid #0284c7;
  }}
  .header-table td {{
    padding: 10px 14px;
    border: 1px solid #cbd5e1;
    font-size: 14px;
  }}
  .header-title {{
    background: #0284c7;
    color: #ffffff;
    font-weight: bold;
    text-align: center;
    font-size: 18px;
    padding: 12px !important;
  }}
  h1, h2, h3, h4 {{
    color: #0f172a;
    font-weight: 700;
  }}
  h2 {{
    border-bottom: 2px solid #0284c7;
    padding-bottom: 6px;
    margin-top: 35px;
    color: #0369a1;
  }}
  h4 {{
    margin-top: 25px;
    margin-bottom: 10px;
    color: #0f172a;
  }}
  p, li {{
    font-size: 14.5px;
    text-align: justify;
  }}
  .img-box {{
    text-align: center;
    margin: 20px 0 30px 0;
  }}
  .img-box img {{
    max-width: 100%;
    height: auto;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    border: 1px solid #0284c7;
  }}
  .box-info {{
    background: #f0f9ff;
    border-left: 4px solid #0284c7;
    padding: 14px 18px;
    margin: 20px 0;
    border-radius: 0 6px 6px 0;
  }}
  code {{
    background: #f1f5f9;
    padding: 2px 6px;
    border-radius: 4px;
    font-family: 'Consolas', monospace;
    font-size: 13.5px;
    color: #0369a1;
  }}
  @media print {{
    body {{ background: #ffffff; padding: 0; }}
    .container {{ box-shadow: none; border: none; padding: 0; max-width: 100%; }}
    .img-box img {{ max-width: 95%; }}
  }}
</style>
</head>
<body>

<div class="container">

  <table class="header-table">
    <tr>
      <td colspan="2" class="header-title">REPORTE DE PRÁCTICA (RP) — TEMA 4.1 ARCHIVOS YAML</td>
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
      <td><strong>N° Control:</strong> L22070012</td>
    </tr>
    <tr>
      <td><strong>Proyecto:</strong> SCADA Master 4.0 (Industrial Control)</td>
      <td><strong>Fecha:</strong> 25 de Noviembre de 2026</td>
    </tr>
  </table>

  <h2>1. DESCRIPCIÓN TÉCNICA GENERAL</h2>
  <p>
    El archivo <code>YAML</code> (<em>YAML Ain't Markup Language</em>) es el formato de serialización estándar de datos estructurados utilizado en el ecosistema de <strong>Flutter y Dart</strong> para la gestión de metadatos, la declaración de versión, la inclusión de paquetes de desarrollo (dependencias de pub.dev) y la configuración de recursos estáticos (<em>assets</em>).
  </p>
  <p>
    Su estructura se basa en <strong>pares clave-valor</strong> organizados con estricta indentación por espacios. En el proyecto <strong>SCADA Master 4.0</strong>, los archivos YAML controlan la arquitectura del cliente de escritorio y móvil, conectando la lógica de control en tiempo real (MQTT/TCP Sockets), la persistencia en la nube (Firebase Firestore y Auth) y el renderizado de gráficos industriales.
  </p>

  <h2>2. DESCRIPCIÓN PASO A PASO DE LA CONFIGURACIÓN</h2>

  <h4>Paso 1: Metadatos y Configuración Inicial (pubspec.yaml)</h4>
  <p>Se configuran las propiedades fundamentales del proyecto: nombre oficial del paquete, descripción del sistema SCADA, estado de publicación y versiones de SDK de Dart soportadas.</p>
  <div class="img-box">
    <img src="paso_01_encabezado_y_metadatos.png" alt="Paso 1 Metadatos">
  </div>

  <h4>Paso 2: Dependencias Núcleo y Gestión de Estado (pubspec.yaml)</h4>
  <p>Se declaran las librerías base de Flutter, incluyendo <code>provider</code> para el estado reactivo, <code>shared_preferences</code> para almacenamiento de sesión y <code>intl</code> para formateo de tiempos.</p>
  <div class="img-box">
    <img src="paso_02_dependencias_core.png" alt="Paso 2 Dependencias Core">
  </div>

  <h4>Paso 3: Protocolos de Comunicación IoT y Hardware (pubspec.yaml)</h4>
  <p>Configuración de los paquetes para comunicación industrial: <code>mqtt_client</code> para conectar las placas físicas (ESP32) y <code>window_manager</code> para soporte de escritorio.</p>
  <div class="img-box">
    <img src="paso_03_dependencias_hardware_mqtt.png" alt="Paso 3 IoT y Hardware">
  </div>

  <h4>Paso 4: Integración con Servicios Firebase Cloud (pubspec.yaml)</h4>
  <p>Inclusión de los SDKs oficiales de Firebase: <code>cloud_firestore</code> para base de datos NoSQL en vivo y <code>firebase_auth</code> para seguridad de cuentas de usuario.</p>
  <div class="img-box">
    <img src="paso_04_dependencias_firebase.png" alt="Paso 4 Firebase">
  </div>

  <h4>Paso 5: Visualización de Datos, Gráficos e Reportes PDF/Excel (pubspec.yaml)</h4>
  <p>Inclusión de medidores e indicadores gráficos de presión/latencia (<code>fl_chart</code>, <code>syncfusion_flutter_gauges</code>) y generadores de reportes impresos en PDF y Excel.</p>
  <div class="img-box">
    <img src="paso_05_dependencias_ui_y_pdf.png" alt="Paso 5 UI y PDF">
  </div>

  <h4>Paso 6: Dependencias de Desarrollo y Linter (pubspec.yaml)</h4>
  <p>Declaración de bibliotecas exclusivas para el entorno de desarrollo como <code>flutter_lints</code> para mantenimiento de código estándar y generadores de iconos.</p>
  <div class="img-box">
    <img src="paso_06_dev_dependencies_y_lints.png" alt="Paso 6 Dev Dependencies">
  </div>

  <h4>Paso 7: Declaración de Recursos y Assets (pubspec.yaml)</h4>
  <p>Configuración de la carpeta <code>assets/</code> para la carga automática de imágenes, logotipos y recursos multimedia en la interfaz del usuario.</p>
  <div class="img-box">
    <img src="paso_07_configuracion_assets_flutter.png" alt="Paso 7 Assets">
  </div>

  <h4>Paso 8: Configuración del Analizador Estático (analysis_options.yaml)</h4>
  <p>Documentación de las reglas estáticas del analizador de sintaxis para garantizar la calidad y limpieza del código en el proyecto.</p>
  <div class="img-box">
    <img src="paso_08_analisis_estatico_yaml.png" alt="Paso 8 Analizador Estático">
  </div>

  <h2>3. CAMPOS DEL REPORTE DE PRÁCTICA (RP)</h2>

  <div class="box-info">
    <h4>CONCLUSIONES</h4>
    <p>
      El archivo <code>pubspec.yaml</code> representa el núcleo administrativo y de configuración en aplicaciones Flutter. Su correcto diseño asegura que todas las dependencias necesarias para la operación física de los módulos SCADA (Sockets TCP, MQTT, Firebase y Reportes PDF) estén vinculadas sin conflictos. Se demostró que mantener una estructura limpia y ordenada en YAML previene errores de compilación y facilita la escalabilidad de software industrial.
    </p>
  </div>

  <div class="box-info">
    <h4>OBSERVACIONES</h4>
    <ul>
      <li><strong>Indentación Estricta:</strong> Los archivos YAML no admiten tabuladores. Se debe utilizar sangría de 2 espacios por nivel.</li>
      <li><strong>Mapeo de Assets:</strong> Declarar la ruta de carpetas raíz (<code>assets/</code>) agiliza la inclusión de imágenes sin necesidad de especificar cada archivo por separado.</li>
      <li><strong>Verificación de Lints:</strong> La integración de <code>analysis_options.yaml</code> advierte tempranamente sobre errores comunes de tipo o sintaxis.</li>
    </ul>
  </div>

  <div class="box-info">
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

print(f"Creado archivo HTML: {output_html}")
