from sqlalchemy import Column,String,Boolean,ForeignKey,Integer
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Rol(Base):
    __tablename__="ROL"

    idRol=Column(Integer,primary_key=True,index=True)
    nombRol=Column(String,nullable=False,index=True)
    vig_rol=Column(Boolean,nullable=False)
    
    usuarios_asignados=relationship("RolUsuario",back_populates="rol")
    permisos_asignados=relationship("RolPermiso",back_populates="permiso")
    participacion=relationship("Participacion",back_populates="rol")