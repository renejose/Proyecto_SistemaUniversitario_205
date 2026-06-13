"""
Interfaz Gráfica CRUD para la entidad Aula.
============================================

Permite crear, leer, actualizar y eliminar aulas
con validación de datos integrada.

Ejecutar: python3 gui_aula.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
from modelos.aula import Aula


class AulaApp:
    """Aplicación GUI para gestionar aulas (CRUD)."""

    # ── Paleta de colores moderna ──
    BG_DARK = "#1e1e2e"
    BG_CARD = "#2a2a3d"
    BG_INPUT = "#363650"
    FG_TEXT = "#cdd6f4"
    FG_LABEL = "#a6adc8"
    FG_TITLE = "#f5c2e7"
    ACCENT_BLUE = "#89b4fa"
    ACCENT_GREEN = "#a6e3a1"
    ACCENT_RED = "#f38ba8"
    ACCENT_YELLOW = "#f9e2af"
    ACCENT_MAUVE = "#cba6f7"
    BORDER_COLOR = "#45475a"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("🏫 Gestión de Aulas — Sistema Universitario")
        self.root.geometry("1100x720")
        self.root.configure(bg=self.BG_DARK)
        self.root.minsize(900, 600)

        # Almacén de aulas (diccionario código → Aula)
        self._aulas: dict[str, Aula] = {}

        # Variable para saber si estamos editando
        self._editando: str | None = None

        self._crear_estilos()
        self._crear_widgets()
        self._cargar_datos_ejemplo()

    # ──────────────────────────────────────────────
    # Estilos ttk
    # ──────────────────────────────────────────────
    def _crear_estilos(self) -> None:
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Treeview
        self.style.configure(
            "Custom.Treeview",
            background=self.BG_CARD,
            foreground=self.FG_TEXT,
            fieldbackground=self.BG_CARD,
            borderwidth=0,
            rowheight=32,
            font=("Segoe UI", 11),
        )
        self.style.configure(
            "Custom.Treeview.Heading",
            background=self.BG_INPUT,
            foreground=self.ACCENT_BLUE,
            font=("Segoe UI", 11, "bold"),
            borderwidth=0,
        )
        self.style.map(
            "Custom.Treeview",
            background=[("selected", self.ACCENT_MAUVE)],
            foreground=[("selected", self.BG_DARK)],
        )

        # Scrollbar
        self.style.configure(
            "Custom.Vertical.TScrollbar",
            background=self.BORDER_COLOR,
            troughcolor=self.BG_CARD,
            borderwidth=0,
            arrowsize=14,
        )

    # ──────────────────────────────────────────────
    # Construcción de la interfaz
    # ──────────────────────────────────────────────
    def _crear_widgets(self) -> None:
        # ── Título principal ──
        header = tk.Frame(self.root, bg=self.BG_DARK, pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🏫  Gestión de Aulas",
            font=("Segoe UI", 22, "bold"),
            bg=self.BG_DARK,
            fg=self.FG_TITLE,
        ).pack(side="left", padx=20)

        tk.Label(
            header,
            text="CRUD · Sistema Universitario",
            font=("Segoe UI", 11),
            bg=self.BG_DARK,
            fg=self.FG_LABEL,
        ).pack(side="left", padx=8)

        # ── Contenedor principal (dividido en izquierda y derecha) ──
        main_frame = tk.Frame(self.root, bg=self.BG_DARK)
        main_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        # --- Panel izquierdo: Tabla ---
        left_panel = tk.Frame(main_frame, bg=self.BG_CARD, bd=0, highlightthickness=1,
                              highlightbackground=self.BORDER_COLOR)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 8))

        # Título del panel
        tk.Label(
            left_panel, text="📋  Lista de Aulas",
            font=("Segoe UI", 13, "bold"), bg=self.BG_CARD, fg=self.FG_TEXT,
            anchor="w", padx=14, pady=10,
        ).pack(fill="x")

        # Barra de búsqueda
        search_frame = tk.Frame(
            left_panel,
            bg=self.BG_CARD,
            padx=14
        )
        search_frame.pack(fill="x", pady=(0, 8))

        tk.Label(search_frame, text="🔍", font=("Segoe UI", 12),
                 bg=self.BG_CARD, fg=self.FG_LABEL).pack(side="left")
        self.var_busqueda = tk.StringVar()
        self.var_busqueda.trace_add("write", lambda *_: self._filtrar_tabla())
        search_entry = tk.Entry(
            search_frame, textvariable=self.var_busqueda,
            font=("Segoe UI", 11), bg=self.BG_INPUT, fg=self.FG_TEXT,
            insertbackground=self.FG_TEXT, bd=0, highlightthickness=1,
            highlightbackground=self.BORDER_COLOR, highlightcolor=self.ACCENT_BLUE,
        )
        search_entry.pack(side="left", fill="x", expand=True, padx=(6, 0), ipady=5)

        # Treeview
        tree_frame = tk.Frame(left_panel, bg=self.BG_CARD)
        tree_frame.pack(fill="both", expand=True, padx=14, pady=(0, 10))

        columns = ("codigo", "edificio", "capacidad", "tipo", "equipamiento")
        self.tree = ttk.Treeview(
            tree_frame, columns=columns, show="headings",
            style="Custom.Treeview", selectmode="browse",
        )

        self.tree.heading("codigo", text="Código")
        self.tree.heading("edificio", text="Edificio")
        self.tree.heading("capacidad", text="Capacidad")
        self.tree.heading("tipo", text="Tipo")
        self.tree.heading("equipamiento", text="Equipamiento")

        self.tree.column("codigo", width=80, minwidth=60)
        self.tree.column("edificio", width=160, minwidth=100)
        self.tree.column("capacidad", width=80, minwidth=60, anchor="center")
        self.tree.column("tipo", width=100, minwidth=80)
        self.tree.column("equipamiento", width=200, minwidth=120)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical",
                                  command=self.tree.yview, style="Custom.Vertical.TScrollbar")
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self._on_seleccion)

        # Contador de registros
        self.lbl_contador = tk.Label(
            left_panel,
            text="0 aulas registradas",
            font=("Segoe UI", 10),
            bg=self.BG_CARD,
            fg=self.FG_LABEL,
            anchor="w",
            padx=14,
            pady=8
        )

        self.lbl_contador.pack(fill="x", pady=(0, 8))

        # --- Panel derecho: Formulario ---
        right_panel = tk.Frame(main_frame, bg=self.BG_CARD, bd=0, width=360,
                               highlightthickness=1, highlightbackground=self.BORDER_COLOR)
        right_panel.pack(side="right", fill="y", padx=(8, 0))
        right_panel.pack_propagate(False)

        # Título del formulario
        self.lbl_form_titulo = tk.Label(
            right_panel, text="➕  Nueva Aula",
            font=("Segoe UI", 13, "bold"), bg=self.BG_CARD, fg=self.ACCENT_GREEN,
            anchor="w", padx=14, pady=10,
        )
        self.lbl_form_titulo.pack(fill="x")

        form_container = tk.Frame(right_panel, bg=self.BG_CARD, padx=14)
        form_container.pack(fill="both", expand=True)

        # Campos del formulario
        self.var_codigo = tk.StringVar()
        self.var_edificio = tk.StringVar()
        self.var_capacidad = tk.StringVar()
        self.var_tipo = tk.StringVar(value="teorica")
        self.var_equipamiento = tk.StringVar()

        campos = [
            ("Código *", self.var_codigo, "entry", "Ej: A-101"),
            ("Edificio *", self.var_edificio, "entry", "Ej: Edificio Central"),
            ("Capacidad *", self.var_capacidad, "entry", "Ej: 40"),
            ("Tipo *", self.var_tipo, "combo", None),
            ("Equipamiento", self.var_equipamiento, "entry", "Separar con comas"),
        ]

        self._entries: dict[str, tk.Widget] = {}

        for label_text, var, tipo, placeholder in campos:
            tk.Label(
                form_container, text=label_text,
                font=("Segoe UI", 10, "bold"), bg=self.BG_CARD, fg=self.FG_LABEL,
                anchor="w",
            ).pack(fill="x", pady=(10, 2))

            if tipo == "combo":
                widget = ttk.Combobox(
                    form_container, textvariable=var,
                    values=list(Aula.TIPOS_VALIDOS),
                    state="readonly", font=("Segoe UI", 11),
                )
                widget.pack(fill="x", ipady=4)
            else:
                widget = tk.Entry(
                    form_container, textvariable=var,
                    font=("Segoe UI", 11), bg=self.BG_INPUT, fg=self.FG_TEXT,
                    insertbackground=self.FG_TEXT, bd=0,
                    highlightthickness=1, highlightbackground=self.BORDER_COLOR,
                    highlightcolor=self.ACCENT_BLUE,
                )
                widget.pack(fill="x", ipady=5)
                if placeholder:
                    self._add_placeholder(widget, var, placeholder)

            self._entries[label_text] = widget

        # ── Botones de acción ──
        btn_frame = tk.Frame(right_panel, bg=self.BG_CARD, padx=14, pady=16)
        btn_frame.pack(fill="x", side="bottom")

        # Botón Guardar / Crear
        self.btn_guardar = tk.Button(
            btn_frame, text="💾  Crear Aula", font=("Segoe UI", 11, "bold"),
            bg=self.ACCENT_GREEN, fg=self.BG_DARK, activebackground="#77d590",
            activeforeground=self.BG_DARK, bd=0, cursor="hand2",
            command=self._guardar_aula,
        )
        self.btn_guardar.pack(fill="x", ipady=8, pady=(0, 6))

        # Botón Eliminar
        self.btn_eliminar = tk.Button(
            btn_frame, text="🗑️  Eliminar", font=("Segoe UI", 11, "bold"),
            bg=self.ACCENT_RED, fg=self.BG_DARK, activebackground="#e07090",
            activeforeground=self.BG_DARK, bd=0, cursor="hand2",
            command=self._eliminar_aula, state="disabled",
        )
        self.btn_eliminar.pack(fill="x", ipady=8, pady=(0, 6))

        # Botón Limpiar
        self.btn_limpiar = tk.Button(
            btn_frame, text="🔄  Limpiar / Nuevo", font=("Segoe UI", 11),
            bg=self.BORDER_COLOR, fg=self.FG_TEXT, activebackground="#555570",
            activeforeground=self.FG_TEXT, bd=0, cursor="hand2",
            command=self._limpiar_formulario,
        )
        self.btn_limpiar.pack(fill="x", ipady=6)

    # ──────────────────────────────────────────────
    # Placeholder para campos de texto
    # ──────────────────────────────────────────────
    @staticmethod
    def _add_placeholder(entry: tk.Entry, var: tk.StringVar, text: str) -> None:
        """Añade texto placeholder a un Entry."""
        def on_focus_in(_event: tk.Event) -> None:
            if entry.cget("fg") == "#6c7086":
                var.set("")
                entry.config(fg="#cdd6f4")

        def on_focus_out(_event: tk.Event) -> None:
            if not var.get().strip():
                var.set(text)
                entry.config(fg="#6c7086")

        var.set(text)
        entry.config(fg="#6c7086")
        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    # ──────────────────────────────────────────────
    # CRUD — Crear / Actualizar
    # ──────────────────────────────────────────────
    def _guardar_aula(self) -> None:
        """Crea o actualiza un aula según el estado del formulario."""
        codigo = self.var_codigo.get().strip()
        edificio = self.var_edificio.get().strip()
        capacidad_str = self.var_capacidad.get().strip()
        tipo = self.var_tipo.get().strip()
        equipamiento_str = self.var_equipamiento.get().strip()

        # Limpiar placeholders
        placeholders = {"Ej: A-101", "Ej: Edificio Central", "Ej: 40", "Separar con comas"}
        if codigo in placeholders:
            codigo = ""
        if edificio in placeholders:
            edificio = ""
        if capacidad_str in placeholders:
            capacidad_str = ""
        if equipamiento_str in placeholders:
            equipamiento_str = ""

        # Validaciones
        errores: list[str] = []
        if not codigo:
            errores.append("• El código es obligatorio.")
        if not edificio:
            errores.append("• El edificio es obligatorio.")
        if not capacidad_str:
            errores.append("• La capacidad es obligatoria.")
        else:
            try:
                capacidad = int(capacidad_str)
                if capacidad <= 0:
                    errores.append("• La capacidad debe ser mayor a 0.")
            except ValueError:
                errores.append("• La capacidad debe ser un número entero.")
                capacidad = 0

        if not tipo or tipo not in Aula.TIPOS_VALIDOS:
            errores.append(f"• Tipo no válido. Opciones: {', '.join(Aula.TIPOS_VALIDOS)}")

        if errores:
            messagebox.showwarning("Validación", "\n".join(errores))
            return

        # Parsear equipamiento
        equipamiento = [e.strip() for e in equipamiento_str.split(",") if e.strip()] if equipamiento_str else []

        # ¿Estamos editando o creando?
        if self._editando:
            # Actualizar
            aula = self._aulas[self._editando]
            # Si cambia el código, verificar duplicados
            if codigo != self._editando and codigo in self._aulas:
                messagebox.showerror("Error", f"Ya existe un aula con código '{codigo}'.")
                return

            # Remover con código viejo y re-insertar con nuevo
            del self._aulas[self._editando]
            try:
                aula.codigo = codigo
                aula.edificio = edificio
                aula.capacidad = capacidad
                aula.tipo = tipo
                aula._equipamiento = equipamiento
            except ValueError as e:
                # Restaurar
                self._aulas[self._editando] = aula
                messagebox.showerror("Error de validación", str(e))
                return

            self._aulas[codigo] = aula
            messagebox.showinfo("Actualizado", f"Aula '{codigo}' actualizada correctamente. ✅")
        else:
            # Crear
            if codigo in self._aulas:
                messagebox.showerror("Error", f"Ya existe un aula con código '{codigo}'.")
                return
            try:
                nueva_aula = Aula(
                    codigo=codigo,
                    edificio=edificio,
                    capacidad=capacidad,
                    tipo=tipo,
                    equipamiento=equipamiento,
                )
            except ValueError as e:
                messagebox.showerror("Error de validación", str(e))
                return

            self._aulas[codigo] = nueva_aula
            messagebox.showinfo("Creado", f"Aula '{codigo}' creada exitosamente. ✅")

        self._refrescar_tabla()
        self._limpiar_formulario()

    # ──────────────────────────────────────────────
    # CRUD — Leer (seleccionar de la tabla)
    # ──────────────────────────────────────────────
    def _on_seleccion(self, _event: tk.Event) -> None:
        """Al seleccionar una fila, carga los datos en el formulario para editar."""
        seleccion = self.tree.selection()
        if not seleccion:
            return

        item = self.tree.item(seleccion[0])
        valores = item["values"]

        codigo = str(valores[0])
        if codigo not in self._aulas:
            return

        aula = self._aulas[codigo]

        # Rellenar formulario
        self.var_codigo.set(aula.codigo)
        self.var_edificio.set(aula.edificio)
        self.var_capacidad.set(str(aula.capacidad))
        self.var_tipo.set(aula.tipo)
        self.var_equipamiento.set(", ".join(aula.equipamiento))

        # Cambiar colores de los entries para no confundir con placeholder
        for key, widget in self._entries.items():
            if isinstance(widget, tk.Entry):
                widget.config(fg=self.FG_TEXT)

        # Modo edición
        self._editando = codigo
        self.lbl_form_titulo.config(text="✏️  Editar Aula", fg=self.ACCENT_YELLOW)
        self.btn_guardar.config(text="💾  Actualizar Aula", bg=self.ACCENT_YELLOW)
        self.btn_eliminar.config(state="normal")

    # ──────────────────────────────────────────────
    # CRUD — Eliminar
    # ──────────────────────────────────────────────
    def _eliminar_aula(self) -> None:
        """Elimina el aula seleccionada con confirmación."""
        if not self._editando:
            messagebox.showinfo("Info", "Seleccione un aula de la tabla para eliminar.")
            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Está seguro de eliminar el aula '{self._editando}'?\n\nEsta acción no se puede deshacer.",
        )
        if confirmar:
            del self._aulas[self._editando]
            messagebox.showinfo("Eliminado", f"Aula '{self._editando}' eliminada. 🗑️")
            self._refrescar_tabla()
            self._limpiar_formulario()

    # ──────────────────────────────────────────────
    # Helpers
    # ──────────────────────────────────────────────
    def _refrescar_tabla(self) -> None:
        """Reconstruye la tabla con los datos actuales."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        filtro = self.var_busqueda.get().strip().lower()

        count = 0
        for aula in self._aulas.values():
            equipo_str = ", ".join(aula.equipamiento) if aula.equipamiento else "—"
            texto_completo = f"{aula.codigo} {aula.edificio} {aula.tipo} {equipo_str}".lower()

            if filtro and filtro not in texto_completo:
                continue

            self.tree.insert("", "end", values=(
                aula.codigo,
                aula.edificio,
                aula.capacidad,
                aula.tipo.capitalize(),
                equipo_str,
            ))
            count += 1

        total = len(self._aulas)
        if filtro:
            self.lbl_contador.config(text=f"{count} de {total} aulas mostradas")
        else:
            self.lbl_contador.config(text=f"{total} aula{'s' if total != 1 else ''} registrada{'s' if total != 1 else ''}")

    def _filtrar_tabla(self) -> None:
        """Refresca la tabla aplicando el filtro de búsqueda."""
        self._refrescar_tabla()

    def _limpiar_formulario(self) -> None:
        """Limpia todos los campos y vuelve al modo de creación."""
        self._editando = None

        self.var_codigo.set("")
        self.var_edificio.set("")
        self.var_capacidad.set("")
        self.var_tipo.set("teorica")
        self.var_equipamiento.set("")

        self.lbl_form_titulo.config(text="➕  Nueva Aula", fg=self.ACCENT_GREEN)
        self.btn_guardar.config(text="💾  Crear Aula", bg=self.ACCENT_GREEN)
        self.btn_eliminar.config(state="disabled")

        # Deseleccionar en la tabla
        for sel in self.tree.selection():
            self.tree.selection_remove(sel)

    def _cargar_datos_ejemplo(self) -> None:
        """Carga algunos datos de ejemplo para demostración."""
        ejemplos = [
            Aula("A-101", "Edificio Central", 40, "teorica",
                 ["Proyector", "Pizarra digital", "Aire acondicionado"]),
            Aula("L-201", "Edificio de Ingeniería", 25, "laboratorio",
                 ["Computadoras", "Proyector", "Software especializado"]),
            Aula("AUD-01", "Edificio Principal", 200, "auditorio",
                 ["Sistema de sonido", "Proyector 4K", "Micrófono inalámbrico"]),
            Aula("T-301", "Edificio de Artes", 30, "taller",
                 ["Mesas de trabajo", "Herramientas básicas"]),
            Aula("SC-101", "Edificio de Cómputo", 35, "sala_computo",
                 ["30 PCs", "Proyector", "Impresora láser"]),
        ]
        for aula in ejemplos:
            self._aulas[aula.codigo] = aula

        self._refrescar_tabla()


def main() -> None:
    """Punto de entrada de la aplicación."""
    root = tk.Tk()
    AulaApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
