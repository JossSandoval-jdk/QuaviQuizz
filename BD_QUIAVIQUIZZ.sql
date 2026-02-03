-- 

create table DOCUMENTO_IDENTIDAD(
    idDocumento serial primary key,
    nombDocumento varchar(50) not null,
    vig_documento boolean not null
);

create table USUARIO(
    idUsuario serial primary key,
    alias varchar(100) not null,
    email varchar(100) not null,
    clave varchar(20) not null,
    vig_usuario boolean not null
);

create table PERSONA(
    idPersona serial primary key,
    nombPersona varchar(50) not null,
    apePaterno varchar(30) not null,
    apeMaterno varchar(30) not null,
    sexo boolean not null,
    f_nacimiento date not null,
    numDocumento varchar(20) not null,
    direccion varchar(255) not null,
    idUsuario int not null,
    idDocumento int not null,
    constraint fk_persona_usuario foreign key (idUsuario) references USUARIO(idUsuario),
    constraint fk_persona_documento foreign key (idDocumento) references DOCUMENTO_IDENTIDAD(idDocumento)
);

create table INVITADO(
    idInvitado serial primary key,
    aliasInvitado varchar(50) not null,
    vig_invitado boolean not null
);

create table ROL(
    idRol serial primary key,
    nombRol varchar(50) not null,
    vig_rol boolean not null
);

create table PERMISO(
    idPermiso serial primary key,
    nombPermiso varchar(100) not null,
    descripcionPermiso varchar(255) not null,
    accionPermiso varchar(20) not null,
    vig_permiso boolean not null
);

create table USUARIO_ROL(
    idRolUsu serial primary key,
    idRol int not null,
    idUsuario int not null,
    constraint fk_usuario_rol foreign key (idUsuario) references USUARIO(idUsuario),
    constraint fk_rol_usuario foreign key (idRol) references ROL(idRol)
);

create table ROL_PERMISO(
    idRolPermiso serial primary key,
    idRol int not null,
    idPermiso int not null,
    constraint fk_rol_permiso foreign key (idRol) references ROL(idRol),
    constraint fk_permiso_rol foreign key (idPermiso) references PERMISO(idPermiso)
);

create table CATEGORIA(
    idCategoria serial primary key,
    nombCategoria varchar(50) not null,
    vig_categoria boolean not null
);

create table FORMULARIO(
    idFormulario serial primary key,
    titulo varchar(255) not null,
    descripcion varchar(255) not null,
    tipoFormulario boolean not null,
    vig_formulario boolean not null,
    idUsuario int not null,
    idCategoria int not null,
    constraint fk_formulario_usuario foreign key (idUsuario) references USUARIO(idUsuario),
    constraint fk_formulario_categoria foreign key (idCategoria) references CATEGORIA(idCategoria)
);

create table PREGUNTA(
    idPregunta serial primary key,
    enunciado varchar(255) not null,
    puntuajeBase int default 100 not null,
    duracionPregunta time not null,
    vig_pregunta boolean not null,
    idFormulario int not null,
    -- Corregido: FORMULARIO (faltaba la L)
    constraint fk_pregunta_formulario foreign key (idFormulario) references FORMULARIO(idFormulario)
);

create table RESPUESTA(
    idRespuesta serial primary key,
    texto_respuesta varchar(255) not null,
    esCorrecta boolean not null,
    idPregunta int not null,
    constraint fk_respuesta_pregunta foreign key (idPregunta) references PREGUNTA(idPregunta)
);

create table SALA(
    idSala serial primary key,
    numSala int not null,
    clave_acceso int not null unique,
    disponibilidad boolean not null,
    vig_sala boolean not null
);

create table FORMULARIO_SALA(
    idFormularioSala serial primary key,
    idFormulario int not null,
    idSala int not null,
    constraint fk_formulario_sala foreign key (idFormulario) references FORMULARIO(idFormulario),
    constraint fk_sala_formulario foreign key (idSala) references SALA(idSala)
);

create table PARTICIPACION(
    idParticipacion serial primary key,
    puntuajeTotal int not null,
    tiempoLogrado time not null,
    vig_participacion boolean not null,
    idUsuario int,
    idInvitado int,
    idRol int not null,
    idFormularioSala int not null,
    constraint fk_participacion_usuario foreign key (idUsuario) references USUARIO(idUsuario),
    constraint fk_participacion_invitado foreign key (idInvitado) references INVITADO(idInvitado),
    constraint fk_participacion_rol foreign key (idRol) references ROL(idRol),
    constraint fk_participacion_formulario_sala foreign key (idFormularioSala) references FORMULARIO_SALA(idFormularioSala)
);

create table DETALLE_RESPUESTA(
    idDetalleRepuesta serial primary key,
    puntuajeObtenido int not null,
    tiempoLogrado time not null,
    esCorrecta boolean not null,
    idParticipacion int not null,
    idRespuesta int not null,
    constraint fk_detalle_participacion foreign key (idParticipacion) references PARTICIPACION(idParticipacion),
    -- Corregido: foreign (estaba mal escrito)
    constraint fk_detalle_respuesta foreign key (idRespuesta) references RESPUESTA(idRespuesta)
);

create table COMPETENCIA(
    idCompetencia serial primary key,
    f_registro date not null,
    h_inicio time not null,
    numParticipante int not null,
    puntuajeMax int not null,
    participanteGanador varchar(100) not null,
    idFormularioSala int not null,
    constraint fk_competencia_formulario_sala foreign key (idFormularioSala) references FORMULARIO_SALA(idFormularioSala)
);