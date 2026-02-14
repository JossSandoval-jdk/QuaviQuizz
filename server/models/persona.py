from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Persona(Base):
    __tablename__="PERSONA"
    idPersona=Column(Integer,primary_key=True,index=True)
    nombPersona=Column(String,nullable=False)
    apePaterno=Column(String, nullable=False)
    apeMaterno=Column(String,nullable=False)
    sexo=Column(Boolean,nullable=False)
    numDocumento=Column(Integer,nullable=False,index=True)
    direccion=Column(String,nullable=False)
    idDocumento=Column(Integer,ForeignKey("TIPO_DOCUMENTO.idDocumento"),index=True)

    tipo_documento=relationship("TipoDocumento",back_populates="persona")