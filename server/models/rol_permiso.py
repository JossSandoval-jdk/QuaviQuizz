from sqlalchemy import Column,Integer,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class RolPermiso(Base):
    __tablename__="ROL_PERMISO"
    idRolPermiso=Column(Integer,primary_key=True,index=True)
    idRol=Column(Integer,ForeignKey("ROL.idRol"))
    idPermiso=Column(Integer,ForeignKey("PERMISO.idPermiso"))

    rol=relationship("Rol",back_populates="roles_asignados")
    permiso=relationship("Permiso",back_populates="permisos_asignados")