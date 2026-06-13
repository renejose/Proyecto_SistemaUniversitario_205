import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, time

from modelos.curso import Curso
from modelos.materia import Materia
from modelos.profesor import Profesor
from modelos.aula import Aula
from modelos.horario import Horario
from modelos.periodo_academico import PeriodoAcademico

class AppCursoCRUD(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding="10")
        self.parent = parent
        
        # Almacenamiento local para los cursos ya que no hay clase fachada
        self.cursos_registrados = {}
        
        # Crear objetos dummy para satisfacer las dependencias de Curso
        self.periodo_dummy = PeriodoAcademico("2026-I", "Primer Semestre 2026", date(2026, 3, 1), date(2026, 7, 15), "activo")
        self.materia_dummy = Materia("MAT-101", "Matemáticas Básicas", 4, "Materia de prueba")
        self.profesor_dummy = Profesor("Juan", "Pérez", "DOC-001", "juan@test.com", date(1980, 1, 1), "PROF-001", "Matemáticas", "maestria", "tiempo_completo", "555-0000")
        self.aula_dummy = Aula("A-101", "Edificio Central", 40, "teorica", [])
        self.horario_dummy = Horario("lunes", time(8, 0), time(10, 0))
        
        # Configurar grid
        self.columnconfigure(1, weight=1)
        self.rowconfigure(1, weight=1)
        
        # Variables de control
        self.var_codigo = tk.StringVar()
        self.var_cupo = tk.IntVar(value=30)
        
        self.setup_ui()
        self.actualizar_tabla()
        
    def setup_ui(self):
        # ── Formulario ──
        frame_form = ttk.LabelFrame(self, text="Datos del Curso (simplificado)", padding="10")
        frame_form.grid(row=0, column=0, sticky="ew", padx=5, pady=5, columnspan=2)
        frame_form.columnconfigure(1, weight=1)
        
        ttk.Label(frame_form, text="Código del Curso:").grid(row=0, column=0, sticky="w", pady=2)
        self.entry_codigo = ttk.Entry(frame_form, textvariable=self.var_codigo)
        self.entry_codigo.grid(row=0, column=1, sticky="ew", pady=2)
        
        ttk.Label(frame_form, text="Cupo Máximo:").grid(row=1, column=0, sticky="w", pady=2)
        ttk.Entry(frame_form, textvariable=self.var_cupo).grid(row=1, column=1, sticky="ew", pady=2)
        
        ttk.Label(frame_form, text="Nota: Los demás datos (Materia, Profesor, Aula, Horario) son generados por defecto.", foreground="gray").grid(row=2, column=0, columnspan=2, sticky="w", pady=5)
        
        # ── Botones ──
        frame_btn = ttk.Frame(self)
        frame_btn.grid(row=1, column=0, sticky="ew", padx=5, pady=5, columnspan=2)
        
        ttk.Button(frame_btn, text="Crear", command=self.crear_curso).pack(side="left", padx=2)
        ttk.Button(frame_btn, text="Actualizar", command=self.actualizar_curso).pack(side="left", padx=2)
        ttk.Button(frame_btn, text="Eliminar", command=self.eliminar_curso).pack(side="left", padx=2)
        ttk.Button(frame_btn, text="Limpiar", command=self.limpiar_form).pack(side="left", padx=2)
        
        # ── Tabla ──
        frame_tabla = ttk.LabelFrame(self, text="Lista de Cursos", padding="10")
        frame_tabla.grid(row=2, column=0, sticky="nsew", padx=5, pady=5, columnspan=2)
        self.rowconfigure(2, weight=1)
        
        columnas = ("codigo", "materia", "profesor", "cupo", "inscritos")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", selectmode="browse")
        
        self.tabla.heading("codigo", text="Código")
        self.tabla.heading("materia", text="Materia")
        self.tabla.heading("profesor", text="Profesor")
        self.tabla.heading("cupo", text="Cupo Máx.")
        self.tabla.heading("inscritos", text="Inscritos")
        
        self.tabla.column("codigo", width=100)
        self.tabla.column("materia", width=150)
        self.tabla.column("profesor", width=150)
        self.tabla.column("cupo", width=80, anchor="center")
        self.tabla.column("inscritos", width=80, anchor="center")
        
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        
        self.tabla.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar_curso)
        
    def limpiar_form(self):
        self.var_codigo.set("")
        self.var_cupo.set(30)
        self.entry_codigo.config(state="normal")
        self.tabla.selection_remove(self.tabla.selection())

    def crear_curso(self):
        try:
            codigo = self.var_codigo.get().strip()
            cupo = self.var_cupo.get()
            
            if not codigo:
                raise ValueError("El código es obligatorio.")
            if codigo in self.cursos_registrados:
                raise ValueError(f"Ya existe un curso con el código '{codigo}'.")
                
            nuevo_curso = Curso(
                codigo_curso=codigo,
                materia=self.materia_dummy,
                profesor=self.profesor_dummy,
                aula=self.aula_dummy,
                horario=self.horario_dummy,
                periodo=self.periodo_dummy,
                cupo_maximo=cupo
            )
            
            self.cursos_registrados[codigo] = nuevo_curso
            messagebox.showinfo("Éxito", f"Curso '{codigo}' creado correctamente.")
            self.limpiar_form()
            self.actualizar_tabla()
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except tk.TclError:
            messagebox.showerror("Error", "El cupo debe ser un número entero.")

    def seleccionar_curso(self, event):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
            
        item = self.tabla.item(seleccion[0])
        codigo = item["values"][0]
        
        curso = self.cursos_registrados.get(codigo)
        if curso:
            self.entry_codigo.config(state="normal")
            self.var_codigo.set(curso.codigo_curso)
            self.var_cupo.set(curso.cupo_maximo)
            self.entry_codigo.config(state="disabled")

    def actualizar_curso(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un curso para actualizar.")
            return
            
        try:
            codigo = self.var_codigo.get().strip()
            cupo = self.var_cupo.get()
            
            curso = self.cursos_registrados.get(codigo)
            if not curso:
                raise ValueError(f"No se encontró el curso '{codigo}'.")
                
            curso.cupo_maximo = cupo
            
            messagebox.showinfo("Éxito", f"Curso '{codigo}' actualizado correctamente.")
            self.limpiar_form()
            self.actualizar_tabla()
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except tk.TclError:
            messagebox.showerror("Error", "El cupo debe ser un número entero.")

    def eliminar_curso(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un curso para eliminar.")
            return
            
        codigo = self.tabla.item(seleccion[0])["values"][0]
        
        if messagebox.askyesno("Confirmar", f"¿Está seguro de eliminar el curso '{codigo}'?"):
            curso = self.cursos_registrados.get(codigo)
            if curso and curso.obtener_cantidad_inscritos() > 0:
                messagebox.showerror("Error", "No se puede eliminar un curso con inscritos.")
                return
                
            if codigo in self.cursos_registrados:
                del self.cursos_registrados[codigo]
                messagebox.showinfo("Éxito", f"Curso '{codigo}' eliminado.")
                self.limpiar_form()
                self.actualizar_tabla()

    def actualizar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
            
        for codigo, curso in self.cursos_registrados.items():
            self.tabla.insert("", "end", values=(
                curso.codigo_curso,
                curso.materia.nombre,
                curso.profesor.nombre_completo,
                curso.cupo_maximo,
                curso.obtener_cantidad_inscritos()
            ))

def main():
    root = tk.Tk()
    root.title("Gestión de Cursos - CRUD")
    root.geometry("650x400")
    
    app = AppCursoCRUD(root)
    app.pack(fill="both", expand=True)
    
    # Cargar datos de prueba
    app.var_codigo.set("MAT101-A")
    app.var_cupo.set(35)
    app.crear_curso()
    
    root.mainloop()

if __name__ == "__main__":
    main()
