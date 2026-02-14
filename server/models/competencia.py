from sqlalchemy import Column,Integer,String,Date,Time,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Competencia(Base):
    __tablename__="COMPETENCIA"
    idCompetencia=Column(Integer,primary_key=True,index=True)
    f_registro=Column(Date,nullable=False,index=True)
    h_inicio=Column(Time,nullable=False)
    numParticipante=Column(Integer,nullable=True)
    puntuajeMax=Column(Integer,nullable=True)
    participanteGanador=Column(String,nullable=True)
    idFormularioSala=Column(Integer,ForeignKey("FORMULARIO_SALA.idFormularioSala"))
    
    formulario= relationship("Formulario",back_populates="competencia")