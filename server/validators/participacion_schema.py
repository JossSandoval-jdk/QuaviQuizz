from pydantic import BaseModel
from datetime import time,date

class SalaBase(BaseModel):
    numSala:int
    vig_sala:bool

class SalaCreate(SalaBase):
    clave_acceso:int
    disponibilidad:int #0:Libre/#1:Ocupado/#2:Mantenimiento

class SalaUpdate(BaseModel):
    clave_acceso:int
    disponibilidad:int
    vig_sala:bool

class SalaResponse(BaseModel):
    idSala:int
    vig_sala:bool

    class Config:
        from_attributes=True
    
class FormularioSalaBase(BaseModel):
    idFormulario:int

class FormularioSalaCreate(FormularioSalaBase):
    idSala:int

class FormularioSalaUpdate(BaseModel):
    idFormulario:int| None=None
    idSala:int| None=None

class FormularioSalaResponse(BaseModel):
    idFormularioSala:int

    class Config:
        from_attributes=True

class CompetenciaBase(BaseModel):
    f_registro:date
    h_inicio:time
    idFormularioSala:int

class CompetenciaCreate(CompetenciaBase):
    numParticipante:int
    puntuajeMax:int
    participanteGanador:str

#class CompetenciaUpdate(BaseModel):
#    f_registro:date|None=None
#   h_inicio:time|None=None
#   numParticipante:int
#  puntuajeMax:int
#   participanteGanador:str
#   idFormularioSala:int|None=None

class CompetenciaResponse(BaseModel):
    idCompetencia:int

    class Config:
        from_attributes=True

class ParticipacionBase(BaseModel):
    idRol:int
    idFormularioSala:int
    vig_participacion:bool

class ParticipacionCreate(ParticipacionBase):
    idUsuario:int
    idInvitado:int
    puntuajeTotal:int
    tiempoLogrado:time

class ParticipacionUpdate(BaseModel):
    puntuajeTotal:int|None=None
    tiempoLogrado:time|None=None
    vig_participacion:bool|None=None
    idUsuario:int
    idInvitado:int
    idRol:int|None=None
    idFormularioSala:int|None=None

class ParticipacionResponse(BaseModel):
    idParticipacion:int
    vig_participacion:bool

    class Config:
        from_attributes=True

class DetalleRespuestaBase(BaseModel):
    idParticipacion:int
    idRespuesta:int

class DetalleRespuestaCreate(DetalleRespuestaBase):
    puntuajeObtenido:int
    tiempoElegido:time
    esCorrecto:bool

#class DetalleRespuestaUpdate(BaseModel):
#    puntuajeObtenido:int|None=None 
#    esCorrecto:bool|None=None    
#    tiempoElegido:time|None=None 
#    idRespuesta:int|None=None    
#    idParticipacion:int|None=None  

class DetalleRespuestaResponse(BaseModel):
    idDetalle:int

    class Config:
        from_attributes=True