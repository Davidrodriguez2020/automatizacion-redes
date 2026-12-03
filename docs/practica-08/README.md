# Práctica 9-10: API REST con Flask para la gestión de dispositivos de red

## 1. Objetivo de la API
Desarrollar una API REST con Flask en Python que permita administrar dispositivos de red mediante operaciones CRUD (`GET`, `POST`, `PUT`, `DELETE`) utilizando el archivo data/dispositivos.json como fuente de datos persistente.

## 2. Tecnologías utilizadas
* Python
* Flask
* JSON (`json` / `pathlib`)
* unittest
* Git / GitHub

## 3. Estructura de archivos
```text
automatizacion-redes/
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── data/
│   └── dispositivos.json
├── tests/
│   └── test_gestion_datos.py
├── docs/
│   |
│   └── practica-09-10/
│       └── README.md
└── requirements.txt
```

## 4.Instalar dependencias
En  la terminal ingresamos el siguiente comando para iniciar la instalacion de Flask:

**pip install -r requirements.txt**

Luego, una vez instalado, lo iniciamos con este comando:


## 5. Ejecutar Flask
Con el entorno virtual activado, iniciamos la aplicación desde la raíz del repositorio:

```bash
python src/api/app.py
```

La terminal mostrará la dirección donde corre la API (`http://127.0.0.1:5000/`). Al abrirla en el navegador debe aparecer el mensaje "Funcionando".

## 6.Descripcion de cada endpoint

- *GET /:* Verifica que el servicio está en ejecución.

- *GET /api/dispositivos:* Devuelve la lista completa de dispositivos registrados.

- *GET /api/dispositivos/<int:id>:* Consulta un dispositivo específico por su id (200 si existe, 404 si no).

- *POST /api/dispositivos:* Registra un nuevo dispositivo validando campos obligatorios (nombre, tipo, ip, estado) y asignando un id incremental (201 si se crea, 400 si hay error de validación).

- *PUT /api/dispositivos/<int:id>:* Actualiza los datos de un dispositivo existente por id (200 si se actualiza, 400 si falta información válida, 404 si no existe).

- *DELETE /api/dispositivos/<int:id>:* Elimina un dispositivo por id (200 si se elimina, 404 si no existe).

## 7. Operaciones CRUD

 - *Create (POST):* Recibe un JSON con los datos del dispositivo, valida los campos requeridos, genera el siguiente id disponible y guarda el registro en data/dispositivos.json.

 - *Read (GET):* Lee data/dispositivos.json y retorna todos los dispositivos o el registro que coincida con el id solicitado.

 - *Update (PUT):* Busca el dispositivo por id, valida los campos recibidos, reemplaza sus valores y guarda el archivo JSON.

 - *Delete (DELETE):* Localiza el dispositivo por id, lo elimina de la lista y persiste el cambio en data/dispositivos.json.

 ## 8. Ejemplos de solicitudes y respuestas
 - GET /api/dispositivos 
   - Respuesta 200: lista JSON de dispositivos.

 - POST /api/dispositivos con {"nombre":"Router-R3","tipo":"Router","ip":"192.168.1.5","estado":"Activo"} 
   - Respuesta 201 con el dispositivo creado.

 - PUT /api/dispositivos/1 con {"nombre":"Router-R3","tipo":"Router","ip":"192.168.1.5","estado":"activo"} 
   - Respuesta 200 con el dispositivo actualizado.

  - DELETE /api/dispositivos/1 
    * Respuesta 200 confirmando la eliminación.

## 9. Evidencias de ejecución

### Ejecución de Flask
![Ejecución de la aplicación Flask](evidencia/1.PNG)

### Pruebas CRUD en consola
![Pruebas de operaciones CRUD](evidencia/4.PNG)
![Verificación tras reiniciar el servidor](evidencia/5.PNG)
![Verificación tras reiniciar el servidor](evidencia/6.PNG)

### Contenido actualizado de data/dispositivos.json
![Archivo dispositivos.json actualizado](evidencia/7.PNG)

### Resultados de pruebas unitarias
![Ejecución de unittest](evidencia/9.PNG)

## 10.. Concluciones

*Eder Alexander Austria Mendoza*

En este proyecto, Flask funciona como el servidor que recibe las solicitudes HTTP de los clientes, las procesa con código en Python y devuelve respuestas en formato JSON. Con ello, la información de los dispositivos de red dejó de manejarse solo con scripts y pasó a estar disponible mediante una API que cualquier cliente puede consultar.

*Diana Xochitl Hernández García*

La práctica permitió comprender la diferencia entre los métodos HTTP: GET consulta información, POST crea un nuevo registro, PUT actualiza uno existente y DELETE lo elimina. También se reforzó la importancia de validar los datos recibidos y de devolver códigos de estado adecuados, como 200, 201, 400 y 404, para que el cliente sepa qué ocurrió con su solicitud.

*David Eduardo Rodríguez Romero*

El cliente y la API se comunican mediante solicitudes y respuestas HTTP, y el formato JSON permite intercambiar la información de forma sencilla, ordenada y legible tanto para las personas como para los programas. Los dispositivos se conservan en el archivo dispositivos.json, que se lee y se guarda en cada operación, por lo que los cambios siguen disponibles aunque se reinicie el servidor.

*Cristal Esmeralda Ruiz Herrejon*

Durante el desarrollo, la principal dificultad fue organizar correctamente los archivos y las rutas del proyecto, además de validar los datos de las solicitudes y comprobar que los cambios se guardaran en el JSON. Contar con una API para administrar dispositivos de red ofrece la ventaja de centralizar la información, facilitar su consulta y modificación, y servir de base para integrar otras herramientas de automatización en el proyecto.