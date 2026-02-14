from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Respuesta(Base):
    __tablename__="RESPUESTA"
    idRepuesta=Column(Integer,primary_key=True,index=True)
    texto_respuesta=Column(String,nullable=False)
    correcta=Column(Boolean,nullable=False)#True:Correcta/False:Incorrecta
    idPregunta=Column(Integer,ForeignKey("PREGUNTA.idPregunta"))

    pregunta=relationship("Pregunta",back_populates="respuesta")
    detalle=relationship("DetalleRespuesta",back_populates="respuesta")