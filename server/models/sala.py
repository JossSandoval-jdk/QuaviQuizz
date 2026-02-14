from sqlalchemy import Column,String,Integer,Boolean
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Sala(Base):
    __tablename__="SALA"
    idSala=Column(Integer,primary_key=True,index=True)
    numSala=Column(Integer,nullable=False,index=True)
    clave_acceso=Column(Integer,nullable=False,unique=True)
    disponibilidad=Column(Integer,nullable=False,default=0)#0:Disponible/1: Ocupado/2: Mantenimiento
    vig_sala=Column(Boolean,nullable=False,default=True)
    
    salas_asignadas=relationship("FormularioSala",back_populates="sala")