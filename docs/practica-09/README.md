# Práctica 11-12: Pruebas, validación y presentación del sistema de automatización

## 1. Objetivo
Comprobar el funcionamiento de la API REST desarrollada con Flask mediante pruebas funcionales y de error en Postman, verificar que los errores se manejan de forma controlada y presentar el sistema integrador completo.

## 2. Colección de Postman
La colección **Proyecto Integrador - Automatización de Redes** contiene las solicitudes de prueba de la API.

La dirección base se define con la variable base_url (`http://127.0.0.1:5000`). Antes de probar, ejecutar la API con python *src/api/app.py*.

| Solicitud | Método | Endpoint |
|---|---|---|
| Consultar todos los dispositivos | GET | /api/dispositivo |
| Consultar un dispositivo | GET | /api/dispositivos/id |
| Registrar dispositivo | POST | /api/dispositivos |
| Actualizar dispositivo | PUT | /api/dispositivos/id |
| Eliminar dispositivo | DELETE | /api/dispositivos/id |


## 3. Pruebas funcionales
### Prueba 1. Consulta general
*GET /api/dispositivos* devuelve la lista de dispositivos registrados (200 OK).

![Prueba 1](evidencia/1.PNG)

### Prueba 2. Consulta individual
*GET /api/dispositivos/id* devuelve el dispositivo solicitado (200 OK).

![Prueba 2](evidencia/2.PNG)

### Prueba 3. Registro de un dispositivo
*POST /api/dispositivos* con el cuerpo:
```json
{
    "estado": "Activo",
    "id": 3,
    "ip": "192.168.1.1",
    "nombre": "Router-R1",
    "tipo": "Router"
}
```
La API crea el registro, le asigna un id y responde 201 Created.

![Prueba 3](evidencia/3.PNG)

### Prueba 4. Actualización de un dispositivo
*PUT /api/dispositivos/id* modifica el estado del dispositivo (200 OK). 

![Prueba 4](evidencia/4.PNG)

### Prueba 5. Eliminación de un dispositivo
*DELETE /api/dispositivos/id* elimina el registro (200 OK).

![Prueba 5](evidencia/5.1.PNG)

## 4. Manejo de errores
| Situación | Comportamiento | Código | Pruebas |
|---|---|---|---| 
| Consultar un dispositivo inexistente | Informa que el dispositivo no fue encontrado | 404 |![Error 404](evidencia/6.PNG)|
| Registrar sin campos obligatorios | Informa qué campo falta | 400 |![Error 404](evidencia/7.PNG)|
| Enviar un cuerpo JSON inválido | Informa que se requiere un objeto JSON válido | 400 |![Error 404](evidencia/8.PNG)|
| Actualizar un dispositivo inexistente | Informa que no se encontró el recurso | 404 |![Error 404](evidencia/9.PNG)|
| Método no permitido en un endpoint | Informa que el método HTTP no está permitido | 405 |![Error 404](evidencia/10.PNG)|


## 5. Tabla de pruebas
| No. | Prueba | Resultado esperado | Resultado obtenido | Imagenes |
|---|---|---|---|---|
| 1 | Consultar dispositivos | 200 OK | 200 OK | ![Error 404](evidencia/prueba1.PNG)|
| 2 | Consultar dispositivo existente | 200 OK | 200 OK |![Error 404](evidencia/prueba2.PNG)|
| 3 | Registrar dispositivo | 201 Created | 201 Created | ![Error 404](evidencia/prueba3.PNG)|
| 4 | Actualizar dispositivo | 200 OK | 200 OK | ![Error 404](evidencia/prueba4.1.PNG)| 
| 5 | Eliminar dispositivo | 200 OK o 204 No Content | 200 OK | ![Error 404](evidencia/prueba5.PNG)| 
| 6 | Consultar dispositivo inexistente | 404 Not Found | 404 Not Found | ![Error 404](evidencia/prueba6.PNG)| 
| 7 | Registrar información incompleta | 400 Bad Request | 400 Bad Request | ![Error 404](evidencia/prueba7.PNG)| 
| 8 | Enviar JSON inválido | 400 Bad Request | 400 Bad Request | ![Error 404](evidencia/prueba8.PNG)| 
| 9 | Utilizar método no permitido | 405 Method Not Allowed | 405 Method Not Allowed | ![Error 404](evidencia/prueba9.PNG)| 

| Clasiicación   | Pruebas   |
|---|---|
|Exitosas   | 1,2,3,4,5,6,7,8,9 |
|Fallidas   | Ninguna   |
|Corregida  | Ninguna   |



## 6. Conclusiones
Durante esta practica logramos usar los componentes desarrollados durante toda la matera, usando las topologias en GNS3, scripts de Python, archivos de JSON y la API REST con Flask, comprobando el sistema con Postman, manejando los errores con codigos HTTP para mostrar que una automatizacion de red no esta yerminada hasta que se prueba y responde de forma controlada.

*Eder Alexander Austria Mendoza*

La práctica nos permitio ver cómo se relacionan todas las partes del proyecto, la infraestructura simulada en GNS3, los scripts de Python, el archivo dispositivos.json y la API de Flask. Integrarlas ayudó a entender que cada componente depende de los demás, y que la organización del repositorio facilita mantener y presentar el sistema.

*Diana Xochitl Hernández García*

Al realizar las pruebas con Postman se comprobó que cada operación del CRUD responde como se espera. Documentar los resultados en una tabla de pruebas, comparando lo esperado con lo obtenido, ayuda a detectar fallas, corregirlas y demostrar que la API funciona correctamente.

*David Eduardo Rodríguez Romero*

La práctica reforzó la importancia del manejo de errores en una API. No basta con que la aplicación no se cierre, sino que debe devolver un mensaje JSON claro y el código HTTP correcto, como 404 cuando el dispositivo no existe, 400 cuando los datos son incompletos o inválidos y 405 cuando el método no está permitido.

*Cristal Esmeralda Ruiz Herrejon*

Al preparar la demostración y la documentación final comprendí la importancia de explicar el sistema de forma clara, qué problema resuelve, cómo se ejecuta y qué endpoints ofrece. Un README completo y un repositorio sin información sensible hacen que el proyecto pueda ser entendido y reutilizado por otras personas.