from typing import Literal
from pydantic import BaseModel, Field
class Alumno(BaseModel):
    nombre:str
    matricula:str
    carrera:str
    promedio:float
class AlumnoNullable(Alumno):
    promedio:float|None
class Categoria(BaseModel):
    categoria:Literal['tramite','duda_academica','queja','otro']
class Intencion(BaseModel):
    herramienta:bool
    normativa:bool
class Juicio(BaseModel):
    puntaje:int=Field(ge=1,le=5)
    razon:str
class Cita(BaseModel):
    fuente:str
    extracto:str
class Respuesta(BaseModel):
    respuesta:str
    citas:list[Cita]
