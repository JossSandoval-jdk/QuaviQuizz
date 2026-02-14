from sqlalchemy import Column,Integer,Time,Boolean,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class DetalleRespuesta(Base):
    __tablename__="DETALLE_RESPUESTA"
    idDetalleRespuesta=Column(Integer,primary_key=True,index=True)
    puntuajeObtenido=Column(Integer,nullable=False)
    tiempoLogrado=Column(Integer,nullable=False)
    esCorrecta=Column(Boolean,nullable=False)
    idParticipacion=Column(Integer,ForeignKey("PARTICIPACION.idParticipacion"))
    idRespuesta=Column(Integer,ForeignKey("RESPUESTA.idRespuesta"))

    participaciones=relationship("Participacion",back_populates="detalle_respuesta")
    respuestas=relationship("Respuesta",back_populates="detalle_respuesta")