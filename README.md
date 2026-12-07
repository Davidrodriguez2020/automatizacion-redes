# automatizacion-redes


**Datos del equipo**

•	Eder Alexander Austria Mendoza — Documentación

•	Cristal Esmeralda Ruiz Herrejon — Instalación y preparacion de Fase 1 y 3

•	Diana Xochitl Hernández García — Auditoría de GitHub

•	David Eduardo Rodríguez Romero — Instalación y preparacion de Fase 2


**Propósito de la práctica**

El propósito principal de esta práctica es instalar y configurar diversas herramientas tecnológicas para preparar un entorno de desarrollo de software colaborativo destinado a la automatización de redes, así como documentar de forma correcta todo el proceso de instalación de dichas herramientas. 
Para cumplir con este propósito, la práctica se divide en cuatro fases fundamentales:

•	Fase 1 (Entorno de programación): Preparar las herramientas básicas para desarrollar scripts en Python.

•	Fase 2 (Control y herramientas de desarrollo): Preparar las herramientas necesarias para trabajar de manera colaborativa y probar servicios.

•	Fase 3 (Laboratorio de redes virtuales): Configurar el entorno de simulación donde se realizarán las prácticas posteriores de automatización utilizando GNS3 y VMware Workstation.

•	Fase 4 (Evidencia y documentación): Integrar, estructurar y documentar todo el laboratorio preparado dentro de un repositorio oficial en GitHub.


**1. Herramientas instaladas**
•	Python (v3.14.7) 
•	Visual Studio Code 
•	Git (v2.55.0) y GitHub 
•	Postman 
•	OpenConnect VPN 
•	Docker Desktop 
•	GNS3 y GNS3 VM 
•	VMware Workstation Pro (v17)

**2. Dificultades encontradas**
•	Hubo detalles con la compatibilidad y versiones de Python y las extensiones en VS Code.
•	Al configurar Git, se requirió alinear correctamente la identidad global y la sincronización con el repositorio remoto.
•	La puesta en marcha de GNS3 fue de lo más complicado, ya que exigió sincronizar el software con VMware Workstation Pro para el arranque correcto de la GNS3 VM y la asignación de recursos.
•	Se debió cuidar la asignación de IPs en Docker Desktop y GNS3 para evitar conflictos de red.
•	Ajustar las rutas y parámetros de autenticación iniciales en la VPN.

**3. Resolución de problemas**
•	Se aislaron las dependencias usando entornos virtuales (python -m venv venv). 
•	Para Git, se configuraron manualmente los comandos de credenciales y el control de ramas.
•	Para GNS3, se validó de forma manual el arranque de los servicios en VMware Workstation Pro, comprobando en la consola de la máquina virtual la correcta asignación de la IP (192.168.146.128) y el puerto activo. 
•	Se validaron las interfaces de red y accesos remotos del sistema.

**4. Relación entre las diferentes herramientas**
Python y VS Code operan como el núcleo de desarrollo para los scripts. Git y GitHub aseguran la trazabilidad y el control de versiones de todo ese código. Postman permite validar las APIs antes de integrarlas con dispositivos de red. GNS3, VMware y Docker simulan la infraestructura física y virtual para ejecutar las pruebas de automatización sin poner en riesgo entornos reales, mientras que OpenConnect VPN interconecta el laboratorio con redes externas cuando es necesario.

**5. Importancia de preparacion de entorno de desarollo**
La preparación del entorno de trabajo integró el uso de Python y VS Code para el desarrollo de código, respaldado por Git y GitHub para el control de versiones. Asimismo, se emplearon herramientas como Postman para pruebas de APIs, Docker para contenedorización, y una arquitectura basada en VMware Workstation Pro y GNS3 para simular escenarios de red complejos. Resolver los retos de virtualización y dependencias permitió consolidar un entorno controlado, estable y seguro indispensable para ejecutar prácticas de automatización de redes de manera eficiente. 



## Avance del proyecto integrador

### Práctica 1
**Preparación de la estación de automatización de redes.**
Estado: Completada.

### Práctica 2
**Construcción de la red simulada en GNS3.**
Estado: Completada.

**Infraestructura construida:**
• Topología básica PC-Switch-PC.
• Topología con dos routers y un switch multicapa.
• Direccionamiento IP.
• Conectividad entre dispositivos.
• Protocolo OSPF.
• Verificación de tablas de enrutamiento.

**Próximo paso:**
Desarrollo de scripts y herramientas para automatizar tareas sobre la infraestructura de red.

### Práctica 3
**Primer programa de Python para representar información de dispositivos.**
Estado: Completada.

Se creó un programa en Python que representa y muestra la información
básica de los dispositivos de la red simulada.

**Próximo paso:**
Procesar y automatizar la información de la infraestructura de red.

### Práctica 4
**Exploración de comunidades, documentación y recursos de colaboración**
Estado: Completada.

Se identificaron y analizaron recursos de documentación y comunidades relacionados con Python, GNS3 y la automatización de redes. Se organizó una base de conocimiento técnica para apoyar la resolución de problemas durante las siguientes etapas del proyecto integrador.
**Próximo paso:** 
Continuar el desarrollo de programas en Python y utilizar los recursos técnicos investigados para resolver problemas durante su implementación.

### Práctica 5
**Mi primer script en Python para la automatización de redes.**
Estado: Completada.

En esta práctica se trabajó con un script de Python para conectarse mediante Telnet a un router Cisco en GNS3, aplicar configuraciones y verificar los cambios realizados. Entre las tareas contempladas se encuentran la creación de las interfaces Loopback0 y Loopback1, así como la configuración de OSPF.

Esta actividad da continuidad a las prácticas anteriores: aprovecha el entorno de desarrollo preparado en la Práctica 1, la infraestructura de red construida en la Práctica 2, los conocimientos de programación adquiridos en la Práctica 3 y los recursos técnicos investigados en la Práctica 4. De esta manera, el proyecto avanza hacia la automatización de tareas de administración de red mediante Python.

### Práctica 6
**Más scripts en Python para la automatización de redes.**
Estado: Completada.

En esta práctica se desarrollaron tres scripts en Python para conectarse mediante Telnet a routers Cisco en GNS3 y automatizar tareas de configuración y consulta. Se trabajó con tres topologías diferentes: dos routers, una LAN y dos redes interconectadas.

### Práctica 7-8
**Gestión de datos, API REST y pruebas unitarias.**
Estado: Completada.

Se representó la información de los dispositivos de la red simulada en un archivo JSON y se consultó con Python. Se crearon pruebas unitarias para validar la lectura y búsqueda de datos, y se comparó JSON, YAML y XML. También se investigaron los fundamentos de las API REST y se diseñaron los endpoints del proyecto integrador.

### Práctica 9-10
**Desarrollo de una API REST con Flask para la gestión de dispositivos de red.**
Estado: Completada.

Se desarrolló una API REST con Flask que administra la información de los dispositivos desde el archivo JSON, con operaciones CRUD (crear, consultar, actualizar y eliminar). Se comprobó su funcionamiento y se documentaron los endpoints.

### Práctica 11-12
**Pruebas, validación y presentación del sistema de automatización.**
Estado: Completada.

Se probó la API REST de Flask con Postman, validando las operaciones CRUD y el manejo de errores (400, 404 y 405) con respuestas JSON y códigos HTTP correctos. Con esta práctica se integran los productos de las prácticas anteriores y concluye el proyecto integrador.
