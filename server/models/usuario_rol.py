from sqlalchemy import Column, Integer,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class UsuarioRol(Base):
    __tablename__="USUARIO_ROL"
    idRolUsu=Column(Integer,primary_key=True,index=True)
    idRol=Column(Integer,ForeignKey("ROL.idRol"))
    idUsuario=Column(Integer,ForeignKey("USUARIO.idUsuario"))

    usuario=relationship("Usuario",back_populates="roles_asignados")
    rol=relationship("Rol",back_populates="usuarios_asignados")