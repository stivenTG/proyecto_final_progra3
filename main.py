import time
import minizinc
from datos_malla import MATERIAS, MAX_SEMESTRES, MAX_CREDITOS_SEMESTRE
from heuristicas import simular_alumno_esforzado, simular_alumno_ocupado, imprimir_plan
from rl_agente import entrenar_q_learning


def resolver_parte1_minizinc():
    modelo = minizinc.Model("./modelo.mzn")
    solver = minizinc.Solver.lookup("chuffed")
    instancia = minizinc.Instance(solver, modelo)

    codigos = list(MATERIAS.keys())
    cod_a_idx = {cod: i + 1 for i, cod in enumerate(codigos)}
    idx_a_cod = {i + 1: cod for i, cod in enumerate(codigos)}

    lista_creditos = [MATERIAS[c]["creditos"] for c in codigos]
    lista_prereq = []
    lista_correq = []

    for cod, info in MATERIAS.items():
        idx_actual = cod_a_idx[cod]
        for p in info["prereq"]:
            if p in cod_a_idx:
                lista_prereq.append([cod_a_idx[p], idx_actual])
        for c in info["correq"]:
            if c in cod_a_idx and idx_actual < cod_a_idx[c]:
                lista_correq.append([idx_actual, cod_a_idx[c]])

    instancia["n_materias"] = len(codigos)
    instancia["max_semestres"] = MAX_SEMESTRES
    instancia["max_creditos"] = MAX_CREDITOS_SEMESTRE
    instancia["creditos"] = lista_creditos
    instancia["n_prereq"] = len(lista_prereq)
    instancia["prereq"] = lista_prereq if lista_prereq else []
    instancia["n_correq"] = len(lista_correq)
    instancia["correq"] = lista_correq if lista_correq else []

    inicio = time.time()
    resultado = instancia.solve()
    duracion = time.time() - inicio

    historial = []
    if resultado:
        plan = resultado["semestre"]
        for s in range(1, max(plan) + 1):
            mats = [idx_a_cod[i + 1] for i, sem in enumerate(plan) if sem == s]
            creds = sum(MATERIAS[m]["creditos"] for m in mats)
            historial.append((s, mats, creds))

    return historial, duracion

if __name__ == "__main__":
    # 1. Ejecutar Parte I (CSP con MiniZinc)
    plan_csp, t_csp = resolver_parte1_minizinc()
    imprimir_plan("PARTE I: MODELO EXACTO CSP (MiniZinc - Chuffed)", plan_csp)

    # 2. Ejecutar Parte II - Heurística 1 (Alumno Esforzado)
    t0 = time.time()
    plan_esforzado = simular_alumno_esforzado(MAX_CREDITOS_SEMESTRE)
    t_esf = time.time() - t0
    imprimir_plan("PARTE II - HEURÍSTICA 1: ALUMNO ESFORZADO (Máx. 18 cr.)", plan_esforzado)

    # 3. Ejecutar Parte II - Heurística 2 (Alumno Ocupado)
    t0 = time.time()
    plan_ocupado = simular_alumno_ocupado(15)
    t_ocu = time.time() - t0
    imprimir_plan("PARTE II - HEURÍSTICA 2: ALUMNO OCUPADO (Máx. 15 cr.)", plan_ocupado)

    # 4. Ejecutar Opcional (+1.0): Aprendizaje por Refuerzo (Q-Learning)
    plan_rl, estados_rl = entrenar_q_learning(1500)
    imprimir_plan(f"OPCIONAL (+1.0): AGENTE Q-LEARNING ({estados_rl} estados)", plan_rl)

    # 5. Tabla Resumen Comparativa
    total_creditos = sum(m["creditos"] for m in MATERIAS.values())
    print("\n" + "=" * 78)
    print("RESUMEN COMPARATIVO DE RESULTADOS (Pensum Jornada Especial - 164 Créditos)")
    print("=" * 78)
    print(f"{'Enfoque / Estrategia':<38} | {'Semestres':<9} | {'Prom. Créd.':<11} | {'¿Cumple <=12?'}")
    print("-" * 78)

    modelos = [
        ("Parte I: Exacto CSP (MiniZinc)", plan_csp),
        ("Parte II: Alumno Esforzado (<=18 cr)", plan_esforzado),
        ("Parte II: Alumno Ocupado (<=15 cr)", plan_ocupado),
        ("Opcional: Q-Learning (<=18 cr)", plan_rl),
    ]

    for nombre, plan in modelos:
        n_sem = len(plan)
        prom = total_creditos / n_sem if n_sem else 0
        cumple = "SÍ (Válido)" if n_sem <= MAX_SEMESTRES else "NO (Excede)"
        print(f"{nombre:<38} | {n_sem:<9} | {prom:<11.2f} | {cumple}")
        
    print("=" * 78)
