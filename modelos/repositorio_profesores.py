import json
import os
from datetime import date

from modelos.profesor import Profesor
from modelos.enums import TituloAcademico, TipoContrato


class RepositorioProfesores:
    """Gestor de persistencia en memoria y JSON para la entidad Profesor."""
    
    def __init__(self, archivo_json: str = "profesores.json"):
        self.archivo_json = archivo_json
        self.profesores: list[Profesor] = []
        self.cargar_datos()

    def _serializar(self, profesor: Profesor) -> dict:
        return {
            "nombre": profesor.nombre,
            "apellido": profesor.apellido,
            "documento_identidad": profesor.documento_identidad,
            "email": profesor.email,
            "fecha_nacimiento": profesor.fecha_nacimiento.isoformat(),
            "codigo_empleado": profesor.codigo_empleado,
            "especialidad": profesor.especialidad,
            "titulo_academico": profesor.titulo_academico,
            "tipo_contrato": profesor.tipo_contrato,
            "telefono": profesor.telefono,
            "direccion": profesor.direccion,
        }

    def _deserializar(self, data: dict) -> Profesor:
        # Convertir la fecha de isoformat a objeto date
        if "fecha_nacimiento" in data:
            data["fecha_nacimiento"] = date.fromisoformat(data["fecha_nacimiento"])
        return Profesor(**data)

    def cargar_datos(self) -> None:
        """Carga los datos desde el archivo JSON si existe."""
        if not os.path.exists(self.archivo_json):
            self.profesores = []
            return
            
        try:
            with open(self.archivo_json, 'r', encoding='utf-8') as f:
                datos = json.load(f)
                self.profesores = [self._deserializar(d) for d in datos]
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            print(f"Error al cargar datos: {e}")
            self.profesores = []

    def guardar_datos(self) -> None:
        """Guarda los profesores actuales en el archivo JSON."""
        datos = [self._serializar(p) for p in self.profesores]
        with open(self.archivo_json, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)

    def obtener_todos(self) -> list[Profesor]:
        """Retorna todos los profesores."""
        return self.profesores

    def obtener_por_codigo(self, codigo_empleado: str) -> Profesor | None:
        """Busca un profesor por su código de empleado."""
        for p in self.profesores:
            if p.codigo_empleado == codigo_empleado:
                return p
        return None

    def agregar(self, profesor: Profesor) -> None:
        """Agrega un nuevo profesor (el código de empleado debe ser único)."""
        if self.obtener_por_codigo(profesor.codigo_empleado) is not None:
            raise ValueError(f"Ya existe un profesor con el código {profesor.codigo_empleado}")
        
        self.profesores.append(profesor)
        self.guardar_datos()

    def actualizar(self, codigo_empleado: str, nuevos_datos: dict) -> None:
        """Actualiza los datos de un profesor existente."""
        profesor = self.obtener_por_codigo(codigo_empleado)
        if not profesor:
            raise ValueError(f"No se encontró un profesor con código {codigo_empleado}")
        
        # Aplicar los nuevos datos al objeto existente
        if "nombre" in nuevos_datos: profesor.nombre = nuevos_datos["nombre"]
        if "apellido" in nuevos_datos: profesor.apellido = nuevos_datos["apellido"]
        if "documento_identidad" in nuevos_datos: profesor.documento_identidad = nuevos_datos["documento_identidad"]
        if "email" in nuevos_datos: profesor.email = nuevos_datos["email"]
        if "fecha_nacimiento" in nuevos_datos: profesor.fecha_nacimiento = nuevos_datos["fecha_nacimiento"]
        if "especialidad" in nuevos_datos: profesor.especialidad = nuevos_datos["especialidad"]
        if "titulo_academico" in nuevos_datos: profesor.titulo_academico = nuevos_datos["titulo_academico"]
        if "tipo_contrato" in nuevos_datos: profesor.tipo_contrato = nuevos_datos["tipo_contrato"]
        if "telefono" in nuevos_datos: profesor.telefono = nuevos_datos["telefono"]
        if "direccion" in nuevos_datos: profesor.direccion = nuevos_datos["direccion"]
        
        self.guardar_datos()

    def eliminar(self, codigo_empleado: str) -> None:
        """Elimina a un profesor por su código."""
        profesor = self.obtener_por_codigo(codigo_empleado)
        if not profesor:
            raise ValueError(f"No se encontró un profesor con código {codigo_empleado}")
        
        self.profesores.remove(profesor)
        self.guardar_datos()
