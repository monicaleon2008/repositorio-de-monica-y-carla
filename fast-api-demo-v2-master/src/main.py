from typing import List, Dict
from uuid import UUID, uuid4

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# "Base de datos" en memoria
# =========================
tareas_db: List[Dict] = [
    {
        "id": "da48cb95-e7dd-4d1e-b1c6-caad5ef34c12",
        "persona": "Manuel",
        "descripcion": "Preparar clase de FastAPI",
    },
    {
        "id": "6f2cd8b3-0370-451f-ba02-9e24527e6425",
        "persona": "Ana",
        "descripcion": "Corregir ejercicios de alumnos",
    },
]


# =========================
# CRUD en memoria
# =========================

# POST (Create)
@app.post("/tareas/", status_code=201)
def crear_tarea(tarea: dict):

    nueva_tarea = {
        "id": str(uuid4()),
        "persona": tarea["persona"],
        "descripcion": tarea["descripcion"],
    }

    tareas_db.append(nueva_tarea)

    return nueva_tarea


# GET (Read all)
@app.get("/tareas/")
def listar_tareas():
    return tareas_db


@app.get("/info/")
def show_info():
    info = {
  "name": "Mónica y Carla",
  "ciudad": "Málaga"
}
    return info


# GET (Read one)
@app.get("/tareas/{tarea_id}")
def obtener_tarea(tarea_id: UUID):

    for tarea in tareas_db:
        if tarea["id"] == str(tarea_id):
            return tarea

    raise HTTPException(status_code=404, detail="Tarea no encontrada")


# PUT (Update)
@app.put("/tareas/{tarea_id}")
def actualizar_tarea(tarea_id: UUID, tarea_actualizada: dict):

    for i, tarea in enumerate(tareas_db):

        if tarea["id"] == str(tarea_id):

            tarea_modificada = {
                "id": str(tarea_id),
                "persona": tarea_actualizada["persona"],
                "descripcion": tarea_actualizada["descripcion"],
            }

            tareas_db[i] = tarea_modificada

            return tarea_modificada

    raise HTTPException(status_code=404, detail="Tarea no encontrada")


# DELETE (Delete)
@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: UUID):

    for i, tarea in enumerate(tareas_db):

        if tarea["id"] == str(tarea_id):

            tareas_db.pop(i)

            return

    raise HTTPException(status_code=404, detail="Tarea no encontrada")


# Root → docs
@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")


def run_app():
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    run_app()