from sqlalchemy import Column,Integer,Boolean,String
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Permiso(Base):
    __tablename__="PERMISO"
    idPermiso=Column(Integer,primary_key=True,index=True)
    nombPermiso=Column(String,nullable=False)
    descripcionPermiso=Column(String, nullable=False)
    accionPermiso=Column(String,nullable=False,index=True)
    vig_permiso=Column(Boolean,nullable=False,default=True)
    
    permisos_asignados=relationship("RolPermiso",back_populates="permiso")
