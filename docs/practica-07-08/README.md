# Práctica 7-8: Gestión de datos, API REST y pruebas unitarias

## 1. Objetivo
Organizamos y representamos la informacion de los dispositivos de nuestra topologia construida en gns3 mediante la estructura de datos y formatos estandarizados, para desarrollar funciones en Python para leer, consultar y validar la informacion, comprobando asi su funcionamiento con diferentes pruebas.

---

## 2. Descripción de los datos usados

**Dispositivos registrados:**

| ID | Nombre | Tipo | Dirección IP | Estado |
|----|--------|------|--------------|--------|
| 1 | R1 | Router | 192.168.30.1 | Activo |
| 2 | SW1 | Switch | N/A | Activo |
| 3 | SW2 | Switch | N/A | Activo |
| 4 | PC1 | Host | 192.168.30.10 | Activo |
| 5 | PC2 | Host | 192.168.40.10 | Activo |
| 6 | Cloud1 | Nube | N/A | Activo |

**Interfaces del router R1:**

| Interfaz | Dirección IP | Conectada a | Estado |
|----------|--------------|-------------|--------|
| GigabitEthernet0/0 | 192.168.30.1/24 | SW1  | up |
| GigabitEthernet0/1 | 192.168.43.2/24 | Cloud1 | up |
| GigabitEthernet0/2 | 192.168.40.1/24 | SW2  | up |

---

## 3. Formatos de datos: JSON, YAML y XML

Se representó el dispositivo R1 (con sus cinco campos básicos) en los tres formatos.

**JSON**

```json
{
  "id": 1,
  "nombre": "R1",
  "tipo": "Router",
  "ip": "192.168.30.1",
  "estado": "Activo"
}
```

**YAML**

```yaml
id: 1
nombre: R1
tipo: Router
ip: 192.168.30.1
estado: Activo
```

**XML**

```xml
<dispositivo>
    <id>1</id>
    <nombre>R1</nombre>
    <tipo>Router</tipo>
    <ip>192.168.30.1</ip>
    <estado>Activo</estado>
</dispositivo>
```

### Comparación

| Característica | JSON | YAML | XML |
|----------------|------|------|-----|
| Estructura | Llaves, corchetes y pares clave-valor | Indentación | Etiquetas de apertura y cierre |
| Legibilidad | Buena | Muy buena (la más limpia) | Menor, por ser más extenso |
| Tamaño | Compacto | Muy compacto | Más pesado |
| Uso común | APIs REST, intercambio de datos web | Archivos de configuración (Ansible, Docker) | Sistemas heredados, servicios SOAP |
| Soporte en Python | Módulo json incluido | Requiere librería externa (PyYAML) | Módulo xml incluido |

---

## 4. Descripción de las funciones desarrolladas.

### *cargar_dispositivos(ruta)*
- **Recibe:** la ruta del archivo JSON.
- **Proceso:** abre el archivo con codificación UTF-8 y lo convierte a estructuras de Python con json.load.
- **Devuelve:** una lista de diccionarios, uno por dispositivo.

### *buscar_dispositivo*
- **Recibe:** la lista de dispositivos y el ID que se desea encontrar.
- **Proceso:** recorre la lista y compara el campo id de cada dispositivo con el identificador.
- **Devuelve:** el diccionario del dispositivo si existe, o None si no se encuentra.

### *validar_dispositivo*
- **Recibe:** un diccionario con los datos de un dispositivo.
- **Proceso:** revisa que existan los campos obligatorios, y que cada uno sea una cadena de texto y que no esté vacío ni contenga solo espacios.
- **Devuelve:** True si la información es válida, False en caso contrario.

---

## 5. Pruebas unitarias
 
Para las pruebas  unitarias de comprobacion de funcionamiento se utilizo el modulo unittest de la biblioteca estandar de Python.

| # | Prueba | Qué comprueba |
|---|--------|---------------|
| 1 | *test_buscar_dispositivo_existente* | La búsqueda encuentra un dispositivo que sí está en la lista |
| 2 | *test_buscar_dispositivo_inexistente* | La búsqueda devuelve **None** si el ID no existe |
| 3 | *test_validar_dispositivo_correcto* | La validación acepta un dispositivo completo |
| 4 | *test_validar_dispositivo_incompleto* | La validación rechaza un dispositivo al que le falta un campo |
| 5 | *test_cargar_dispositivos* | La carga lee correctamente un JSON |
| 6 | *test_validar_nombre_vacio* | La validación rechaza un nombre vacío |
| 7 | *test_validar_ip_vacia* | La validación rechaza una IP formada solo por espacios |
| 8 | *test_validar_campo_tipo_incorrecto* | La validación rechaza un campo que no es texto |


---

## 6. Comandos utilizados

Probar la carga y consulta de dispositivos:

```bash
python src\prueba_gestion.py  
```

Desde la carpeta principal del repositorio:

```bash
python -m unittest discover -s tests -v
```

---

## 7. Resultados obtenidos
Al ejecutar las pruebas se obtuvo el siguiente resultado:
![Pruebas de operaciones CRUD](evidencia/4.PNG)

## 8. Conceptos fundamentales de API REST

1. ¿Qué es una API?  
Una API (Interfaz de Programación de Aplicaciones) es un conjunto de reglas que permite que dos programas se comuniquen entre sí sin que uno necesite conocer cómo funciona internamente el otro.

2. ¿Cuál es su función dentro de un sistema de software? 
Recibe peticiones, las procesa en el sistema y devuelve una respuesta. Así se pueden conectar aplicaciones, scripts y servicios distintos.

3. ¿Qué significa REST? 
*Representational State Transfer* es un estilo de arquitectura para diseñar APIs que usan el protocolo HTTP. Se basa en recursos identificados por URLs y en operaciones estándar. Cada petición es independiente y los datos suelen intercambiarse en JSON.

4. ¿Qué es un recurso? 
Es cualquier elemento de información que la API administra y que se identifica con una URL. En este proyecto, el recurso principal es el dispositivo de red.

5. ¿Qué es un endpoint? 
Es la URL específica, junto con un método HTTP, donde la API recibe una petición.

6. ¿Qué es el protocolo HTTP? 
Es el protocolo de comunicación que usan clientes y servidores en la web. Define cómo se envían las solicitudes y cómo se devuelven las respuestas.

8. ¿Qué función cumplen los métodos GET, POST, PUT y DELETE?
- GET: consulta la información.
- POST: crea un recurso nuevo.
- PUT: actualiza un recurso existente.
- DELETE: elimina un recurso.

9. ¿Qué son los códigos de estado HTTP?
Son números de tres cifras que indican el resultado de una solicitud:

- 2xx: éxito (200 OK, 201 Created).
- 4xx: error del cliente (400 Bad Request, 404 Not Found).
- 5xx: error del servidor (500 Internal Server Error).
---

## 9. Tabla de endpoints propuestos


| Método | Endpoint | Información que recibe | Operación que realiza | Respuesta esperada | Código HTTP |
|--------|----------|------------------------|-----------------------|--------------------|-------------|
| GET |*/api/dispositivos* | Nada | Consulta todos los dispositivos | Lista de dispositivos en JSON | 200 OK |
| GET | */api/dispositivos/1* | ID en la URL | Busca un dispositivo por su ID | Objeto JSON del dispositivo | 200 OK, o 404 Not Found si no existe |
| POST | */api/dispositivos* | JSON con nombre, tipo, ip, estado | Valida y registra un nuevo dispositivo con un ID nuevo | Objeto JSON del dispositivo creado | 201 Created, o 400 Bad Request si los datos no son válidos |
| PUT | */api/dispositivos/1* | ID en la URL y JSON con los campos a modificar | Actualiza la información del dispositivo | Objeto JSON con el dispositivo actualizado | 200 OK, 400 Bad Request si los datos no son válidos, o 404 Not Found si no existe |
| DELETE | */api/dispositivos/1* | ID en la URL | Elimina el dispositivo | Mensaje de confirmación en JSON | 200 OK, o 404 Not Found si no existe |

### Ejemplos de solicitud y respuesta


Solicitud:

```json
{
  "nombre": "PC3",
  "tipo": "Host",
  "ip": "192.168.30.11",
  "estado": "Activo"
}
```

```json
{
  "id": 7,
  "nombre": "PC3",
  "tipo": "Host",
  "ip": "192.168.30.11",
  "estado": "Activo"
}
```

Respuesta (404 Not Found):

```json
{
  "error": "Dispositivo no encontrado"
}
```

---

## 10. Conclusiones del equipo

*Eder Alexander Austria Mendoza*
Esta práctica permitió comprender la importancia de organizar la información de los dispositivos de red de forma estructurada. Representar la topología de GNS3 en un archivo JSON facilita consultar y administrar los datos mediante scripts en Python, y deja la base para la API que se desarrollará más adelante.

*Diana Xochitl Hernández García*
Durante la práctica se reforzó la utilidad de las pruebas unitarias para comprobar que cada función trabaja correctamente antes de integrarla en un sistema más grande. Probar la lectura, la búsqueda y la validación por separado ayuda a detectar errores a tiempo y a trabajar con más seguridad.

*David Eduardo Rodríguez Romero*
La práctica permitió comparar JSON, YAML y XML para representar un mismo dispositivo. JSON resultó el más conveniente para el proyecto, porque es ligero, fácil de leer y Python lo maneja de forma nativa, además de ser el formato estándar de intercambio en las API REST.

*Cristal Esmeralda Ruiz Herrejon*
Al desarrollar la práctica pudimos comprender los fundamentos de las API REST, qué es un recurso, un endpoint, los métodos HTTP y los códigos de estado. Diseñar los endpoints de /api/dispositivos antes de programarlos ayuda a tener claro qué información recibe cada operación y qué respuesta debe devolver.