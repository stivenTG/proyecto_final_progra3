from datos_malla import MATERIAS, MAX_CREDITOS_SEMESTRE

def obtener_disponibles(aprobadas):
    """Retorna los códigos de materias no vistas cuyos prerrequisitos ya fueron aprobados."""
    disponibles = []
    for cod, info in MATERIAS.items():
        if cod not in aprobadas:
            if all(p in aprobadas for p in info["prereq"]):
                disponibles.append(cod)
    return disponibles

def _ejecutar_simulacion(max_creditos, criterio_orden):
    """Motor general para simular semestre a semestre según el perfil del estudiante."""
    aprobadas = set()
    historial_semestres = []
    semestre_actual = 1

    while len(aprobadas) < len(MATERIAS):
        disponibles = obtener_disponibles(aprobadas)
        disponibles.sort(key=criterio_orden)

        matriculadas_sem = []
        creditos_sem = 0

        for cod in disponibles:
            if cod in matriculadas_sem:
                continue

            # Armar el grupo obligatorio (materia + correquisitos)
            grupo = [cod]
            for cor in MATERIAS[cod]["correq"]:
                if cor not in aprobadas and cor not in grupo:
                    grupo.append(cor)

            if not all(g in disponibles for g in grupo):
                continue

            creditos_grupo = sum(MATERIAS[g]["creditos"] for g in grupo)

            if creditos_sem + creditos_grupo <= max_creditos:
                matriculadas_sem.extend(grupo)
                creditos_sem += creditos_grupo

        if not matriculadas_sem:
            print("Advertencia: No se pudieron matricular más materias.")
            break

        historial_semestres.append((semestre_actual, matriculadas_sem, creditos_sem))
        aprobadas.update(matriculadas_sem)
        semestre_actual += 1

    return historial_semestres

def simular_alumno_esforzado(max_creditos=MAX_CREDITOS_SEMESTRE):
    """Heurística 1: Prioriza materias de MAYOR a MENOR crédito aprovechando el tope máximo."""
    return _ejecutar_simulacion(
        max_creditos=max_creditos,
        criterio_orden=lambda c: (-MATERIAS[c]["creditos"], c)
    )

def simular_alumno_ocupado(max_creditos=15):
    """Heurística 2: Máximo 15 créditos por semestre, sin priorizar materias pesadas."""
    return _ejecutar_simulacion(
        max_creditos=max_creditos,
        criterio_orden=lambda c: (MATERIAS[c]["creditos"], c)
    )

def imprimir_plan(titulo, historial):
    print(f"\n=== {titulo} — TOTAL: {len(historial)} SEMESTRES ===\n")
    for sem, mats, creds in historial:
        print(f"Semestre {sem} ({creds} créditos, {len(mats)} materias):")
        for m in mats:
            print(f"   • {m} - {MATERIAS[m]['nombre']} ({MATERIAS[m]['creditos']} cr.)")

if __name__ == "__main__":
    plan_esforzado = simular_alumno_esforzado()
    imprimir_plan("HEURÍSTICA 1: ALUMNO ESFORZADO (Máx. 18 cr.)", plan_esforzado)

    plan_ocupado = simular_alumno_ocupado(15)
    imprimir_plan("HEURÍSTICA 2: ALUMNO OCUPADO (Máx. 15 cr.)", plan_ocupado)
