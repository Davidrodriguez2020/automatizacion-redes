# Práctica 6 — Más scripts en Python para la automatización de redes

## Objetivo

Configuramos y ejecutamos diferentes scripts de Python que se conectan por Telnet a routers Cisco en GNS3 para automatizar configuraciones y consultar información de los dispositivos de red.

En esta práctica se realizaron tres topologías diferentes, utilizando un script de Python para cada una.

## 2. Relación con las prácticas anteriores

Usando los conocimientos adquiridos en las prácticas anteriores sobre la creación de topologías en GNS3, configuración de dispositivos de red y elaboración de scripts en Python, implementamos estos conocimientos en tres escenarios diferentes.

También retomamos el uso de conexiones Telnet para establecer comunicación entre Python y los routers, agregando nuevas configuraciones y comandos para automatizar diferentes tareas.

## 3. Topologías y direccionamiento

### Topología 1 — Comunicación entre dos routers

En esta topología se conectaron dos routers directamente para establecer comunicación entre ellos.

| Dispositivo | Interfaz | Dirección IP |
|---|---|---|
| R1 | Gi0/0 | 192.168.10.1/24 |
| R2 | Gi0/0 | 192.168.10.2/24 |
| R1 | Gi0/1 | 192.168.43.2/24 |

La interfaz `Gi0/1` del R1 se utiliza como interfaz de administración para establecer la conexión Telnet desde el equipo.

---

### Topología 2 — LAN

En esta topología se creó una red LAN utilizando un router, un switch y una PC.

| Dispositivo | Interfaz | Dirección IP |
|---|---|---|
| R1 | Gi0/0 | 192.168.20.1/24 |
| PC1 | NIC | 192.168.20.10/24 |
| R1 | Gi0/1 | 192.168.43.2/24 |

La dirección `192.168.43.2` se utiliza para establecer la conexión Telnet con R1.

---

### Topología 3 — Interconexión de dos redes

En esta topología se utilizó un router para interconectar dos redes LAN diferentes.

| Dispositivo | Interfaz | Dirección IP |
|---|---|---|
| R1 | Gi0/0 | 192.168.30.1/24 |
| PC1 | NIC | 192.168.30.10/24 |
| R1 | Gi0/2 | 192.168.40.1/24 |
| PC2 | NIC | 192.168.40.10/24 |
| R1 | Gi0/1 | 192.168.43.2/24 |

La interfaz `Gi0/1` se utiliza para la administración mediante Telnet.

## 4. Versión de Python

Para realizar la práctica se utilizó:

**Python 3.14.7**

Debido a que `telnetlib` fue eliminado de Python a partir de la versión 3.13, se utilizó la biblioteca `telnetlib3`.

## 5. Explicación de los scripts

### topologia_1_routers.py

Se conecta mediante Telnet al router R1, configura su nombre e interfaces y posteriormente consulta el estado de las interfaces mediante:

`
show ip interface brief
`

### topologia_2_lan.py

Se conecta mediante Telnet al router de la red LAN y consulta la configuración y el estado de sus interfaces mediante:

`
show ip interface brief
`

### topologia_3_dos_redes.py

Se conecta mediante Telnet al router R1 y consulta el estado de sus interfaces y la tabla de enrutamiento mediante:

`
show ip interface brief /
show ip route
`

## 6. Procedimiento de ejecución

Primero se inicia la topología correspondiente en GNS3 y se verifica que los dispositivos estén activos.

Después se comprueba la conexión Telnet con el router mediante:

`powershell
Test-NetConnection 192.168.43.2 -Port 23
`

Se verifica que el resultado sea:

`
TcpTestSucceeded : True
`

Posteriormente se ejecuta el script correspondiente desde la terminal de Visual Studio Code o PowerShell.

Para la Topología 1:

`
python src/topologia_1_routers.py
`

Para la Topología 2:

`
python src/topologia_2_lan.py
`

Para la Topología 3:

`
python src/topologia-3-dos-redes.py
`

Finalmente se revisan los resultados obtenidos y se verifica directamente en el router que las configuraciones y consultas se hayan realizado correctamente.

## 7. Evidencias de los resultados obtenidos

Las evidencias de las tres topologías se encuentran organizadas en diferentes carpetas dentro de:

**Topologia 1**

![Evidencia](./Evidencias/Topologia1/1.PNG)

![Evidencia](./Evidencias/Topologia1/6.PNG)

**Topologia 2**

![Evidencia](./Evidencias/Topologia2/1.PNG)

![Evidencia](./Evidencias/Topologia2/6.PNG)

**Topologia 3**

![Evidencia](./Evidencias/Topologia3/1.PNG)

![Evidencia](./Evidencias/Topologia3/6.PNG)

## 8. Problemas presentados y soluciones aplicadas

Durante la práctica se presentó un problema debido a que la biblioteca `telnetlib` ya no está disponible en Python 3.14.

Como solución se instaló y utilizó la biblioteca `telnetlib3` para realizar las conexiones Telnet desde Python.

También se presentó inicialmente un problema de conexión hacia el router mediante Telnet. Se revisó la configuración de la interfaz de administración `Gi0/1`, la conexión con VMware VMnet1 y la configuración de Telnet en el router.

Después de realizar las correcciones se comprobó nuevamente la conexión mediante:

`
Test-NetConnection 192.168.43.2 -Port 23
`

Obteniendo:

`
TcpTestSucceeded : True
`

Con esto se pudo continuar con la ejecución de los scripts y las pruebas de las tres topologías.

## 9. Conclusiones

## Eder Alexander Austria Mendoza

Esta práctica permitió comprender cómo utilizar Python para automatizar diferentes tareas de configuración y consulta en dispositivos de red mediante Telnet. También se reforzó el uso de GNS3 para crear diferentes escenarios de red.

## Diana Xochitl Hernández García

Durante la práctica se reforzó la importancia de comprobar la conectividad antes de ejecutar los scripts y de verificar directamente en los dispositivos que las configuraciones realizadas fueran correctas.

## David Eduardo Rodríguez Romero

La práctica permitió integrar los conocimientos adquiridos anteriormente sobre GNS3, configuración de routers y programación en Python. La automatización mediante Telnet facilita la ejecución de comandos y permite realizar configuraciones de manera más rápida y organizada.

## Cristal Esmeralda Ruiz Herrejon

La práctica permitió relacionar los conocimientos de programación con la administración de redes, utilizando scripts para conectarse a routers y ejecutar comandos de manera automática.