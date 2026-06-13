import customtkinter as ctk
from tkinter import messagebox
from datetime import date
from typing import Optional

from modelos.profesor import Profesor
from modelos.enums import TituloAcademico, TipoContrato
from modelos.excepciones import DatoInvalidoError
from modelos.repositorio_profesores import RepositorioProfesores

# Configuración básica de apariencia
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"


class AppProfesores(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Gestión de Profesores - Universidad")
        self.geometry("1000x600")
        self.minsize(800, 500)

        # Repositorio
        self.repo = RepositorioProfesores()
        self.profesor_seleccionado: Optional[str] = None  # Guardará el código del profesor seleccionado

        # Configurar grid (1 fila, 2 columnas)
        self.grid_columnconfigure(0, weight=1)  # Panel Izquierdo (Formulario)
        self.grid_columnconfigure(1, weight=1)  # Panel Derecho (Lista)
        self.grid_rowconfigure(0, weight=1)

        self._crear_panel_izquierdo()
        self._crear_panel_derecho()

        # Cargar datos iniciales
        self.actualizar_lista()

    def _crear_panel_izquierdo(self):
        self.frame_izq = ctk.CTkFrame(self, corner_radius=10)
        self.frame_izq.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # Título
        lbl_titulo = ctk.CTkLabel(self.frame_izq, text="Formulario de Profesor", font=ctk.CTkFont(size=20, weight="bold"))
        lbl_titulo.grid(row=0, column=0, columnspan=2, padx=20, pady=(20, 10))

        # Entradas
        self.entradas = {}
        
        campos_texto = [
            ("Código Empleado", "codigo_empleado"),
            ("Nombre", "nombre"),
            ("Apellido", "apellido"),
            ("Documento (ID)", "documento_identidad"),
            ("Email", "email"),
            ("Fecha Nacimiento (YYYY-MM-DD)", "fecha_nacimiento"),
            ("Especialidad", "especialidad"),
            ("Teléfono", "telefono"),
            ("Dirección", "direccion"),
        ]

        # Crear labels y entries dinámicamente
        for i, (label_text, key) in enumerate(campos_texto, start=1):
            ctk.CTkLabel(self.frame_izq, text=label_text).grid(row=i, column=0, padx=20, pady=5, sticky="w")
            entry = ctk.CTkEntry(self.frame_izq, width=200)
            entry.grid(row=i, column=1, padx=20, pady=5, sticky="w")
            self.entradas[key] = entry

        # Combobox Título Académico
        row_idx = len(campos_texto) + 1
        ctk.CTkLabel(self.frame_izq, text="Título Académico").grid(row=row_idx, column=0, padx=20, pady=5, sticky="w")
        self.cb_titulo = ctk.CTkComboBox(self.frame_izq, values=[e.value for e in TituloAcademico], width=200)
        self.cb_titulo.grid(row=row_idx, column=1, padx=20, pady=5, sticky="w")
        
        # Combobox Tipo Contrato
        row_idx += 1
        ctk.CTkLabel(self.frame_izq, text="Tipo Contrato").grid(row=row_idx, column=0, padx=20, pady=5, sticky="w")
        self.cb_contrato = ctk.CTkComboBox(self.frame_izq, values=[e.value for e in TipoContrato], width=200)
        self.cb_contrato.grid(row=row_idx, column=1, padx=20, pady=5, sticky="w")

        # Botones de Acción
        self.frame_botones = ctk.CTkFrame(self.frame_izq, fg_color="transparent")
        self.frame_botones.grid(row=row_idx+1, column=0, columnspan=2, pady=20)

        self.btn_guardar = ctk.CTkButton(self.frame_botones, text="Guardar Nuevo", command=self.guardar_profesor)
        self.btn_guardar.grid(row=0, column=0, padx=10)

        self.btn_actualizar = ctk.CTkButton(self.frame_botones, text="Actualizar", command=self.actualizar_profesor, state="disabled")
        self.btn_actualizar.grid(row=0, column=1, padx=10)

        self.btn_eliminar = ctk.CTkButton(self.frame_botones, text="Eliminar", command=self.eliminar_profesor, fg_color="red", hover_color="darkred", state="disabled")
        self.btn_eliminar.grid(row=0, column=2, padx=10)

        self.btn_limpiar = ctk.CTkButton(self.frame_botones, text="Limpiar", command=self.limpiar_formulario, fg_color="gray")
        self.btn_limpiar.grid(row=1, column=0, columnspan=3, pady=(10, 0))

    def _crear_panel_derecho(self):
        self.frame_der = ctk.CTkFrame(self, corner_radius=10)
        self.frame_der.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.frame_der.grid_rowconfigure(1, weight=1)
        self.frame_der.grid_columnconfigure(0, weight=1)

        lbl_titulo = ctk.CTkLabel(self.frame_der, text="Lista de Profesores", font=ctk.CTkFont(size=20, weight="bold"))
        lbl_titulo.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Usar un ScrollableFrame para emular una lista/tabla
        self.scrollable_frame = ctk.CTkScrollableFrame(self.frame_der)
        self.scrollable_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")

    def _crear_item_lista(self, profesor: Profesor):
        """Crea un pequeño frame de tarjeta para cada profesor en la lista."""
        item_frame = ctk.CTkFrame(self.scrollable_frame, fg_color=("gray85", "gray25"))
        item_frame.pack(fill="x", padx=5, pady=5)
        
        texto = f"[{profesor.codigo_empleado}] {profesor.nombre} {profesor.apellido} - {profesor.especialidad}"
        lbl = ctk.CTkLabel(item_frame, text=texto, anchor="w")
        lbl.pack(side="left", padx=10, pady=10)
        
        btn_seleccionar = ctk.CTkButton(item_frame, text="Ver/Editar", width=80, 
                                        command=lambda p=profesor: self.seleccionar_profesor(p))
        btn_seleccionar.pack(side="right", padx=10, pady=10)

    def actualizar_lista(self):
        """Borra los items actuales y los vuelve a dibujar desde el repositorio."""
        # Destruir widgets hijos
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
            
        profesores = self.repo.obtener_todos()
        for p in profesores:
            self._crear_item_lista(p)

    def limpiar_formulario(self):
        """Vacia las entradas y reinicia el estado."""
        for entry in self.entradas.values():
            entry.delete(0, ctk.END)
        self.cb_titulo.set(TituloAcademico.LICENCIATURA.value)
        self.cb_contrato.set(TipoContrato.TIEMPO_COMPLETO.value)
        
        self.entradas["codigo_empleado"].configure(state="normal")
        self.profesor_seleccionado = None
        self.btn_guardar.configure(state="normal")
        self.btn_actualizar.configure(state="disabled")
        self.btn_eliminar.configure(state="disabled")

    def seleccionar_profesor(self, profesor: Profesor):
        """Carga los datos de un profesor en el formulario."""
        self.limpiar_formulario()
        
        self.profesor_seleccionado = profesor.codigo_empleado
        
        self.entradas["codigo_empleado"].insert(0, profesor.codigo_empleado)
        self.entradas["codigo_empleado"].configure(state="disabled")  # No permitir cambiar el ID
        
        self.entradas["nombre"].insert(0, profesor.nombre)
        self.entradas["apellido"].insert(0, profesor.apellido)
        self.entradas["documento_identidad"].insert(0, profesor.documento_identidad)
        self.entradas["email"].insert(0, profesor.email)
        self.entradas["fecha_nacimiento"].insert(0, profesor.fecha_nacimiento.isoformat())
        self.entradas["especialidad"].insert(0, profesor.especialidad)
        self.entradas["telefono"].insert(0, profesor.telefono)
        self.entradas["direccion"].insert(0, profesor.direccion)
        
        self.cb_titulo.set(profesor.titulo_academico)
        self.cb_contrato.set(profesor.tipo_contrato)
        
        self.btn_guardar.configure(state="disabled")
        self.btn_actualizar.configure(state="normal")
        self.btn_eliminar.configure(state="normal")

    def _obtener_datos_formulario(self) -> dict:
        """Lee los datos del formulario y retorna un dict. Retorna None si hay error."""
        try:
            # Parsear fecha
            str_fecha = self.entradas["fecha_nacimiento"].get().strip()
            if not str_fecha:
                raise DatoInvalidoError("La fecha de nacimiento es obligatoria.")
            try:
                fecha_nac = date.fromisoformat(str_fecha)
            except ValueError:
                raise DatoInvalidoError("Formato de fecha inválido. Use YYYY-MM-DD.")

            return {
                "codigo_empleado": self.entradas["codigo_empleado"].get().strip(),
                "nombre": self.entradas["nombre"].get().strip(),
                "apellido": self.entradas["apellido"].get().strip(),
                "documento_identidad": self.entradas["documento_identidad"].get().strip(),
                "email": self.entradas["email"].get().strip(),
                "fecha_nacimiento": fecha_nac,
                "especialidad": self.entradas["especialidad"].get().strip(),
                "telefono": self.entradas["telefono"].get().strip(),
                "direccion": self.entradas["direccion"].get().strip(),
                "titulo_academico": self.cb_titulo.get(),
                "tipo_contrato": self.cb_contrato.get()
            }
        except (ValueError, DatoInvalidoError) as e:
            messagebox.showerror("Error de Validación", str(e))
            return None

    def guardar_profesor(self):
        datos = self._obtener_datos_formulario()
        if not datos:
            return
            
        try:
            nuevo_profesor = Profesor(**datos)
            self.repo.agregar(nuevo_profesor)
            messagebox.showinfo("Éxito", "Profesor registrado correctamente.")
            self.limpiar_formulario()
            self.actualizar_lista()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar:\n{str(e)}")

    def actualizar_profesor(self):
        if not self.profesor_seleccionado:
            return
            
        datos = self._obtener_datos_formulario()
        if not datos:
            return
            
        try:
            self.repo.actualizar(self.profesor_seleccionado, datos)
            messagebox.showinfo("Éxito", "Profesor actualizado correctamente.")
            self.limpiar_formulario()
            self.actualizar_lista()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar:\n{str(e)}")

    def eliminar_profesor(self):
        if not self.profesor_seleccionado:
            return
            
        respuesta = messagebox.askyesno("Confirmar", f"¿Estás seguro de eliminar al profesor {self.profesor_seleccionado}?")
        if respuesta:
            try:
                self.repo.eliminar(self.profesor_seleccionado)
                messagebox.showinfo("Éxito", "Profesor eliminado correctamente.")
                self.limpiar_formulario()
                self.actualizar_lista()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{str(e)}")


if __name__ == "__main__":
    app = AppProfesores()
    app.mainloop()
