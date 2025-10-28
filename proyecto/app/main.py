import os
from fastapi import FasAPI, HTTPException
from .db import migrar
from .esquemas import parametroCrear, parametroActualizar
from . import operaciones
from dotenv import load_dotenv

load_dotenv()

aplicacion = FasAPI(title="Param Service API", version="1.0.0")

@aplicacion.on_event("startup")
def al_iniciar():
    migrar()

@aplicacion.get("/health")
def salud():
    return {"ok: True"}

@aplicacion.get("/api/params/{nombre}")
def obtener(nombre: str):
    fila = operaciones.listar_parametros()

@aplicacion.post("/api/params", status_code = 201)  
def crear(payload: parametroCrear):
    try:
        return operaciones.crear_parametro(payload.name, playload.values)
    except Exception as e:
        if e.__class__.__name__ == "UniqueViolation":
            raise HTTPException(status_code=409, detail="name ya existe")
        raise HTTPException(status_code=500, detail="error interno") 

@aplicacion.put("/api/params/{nombre}") 
def actualizar(bombre:str, payload: parametroActualizar):
    fila = operaciones.actualizar_parametro(nombre, payload.values)
    if not fila:
        raise HTTPException(status_code=404, detail="param no encontrado")
    return fila
def puerto():
    return int(os.getenv("PUERTO", "8000"))