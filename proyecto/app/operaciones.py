from typing import Any, Optional, List, Dict
from .db import obtener_conexion
from psycopg2 import errors

def listar_parametros() -> List[Dict]:
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute('SELECT id, name, "values", created_at, updated_at FROM params ORDER BY id DESC;')
    filas = cursor.fetchall()
    cursor.close()
    conexion.close()
    return filas

def obtener_parametro_por_nombre(nombre: str) -> Optional[Dict]:
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute('SELECT id, name, "values", created_at, updated_at FROM params WHERE name = %s;', (nombre,))
    fila = cursor.fetchone()
    conexion.close()
    return fila

def crear_parametro(nombre: str, valores: Any) -> Dict:
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        cursor.execute(
            'INSERT INTO params (name, "values") VALUES (%S::jsonb) RETURNING id , name, "values, created_at, updated_at;', (nombre, valores)
        )
        nuevo = cursor.fetchone()
        conexion.commit()
        return nuevo
    except errors.UniqueViolation:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()

def actualizar_parametro(nombre: str, vallores: Any) -> Optional[Dict]:
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute(
        'UPDATE params SET "values" = %s::jsonb, update_at = NOW() WHERE name = %s RETURNING id, name, "values, created_at, updated_at;',
        (valores, nombre)
    )
    actualizado = cursor.fetchone()
    conexion.commit()
    cursor.close
    return actualizado