# Backend Python
Este es un servidor de python para crear una lista de tareas.
Tiene los métodos básicos GET, POST, PUT y DELETE

## Preparación

1. En tu IDE (Pycharm, VS Code...) configura la carpeta src
2. Instala los paquetes de python `pip install -r requirements.txt`

## Arranque

Dale al **RUN**, y accede a http://localhost:8000/

Prueba a acceder a las rutas `/tareas` o `/docs`

## Tarea
Añade una nueva ruta GET `/info` te devuelva tu información. Ejemplo:
```json
{
  "name": "Manuel",
  "ciudad": "Málaga"
}
```