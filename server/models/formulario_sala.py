from sqlalchemy import Column, Integer,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class FormularioSala(Base):
    __tablename__="FORMULARIO_SALA"
    idFormularioSala=Column(Integer,primary_key=True,index=True)
    idSala=Column(Integer,ForeignKey("SALA.idSala"))
    idFormulario=Column(Integer,ForeignKey("FORMULARIO.idFormulario"))

    sala=relationship("Sala",back_populates="salas_asignadas")
    formulario=relationship("Formulario",back_populates="formularios_asignados")
    competencia=relationship("Competencia",back_populates="formulario_sala",uselist=False)
    participacion=relationship("Participacion",back_populates="formulario_sala")