from pydantic import BaseModel,Field
from datetime import time

class CategoriaBase(BaseModel):
    vig_categoria:bool

class CategoriaCreate(CategoriaBase):
    nombCategoria:str

class CategoriaUpdate(BaseModel):
    nombCategoria:str|None=None
    vig_categoria:bool|None=None

class CategoriaResponse(BaseModel):
    idCategoria:int
    vig_categoria:bool

    class Config:
        from_attributes=True

class FormularioBase(BaseModel):
    titulo:str
    vig_formulario:bool

class FormularioCreate(FormularioBase):
    descripcion:str
    tipoFormulario:bool

class FormularioUpdate(BaseModel):
    titulo:str| None=None
    descripcion:str| None=None
    tipoFormulario:bool| None=None
    vig_formulario:bool| None=None

class FormularioResponse(BaseModel):
    idFormulario:int
    vig_formulario:bool
    idCategoria:int
    
    class Config:
        from_attributes=True

class PreguntaBase(BaseModel):
    vig_pregunta:bool
    idFormulario:int

class PreguntaCreate(PreguntaBase):
    enunciado:str
    puntuajeBase:int
    duracionPregunta:time

class PreguntaUpdate(BaseModel):
    enunciado:str|None=None
    puntuajeBase:int| None=None
    duracionPregunta:time| None=None
    vig_pregunta:bool| None=None
    idFormulario:int| None=None

class PreguntaResponse(BaseModel):
    idPregunta:int
    vig_formulario:bool
    idFormulario:int

    class Config:
        from_attributes=True

class RespuestaBase(BaseModel):
    vig_respuesta:bool
    idPregunta:int

class RespuestaCreate(RespuestaBase):
    texto_respuesta:str
    correcta:bool

class RespuestaCreate(BaseModel):
    texto_respuesta:str
    correcta:bool
    vig_respuesta:bool
    idPregunta:int

class RespuestaUpdate(BaseModel):
    texto_respuesta:str | None=None
    correcta:bool | None=None
    vig_respuesta:bool | None=None
    idPregunta:int | None=None

class RespuestaResponse(BaseModel):
    idRespuesta:int
    vig_respuesta:bool
    idPregunta:int

    class Config:
        from_attributes=True