import random
from datos_malla import MATERIAS, MAX_CREDITOS_SEMESTRE, MAX_SEMESTRES
from heuristicas import obtener_disponibles, imprimir_plan

def generar_combos_validos(aprobadas, max_creditos=MAX_CREDITOS_SEMESTRE, max_opciones=15):
    """Genera combinaciones válidas de materias (con sus correquisitos) para el semestre."""
    disponibles = obtener_disponibles(aprobadas)
    if not disponibles:
        return []

    # Construir grupos atómicos (materia + correquisitos)
    grupos = []
    visitados = set()
    for cod in disponibles:
        if cod in visitados:
            continue
        grupo = [cod]
        for cor in MATERIAS[cod]["correq"]:
            if cor not in aprobadas and cor not in grupo:
                grupo.append(cor)
        if all(g in disponibles for g in grupo):
            creds = sum(MATERIAS[g]["creditos"] for g in grupo)
            if creds <= max_creditos:
                grupos.append((grupo, creds))
                visitados.update(grupo)

    opciones = []

    # Estrategia A: Greedy por créditos (Mayor a menor)
    g_desc = sorted(grupos, key=lambda x: -x[1])
    combo_a, c_a = [], 0
    for grp, cr in g_desc:
        if c_a + cr <= max_creditos:
            combo_a.extend(grp)
            c_a += cr
    if combo_a:
        opciones.append((tuple(sorted(combo_a)), c_a))

    # Estrategia B: Greedy por créditos (Menor a mayor)
    g_asc = sorted(grupos, key=lambda x: x[1])
    combo_b, c_b = [], 0
    for grp, cr in g_asc:
        if c_b + cr <= max_creditos:
            combo_b.extend(grp)
            c_b += cr
    if combo_b and tuple(sorted(combo_b)) not in [o[0] for o in opciones]:
        opciones.append((tuple(sorted(combo_b)), c_b))

    # Estrategias C: Exploración aleatoria de paquetes de materias
    for _ in range(max_opciones):
        mezcla = grupos[:]
        random.shuffle(mezcla)
        combo_r, c_r = [], 0
        for grp, cr in mezcla:
            if c_r + cr <= max_creditos:
                combo_r.extend(grp)
                c_r += cr
        clave = tuple(sorted(combo_r))
        if combo_r and clave not in [o[0] for o in opciones]:
            opciones.append((clave, c_r))

    return opciones

def entrenar_q_learning(episodios=1500, alpha=0.2, gamma=0.95, epsilon=0.3):
    """Entrena un agente Q-Learning para aprender a planificar la carrera."""
    random.seed(42)
    q_table = {}  # Llave: (estado_aprobadas, accion_materias) -> Valor Q
    mejor_plan = None

    for ep in range(episodios):
        aprobadas = frozenset()
        semestre = 1
        historial_ep = []

        # Reducir exploración gradualmente
        eps_actual = max(0.05, epsilon * (1 - ep / episodios))

        while len(aprobadas) < len(MATERIAS) and semestre <= 16:
            opciones = generar_combos_validos(aprobadas, MAX_CREDITOS_SEMESTRE)
            if not opciones:
                break

            # Política Epsilon-Greedy (Explorar vs Explotar)
            if random.random() < eps_actual:
                accion, creds = random.choice(opciones)
            else:
                accion, creds = max(opciones, key=lambda op: q_table.get((aprobadas, op[0]), 0.0))

            siguiente_estado = aprobadas.union(accion)
            historial_ep.append((semestre, list(accion), creds))

            # Calcular recompensa del paso
            if len(siguiente_estado) == len(MATERIAS):
                recompensa = 100.0 if semestre <= MAX_SEMESTRES else -50.0
            else:
                recompensa = -10.0 + (creds * 1.5)

            # Actualizar Tabla Q (Ecuación de Bellman)
            siguientes_opciones = generar_combos_validos(siguiente_estado, MAX_CREDITOS_SEMESTRE)
            max_q_futuro = max([q_table.get((siguiente_estado, op[0]), 0.0) for op in siguientes_opciones], default=0.0)

            q_actual = q_table.get((aprobadas, accion), 0.0)
            q_table[(aprobadas, accion)] = q_actual + alpha * (recompensa + gamma * max_q_futuro - q_actual)

            aprobadas = siguiente_estado
            semestre += 1

        if len(aprobadas) == len(MATERIAS):
            if mejor_plan is None or len(historial_ep) < len(mejor_plan):
                mejor_plan = historial_ep

    return mejor_plan, len(q_table)

if __name__ == "__main__":
    print("Entrenando agente de Aprendizaje por Refuerzo (1500 episodios)...")
    plan_rl, estados_aprendidos = entrenar_q_learning(episodios=1500)
    print(f"Entrenamiento completado. Pares estado-acción aprendidos: {estados_aprendidos}")
    imprimir_plan("OPCIONAL (+1.0): AGENTE Q-LEARNING", plan_rl)
