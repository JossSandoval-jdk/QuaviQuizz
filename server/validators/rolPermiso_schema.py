from pydantic import BaseModel

class UsuarioRolBase(BaseModel):
    idUsuario:int

class UsuarioRolCreate(UsuarioRolBase):
    idRol:int

class UsuarioRolUpdate(BaseModel):
    idRol:int|None=None

class UsuarioRolResponse(BaseModel):
    idUsuario:int
    idRol:int

    class Config:
        from_attributes=True

class RolBase(BaseModel):
    vig_rol:bool

class RolCreate(RolBase):
    nombRol:str

class RolUpdate(BaseModel):
    nombRol:str | None=None
    vig_rol:bool | None=None

class RolResponse(BaseModel):
    idRol:int
    vig_rol:bool

    class Config:
        from_attributes=True

class RolPermisoBase(BaseModel):
    idRol:int

class RolPermisoCreate(UsuarioRolBase):
    idPermiso:int

class RolPermisoUpdate(BaseModel):
    idPermiso:int|None=None

class RolPermisoResponse(BaseModel):
    idPermiso:int
    idRol:int

    class Config:
        from_attributes=True

class PermisoBase(BaseModel):
    nombPermiso:str
    vig_permiso:bool

class PermisoCreate(PermisoBase):
    descripcionPermiso:str
    accionPermiso:str

class PermisoUpdate(BaseModel):
    nombPermiso:str|None=None
    descripcionPermiso:str|None=None
    accionPermiso:str|None=None
    vig_permiso:bool|None=None

class PermisoResponse(BaseModel):
    idPermiso:int
    vig_permiso:bool

    class Config:
        from_atttibutes=True