"""
Sistema de Gestión Universitaria - Demostración
================================================

Este script demuestra el uso de todas las entidades del sistema:
- Creación de periodos, departamentos, aulas y horarios
- Registro de profesores y estudiantes
- Creación de materias y cursos
- Proceso de matrícula e inscripción
- Registro de calificaciones
- Gestión de pagos

Ejecutar: python3 main.py
"""

from datetime import date, time
from decimal import Decimal

from modelos import (
    Estudiante,
    Profesor,
    Departamento,
    Materia,
    Curso,
    Inscripcion,
    Calificacion,
    Aula,
    Horario,
    PeriodoAcademico,
    Matricula,
    ConceptoPago,
    Pago,
)


def separador(titulo: str) -> None:
    """Imprime un separador visual con título."""
    print(f"\n{'=' * 70}")
    print(f"  {titulo}")
    print(f"{'=' * 70}")


def main() -> None:
    """Función principal de demostración del sistema."""

    print("╔══════════════════════════════════════════════════════════════════════╗")
    print("║         SISTEMA DE GESTIÓN UNIVERSITARIA - DEMOSTRACIÓN            ║")
    print("╚══════════════════════════════════════════════════════════════════════╝")

    # ─────────────────────────────────────────────────────────────────
    # 1. CREAR PERIODO ACADÉMICO
    # ─────────────────────────────────────────────────────────────────
    separador("1. PERIODO ACADÉMICO")

    periodo = PeriodoAcademico(
        codigo="2026-I",
        nombre="Primer Semestre 2026",
        fecha_inicio=date(2026, 3, 1),
        fecha_fin=date(2026, 7, 15),
        estado="planificacion"
    )
    periodo.activar()
    print(periodo)

    # ─────────────────────────────────────────────────────────────────
    # 2. CREAR AULAS
    # ─────────────────────────────────────────────────────────────────
    separador("2. AULAS")

    aula_101 = Aula(
        codigo="A-101",
        edificio="Edificio Central",
        capacidad=40,
        tipo="teorica",
        equipamiento=["Proyector", "Pizarra digital", "Aire acondicionado"]
    )

    aula_lab = Aula(
        codigo="L-201",
        edificio="Edificio de Ingeniería",
        capacidad=25,
        tipo="laboratorio",
        equipamiento=["Computadoras", "Proyector", "Software especializado"]
    )

    print(aula_101)
    print(aula_lab)

    # ─────────────────────────────────────────────────────────────────
    # 3. CREAR HORARIOS
    # ─────────────────────────────────────────────────────────────────
    separador("3. HORARIOS")

    horario_lunes = Horario(dia="lunes", hora_inicio=time(8, 0), hora_fin=time(10, 0))
    horario_miercoles = Horario(dia="miercoles", hora_inicio=time(10, 0), hora_fin=time(12, 0))
    horario_viernes = Horario(dia="viernes", hora_inicio=time(14, 0), hora_fin=time(16, 0))

    print(horario_lunes)
    print(horario_miercoles)
    print(horario_viernes)

    # Verificar solapamiento
    horario_conflicto = Horario(dia="lunes", hora_inicio=time(9, 0), hora_fin=time(11, 0))
    print(f"\n¿Se solapan Lunes 8-10 y Lunes 9-11? {horario_lunes.se_solapa_con(horario_conflicto)}")

    # ─────────────────────────────────────────────────────────────────
    # 4. CREAR PROFESORES
    # ─────────────────────────────────────────────────────────────────
    separador("4. PROFESORES")

    prof_garcia = Profesor(
        nombre="Carlos",
        apellido="García López",
        documento_identidad="DOC-001",
        email="carlos.garcia@universidad.edu",
        fecha_nacimiento=date(1975, 5, 15),
        codigo_empleado="PROF-001",
        especialidad="Matemáticas Aplicadas",
        titulo_academico="doctorado",
        tipo_contrato="tiempo_completo",
        telefono="555-0101"
    )

    prof_martinez = Profesor(
        nombre="Ana",
        apellido="Martínez Rivera",
        documento_identidad="DOC-002",
        email="ana.martinez@universidad.edu",
        fecha_nacimiento=date(1980, 8, 22),
        codigo_empleado="PROF-002",
        especialidad="Programación y Algoritmos",
        titulo_academico="maestria",
        tipo_contrato="tiempo_completo",
        telefono="555-0102"
    )

    prof_lopez = Profesor(
        nombre="Roberto",
        apellido="López Hernández",
        documento_identidad="DOC-003",
        email="roberto.lopez@universidad.edu",
        fecha_nacimiento=date(1982, 11, 3),
        codigo_empleado="PROF-003",
        especialidad="Bases de Datos",
        titulo_academico="maestria",
        tipo_contrato="medio_tiempo",
        telefono="555-0103"
    )

    print(prof_garcia)
    print(prof_martinez)
    print(prof_lopez)

    # ─────────────────────────────────────────────────────────────────
    # 5. CREAR DEPARTAMENTO
    # ─────────────────────────────────────────────────────────────────
    separador("5. DEPARTAMENTO")

    depto_sistemas = Departamento(
        codigo="DEP-SIS",
        nombre="Departamento de Ingeniería en Sistemas",
        director=prof_garcia
    )
    depto_sistemas.agregar_profesor(prof_martinez)
    depto_sistemas.agregar_profesor(prof_lopez)

    print(depto_sistemas)

    # ─────────────────────────────────────────────────────────────────
    # 6. CREAR MATERIAS
    # ─────────────────────────────────────────────────────────────────
    separador("6. MATERIAS")

    materia_calculo = Materia(
        codigo="MAT-101",
        nombre="Cálculo Diferencial",
        creditos=5,
        descripcion="Introducción al cálculo diferencial: límites, derivadas y aplicaciones."
    )

    materia_prog = Materia(
        codigo="SIS-101",
        nombre="Programación I",
        creditos=4,
        descripcion="Fundamentos de programación: variables, estructuras de control, funciones."
    )

    materia_bd = Materia(
        codigo="SIS-201",
        nombre="Bases de Datos",
        creditos=4,
        descripcion="Diseño y gestión de bases de datos relacionales.",
        prerequisitos=[materia_prog]
    )

    depto_sistemas.agregar_materia(materia_calculo)
    depto_sistemas.agregar_materia(materia_prog)
    depto_sistemas.agregar_materia(materia_bd)

    print(materia_calculo)
    print(materia_prog)
    print(materia_bd)

    # ─────────────────────────────────────────────────────────────────
    # 7. CREAR CURSOS
    # ─────────────────────────────────────────────────────────────────
    separador("7. CURSOS")

    curso_calculo = Curso(
        codigo_curso="MAT101-A",
        materia=materia_calculo,
        profesor=prof_garcia,
        aula=aula_101,
        horario=horario_lunes,
        periodo=periodo,
        cupo_maximo=35
    )
    prof_garcia.asignar_curso(curso_calculo)

    curso_prog = Curso(
        codigo_curso="SIS101-A",
        materia=materia_prog,
        profesor=prof_martinez,
        aula=aula_lab,
        horario=horario_miercoles,
        periodo=periodo,
        cupo_maximo=25
    )
    prof_martinez.asignar_curso(curso_prog)

    curso_bd = Curso(
        codigo_curso="SIS201-A",
        materia=materia_bd,
        profesor=prof_lopez,
        aula=aula_lab,
        horario=horario_viernes,
        periodo=periodo,
        cupo_maximo=25
    )
    prof_lopez.asignar_curso(curso_bd)

    print(curso_calculo)
    print(curso_prog)
    print(curso_bd)

    # ─────────────────────────────────────────────────────────────────
    # 8. CREAR ESTUDIANTES
    # ─────────────────────────────────────────────────────────────────
    separador("8. ESTUDIANTES")

    est_juan = Estudiante(
        nombre="Juan",
        apellido="Pérez Soto",
        documento_identidad="EST-DOC-001",
        email="juan.perez@estudiante.edu",
        fecha_nacimiento=date(2004, 3, 15),
        matricula="EST-2026-001",
        fecha_ingreso=date(2026, 3, 1),
        carrera="Ingeniería en Sistemas",
        telefono="555-1001"
    )

    est_maria = Estudiante(
        nombre="María",
        apellido="González Ruiz",
        documento_identidad="EST-DOC-002",
        email="maria.gonzalez@estudiante.edu",
        fecha_nacimiento=date(2003, 7, 20),
        matricula="EST-2026-002",
        fecha_ingreso=date(2026, 3, 1),
        carrera="Ingeniería en Sistemas",
        telefono="555-1002"
    )

    print(est_juan)
    print(est_maria)

    # ─────────────────────────────────────────────────────────────────
    # 9. PROCESO DE MATRÍCULA
    # ─────────────────────────────────────────────────────────────────
    separador("9. MATRÍCULA")

    # Matrícula de Juan
    mat_juan = Matricula(
        codigo="MAT-2026I-001",
        estudiante=est_juan,
        periodo=periodo,
        fecha_matricula=date(2026, 2, 20)
    )
    est_juan.agregar_matricula(mat_juan)

    # Inscribir a Juan en cursos
    insc_juan_calculo = Inscripcion(
        codigo="INS-001",
        estudiante=est_juan,
        curso=curso_calculo,
        fecha_inscripcion=date(2026, 2, 20)
    )
    curso_calculo.agregar_inscripcion(insc_juan_calculo)
    mat_juan.agregar_inscripcion(insc_juan_calculo)

    insc_juan_prog = Inscripcion(
        codigo="INS-002",
        estudiante=est_juan,
        curso=curso_prog,
        fecha_inscripcion=date(2026, 2, 20)
    )
    curso_prog.agregar_inscripcion(insc_juan_prog)
    mat_juan.agregar_inscripcion(insc_juan_prog)

    insc_juan_bd = Inscripcion(
        codigo="INS-003",
        estudiante=est_juan,
        curso=curso_bd,
        fecha_inscripcion=date(2026, 2, 20)
    )
    curso_bd.agregar_inscripcion(insc_juan_bd)
    mat_juan.agregar_inscripcion(insc_juan_bd)

    # Calcular costo (costo por crédito: $150)
    costo_por_credito = 150.0
    mat_juan.calcular_costo_total(costo_por_credito)
    mat_juan.activar()

    print(mat_juan)
    print(f"  → Total de créditos inscritos: {mat_juan.obtener_total_creditos()}")
    print(f"  → Costo por crédito: ${costo_por_credito:,.2f}")
    print(f"  → Costo total: ${mat_juan.costo_total:,.2f}")

    # Matrícula de María
    mat_maria = Matricula(
        codigo="MAT-2026I-002",
        estudiante=est_maria,
        periodo=periodo,
        fecha_matricula=date(2026, 2, 21)
    )
    est_maria.agregar_matricula(mat_maria)

    insc_maria_calculo = Inscripcion(
        codigo="INS-004",
        estudiante=est_maria,
        curso=curso_calculo,
        fecha_inscripcion=date(2026, 2, 21)
    )
    curso_calculo.agregar_inscripcion(insc_maria_calculo)
    mat_maria.agregar_inscripcion(insc_maria_calculo)

    insc_maria_prog = Inscripcion(
        codigo="INS-005",
        estudiante=est_maria,
        curso=curso_prog,
        fecha_inscripcion=date(2026, 2, 21)
    )
    curso_prog.agregar_inscripcion(insc_maria_prog)
    mat_maria.agregar_inscripcion(insc_maria_prog)

    mat_maria.calcular_costo_total(costo_por_credito)
    mat_maria.activar()

    print(f"\n{mat_maria}")
    print(f"  → Total de créditos inscritos: {mat_maria.obtener_total_creditos()}")
    print(f"  → Costo total: ${mat_maria.costo_total:,.2f}")

    # ─────────────────────────────────────────────────────────────────
    # 10. REGISTRAR CALIFICACIONES
    # ─────────────────────────────────────────────────────────────────
    separador("10. CALIFICACIONES")

    # Calificaciones de Juan en Cálculo
    insc_juan_calculo.agregar_calificacion(
        Calificacion("parcial", 8.5, 30, date(2026, 4, 15), "Primer Parcial")
    )
    insc_juan_calculo.agregar_calificacion(
        Calificacion("parcial", 7.0, 30, date(2026, 5, 20), "Segundo Parcial")
    )
    insc_juan_calculo.agregar_calificacion(
        Calificacion("tarea", 9.0, 10, date(2026, 5, 1), "Tareas del semestre")
    )
    insc_juan_calculo.agregar_calificacion(
        Calificacion("final", 8.0, 30, date(2026, 6, 10), "Examen Final")
    )

    # Calificaciones de Juan en Programación
    insc_juan_prog.agregar_calificacion(
        Calificacion("parcial", 9.0, 25, date(2026, 4, 10), "Primer Parcial")
    )
    insc_juan_prog.agregar_calificacion(
        Calificacion("proyecto", 9.5, 35, date(2026, 6, 1), "Proyecto Final")
    )
    insc_juan_prog.agregar_calificacion(
        Calificacion("laboratorio", 8.5, 15, date(2026, 5, 15), "Prácticas de Lab")
    )
    insc_juan_prog.agregar_calificacion(
        Calificacion("final", 8.0, 25, date(2026, 6, 5), "Examen Final")
    )

    # Calificaciones de Juan en Bases de Datos
    insc_juan_bd.agregar_calificacion(
        Calificacion("parcial", 7.5, 30, date(2026, 4, 18), "Primer Parcial")
    )
    insc_juan_bd.agregar_calificacion(
        Calificacion("proyecto", 8.5, 40, date(2026, 6, 10), "Proyecto de BD")
    )
    insc_juan_bd.agregar_calificacion(
        Calificacion("final", 7.0, 30, date(2026, 6, 11), "Examen Final")
    )

    # Calificaciones de María en Cálculo
    insc_maria_calculo.agregar_calificacion(
        Calificacion("parcial", 9.0, 30, date(2026, 4, 15), "Primer Parcial")
    )
    insc_maria_calculo.agregar_calificacion(
        Calificacion("parcial", 9.5, 30, date(2026, 5, 20), "Segundo Parcial")
    )
    insc_maria_calculo.agregar_calificacion(
        Calificacion("tarea", 10.0, 10, date(2026, 5, 1), "Tareas del semestre")
    )
    insc_maria_calculo.agregar_calificacion(
        Calificacion("final", 9.0, 30, date(2026, 6, 10), "Examen Final")
    )

    # Calificaciones de María en Programación
    insc_maria_prog.agregar_calificacion(
        Calificacion("parcial", 10.0, 25, date(2026, 4, 10), "Primer Parcial")
    )
    insc_maria_prog.agregar_calificacion(
        Calificacion("proyecto", 9.0, 35, date(2026, 6, 1), "Proyecto Final")
    )
    insc_maria_prog.agregar_calificacion(
        Calificacion("laboratorio", 9.5, 15, date(2026, 5, 15), "Prácticas de Lab")
    )
    insc_maria_prog.agregar_calificacion(
        Calificacion("final", 9.5, 25, date(2026, 6, 5), "Examen Final")
    )

    # Finalizar inscripciones
    insc_juan_calculo.finalizar()
    insc_juan_prog.finalizar()
    insc_juan_bd.finalizar()
    insc_maria_calculo.finalizar()
    insc_maria_prog.finalizar()

    print("--- Calificaciones de Juan ---")
    print(insc_juan_calculo)
    print(insc_juan_prog)
    print(insc_juan_bd)

    print("\n--- Calificaciones de María ---")
    print(insc_maria_calculo)
    print(insc_maria_prog)

    # ─────────────────────────────────────────────────────────────────
    # 11. CONCEPTOS DE PAGO
    # ─────────────────────────────────────────────────────────────────
    separador("11. CONCEPTOS DE PAGO")

    concepto_matricula = ConceptoPago(
        codigo="CP-MAT",
        nombre="Pago de Matrícula",
        descripcion="Pago correspondiente a la matrícula del semestre",
        monto_base=0,  # Se calcula según créditos
        tipo="matricula"
    )

    concepto_laboratorio = ConceptoPago(
        codigo="CP-LAB",
        nombre="Derecho de Laboratorio",
        descripcion="Pago por uso de laboratorios de cómputo",
        monto_base=200.0,
        tipo="laboratorio"
    )

    concepto_biblioteca = ConceptoPago(
        codigo="CP-BIB",
        nombre="Uso de Biblioteca",
        descripcion="Acceso al sistema de biblioteca digital y física",
        monto_base=100.0,
        tipo="biblioteca"
    )

    print(concepto_matricula)
    print(concepto_laboratorio)
    print(concepto_biblioteca)

    # ─────────────────────────────────────────────────────────────────
    # 12. GESTIÓN DE PAGOS
    # ─────────────────────────────────────────────────────────────────
    separador("12. PAGOS")

    # Pagos de Juan
    pago1_juan = Pago(
        numero_recibo="REC-001",
        estudiante=est_juan,
        concepto=concepto_matricula,
        monto=Decimal("1000.0"),
        metodo_pago="transferencia",
        matricula=mat_juan,
        fecha_pago=date(2026, 2, 22),
        referencia="TRF-2026-00001"
    )
    mat_juan.agregar_pago(pago1_juan)
    pago1_juan.aprobar()

    pago2_juan = Pago(
        numero_recibo="REC-002",
        estudiante=est_juan,
        concepto=concepto_matricula,
        monto=Decimal("950.0"),  # Segundo abono para completar matrícula
        metodo_pago="tarjeta",
        matricula=mat_juan,
        fecha_pago=date(2026, 3, 5),
        referencia="TAR-2026-00001"
    )
    mat_juan.agregar_pago(pago2_juan)
    pago2_juan.aprobar()

    pago_lab_juan = Pago(
        numero_recibo="REC-003",
        estudiante=est_juan,
        concepto=concepto_laboratorio,
        monto=Decimal("200.0"),
        metodo_pago="efectivo",
        matricula=mat_juan,
        fecha_pago=date(2026, 3, 1)
    )
    mat_juan.agregar_pago(pago_lab_juan)
    pago_lab_juan.aprobar()

    # Pagos de María
    pago1_maria = Pago(
        numero_recibo="REC-004",
        estudiante=est_maria,
        concepto=concepto_matricula,
        monto=Decimal("1350.0"),  # Pago completo de matrícula
        metodo_pago="transferencia",
        matricula=mat_maria,
        fecha_pago=date(2026, 2, 23),
        referencia="TRF-2026-00002"
    )
    mat_maria.agregar_pago(pago1_maria)
    pago1_maria.aprobar()

    pago_bib_maria = Pago(
        numero_recibo="REC-005",
        estudiante=est_maria,
        concepto=concepto_biblioteca,
        monto=Decimal("100.0"),
        metodo_pago="efectivo",
        matricula=mat_maria,
        fecha_pago=date(2026, 3, 2)
    )
    mat_maria.agregar_pago(pago_bib_maria)
    pago_bib_maria.aprobar()

    print("--- Pagos de Juan ---")
    print(pago1_juan)
    print(pago2_juan)
    print(pago_lab_juan)

    print("\n--- Pagos de María ---")
    print(pago1_maria)
    print(pago_bib_maria)

    # ─────────────────────────────────────────────────────────────────
    # 13. REPORTE FINAL
    # ─────────────────────────────────────────────────────────────────
    separador("13. REPORTE FINAL DEL SISTEMA")

    print("\n" + "─" * 70)
    print("  REPORTE DEL ESTUDIANTE: JUAN PÉREZ SOTO")
    print("─" * 70)
    print(est_juan.info_completa())
    print(f"\n  Estado de Matrícula: {mat_juan.estado.capitalize()}")
    print(f"  Total Pagado: ${mat_juan.obtener_total_pagado():,.2f}")
    print(f"  Saldo Pendiente: ${mat_juan.obtener_saldo_pendiente():,.2f}")
    print(f"  ¿Matrícula pagada? {'Sí' if mat_juan.esta_pagada() else 'No'}")

    print("\n" + "─" * 70)
    print("  REPORTE DEL ESTUDIANTE: MARÍA GONZÁLEZ RUIZ")
    print("─" * 70)
    print(est_maria.info_completa())
    print(f"\n  Estado de Matrícula: {mat_maria.estado.capitalize()}")
    print(f"  Total Pagado: ${mat_maria.obtener_total_pagado():,.2f}")
    print(f"  Saldo Pendiente: ${mat_maria.obtener_saldo_pendiente():,.2f}")
    print(f"  ¿Matrícula pagada? {'Sí' if mat_maria.esta_pagada() else 'No'}")

    print("\n" + "─" * 70)
    print("  REPORTE DEL DEPARTAMENTO")
    print("─" * 70)
    print(depto_sistemas)
    print(f"\n  Carga horaria Prof. García: {prof_garcia.obtener_carga_horaria()} min/semana")
    print(f"  Carga horaria Prof. Martínez: {prof_martinez.obtener_carga_horaria()} min/semana")
    print(f"  Carga horaria Prof. López: {prof_lopez.obtener_carga_horaria()} min/semana")

    print("\n" + "─" * 70)
    print("  ESTADO DE CURSOS")
    print("─" * 70)
    print(curso_calculo)
    print(curso_prog)
    print(curso_bd)

    print(f"\n{'=' * 70}")
    print("  ✅ Demostración completada exitosamente")
    print(f"{'=' * 70}\n")


if __name__ == "__main__":
    main()
