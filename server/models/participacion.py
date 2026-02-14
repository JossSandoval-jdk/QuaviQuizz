from sqlalchemy import Column,Integer,ForeignKey,Time,Boolean
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Participacion(Base):
    __tablename__="PARTICIPACION"
    idParticipacion=Column(Integer,primary_key=True,index=True)
    puntuajeTotal=Column(Integer,nullable=True)
    tiempoLogrado=Column(Integer,nullable=True)
    vig_participacion=Column(Boolean,nullable=False,default=True)
    idUsuario=Column(Integer,ForeignKey("USUARIO.idUsuario"),nullable=True)
    idInvitado=Column(Integer,ForeignKey("INVITADO.idInvitado",nullable=True))
    idRol=Column(Integer,ForeignKey("ROL.idRol"))
    idFormularioSala=Column(Integer,ForeignKey("FORMULARIO_SALA.idFormularioSala"))

    usuario=relationship("Usuario",back_populates="participacion")
    invitado=relationship("Invitado",back_populates="participacion")
    rol=relationship("Rol",back_populates="participacion")
    formularioSala=relationship("FormularioSala",back_populates="participacion")
    detalle=relationship("DetalleRespuesta",back_populates="participacion")