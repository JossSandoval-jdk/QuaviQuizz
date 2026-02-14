from sqlalchemy import Column,String,Integer,Boolean,Time,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Pregunta(Base):
    __tablename__="PREGUNTA"
    idPregunta=Column(Integer,primary_key=True,index=True)
    enunciado=Column(String,nullable=False)
    puntuajeBase=Column(Integer,nullable=False,default=100)
    duracionPregunta=Column(Time,nullable=False)
    vig_pregunta=Column(Boolean,nullable=False)
    idFormulario=Column(Integer,ForeignKey="FORMULARIO.idFormulario")

    formulario_asignado=relationship("Formulario",back_populates="pregunta")
    respuestas_asignadas=relationship("respuesta",back_populates="respuesta")