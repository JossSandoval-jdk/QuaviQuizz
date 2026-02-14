from sqlalchemy import Column,Integer,String,Boolean
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Usuario(Base):
    __tablename__ = "USUARIO"

    id = Column(Integer, primary_key=True, index=True)
    alias = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    clave = Column(String, nullable=False)
    vig_usuario = Column(Boolean, default=True,nullable=False)
    
    personas=relationship("Persona",back_populates="usuario",uselist=False)
    formularios_creados=relationship("Formulario",back_populates="usuario")
    roles_asignados=relationship("RolUsuario",back_populates="usuario",cascade="all, delete-orphan")
    participaciones=relationship("Participacion",back_populates="usuario")