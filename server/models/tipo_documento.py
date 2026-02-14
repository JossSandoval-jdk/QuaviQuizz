from sqlalchemy import Column,String,Integer,Boolean
from sqlalchemy.orm import relationship
from server.configs.database import Base

class TipoDocumento(Base):
    __tablename__="TIPO_DOCUMENTO"
    idDocumento=Column(Integer,primary_key=True,index=True)
    nombDocumento=Column(String,nullable=False, index=True)
    vig_documento=Column(Boolean,nullable=False,default=True)
    personas=relationship("Persona",back_populates="tipo_documento")