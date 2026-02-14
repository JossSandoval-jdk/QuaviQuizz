from sqlalchemy import Column,Integer,String,Boolean
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Categoria(Base):
    __tablename__="CATEGORIA"

    idCategoria=Column(Integer,primary_key=True,index=True)
    nombCategoria=Column(Integer,nullable=False,index=True)
    vig_categoria=Column(Boolean,nullable=False)
    
    formularios=relationship("Formulario",back_populates="categoria")