from sqlalchemy import Column,Boolean,Integer,String
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Invitado(Base):
    __tablename__="INVITADO"
    
    idInvitado=Column(Integer,primary_key=True,index=True)
    nombInvitado=Column(String,nullable=False)
    vig_invitado=Column(Boolean,nullable=False,index=True)

    participacion=relationship("Participacion",back_populates="invitado")