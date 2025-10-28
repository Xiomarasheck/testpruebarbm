from typing import Any
from pydantic import BaseModel, field_validator

def tipo_permitido(valor: Any) -> bool:
    
    if valor is None:
        return True
    if isinstance(valor, (bool, int, float, str)):
        return True
    if isinstance (valor, list):
        return all(tipo_permitido(v) for v in valor)
    if isinstance(valor, dict):
        return all(tipo_permitido(v) for v in valor.values())
        return False
    
    class parametroCrear(BaseModel):
    name: str
    values: Any

    @field_validator("values")
    @classmethod
    def validar_values(cls, v):
        if not tipo_permitido(v):
             if not tipo_permitido(v):
                  raise ValueError("values debe ser number | boolean | string |null | array | json")
             return v
        
    class ParametroActualizar(BaseModel):
         values: Any
         @field_validator("values")
         @classmethod
         def validar_values(cls,v):
            if not tipo_permitido(v):
                raise ValueError("values invalido")
            return v