import time
import minizinc
from datos_malla import MATERIAS, MAX_SEMESTRES, MAX_CREDITOS_SEMESTRE

modelo = minizinc.Model("./modelo.mzn")
solver = minizinc.Solver.lookup("chuffed")
instancia = minizinc.Instance(solver, modelo)

# Traducir códigos ("BA170", etc.) a índices numéricos (1..52) para MiniZinc
codigos = list(MATERIAS.keys())
cod_a_idx = {cod: i + 1 for i, cod in enumerate(codigos)}
idx_a_cod = {i + 1: cod for i, cod in enumerate(codigos)}

n_materias = len(codigos)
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

instancia["n_materias"] = n_materias
instancia["max_semestres"] = MAX_SEMESTRES
instancia["max_creditos"] = MAX_CREDITOS_SEMESTRE
instancia["creditos"] = lista_creditos
instancia["n_prereq"] = len(lista_prereq)
instancia["prereq"] = lista_prereq if lista_prereq else []
instancia["n_correq"] = len(lista_correq)
instancia["correq"] = lista_correq if lista_correq else []

print("Ejecutando búsqueda completa en MiniZinc (solver Chuffed)...")
inicio = time.time()
resultado = instancia.solve()
duracion = time.time() - inicio

if resultado:
    plan = resultado["semestre"]
    total_sem = max(plan)
    print(f"\n=== PARTE I: PLAN ÓPTIMO COMPLETO EN {total_sem} SEMESTRES (tiempo: {duracion:.2f} s) ===\n")
    for s in range(1, total_sem + 1):
        mats = [f"{idx_a_cod[i+1]} - {MATERIAS[idx_a_cod[i+1]]['nombre']}" for i, sem in enumerate(plan) if sem == s]
        creds = sum(MATERIAS[idx_a_cod[i+1]]["creditos"] for i, sem in enumerate(plan) if sem == s)
        print(f"Semestre {s} ({creds} créditos, {len(mats)} materias):")
        for m in mats:
            print(f"   • {m}")
else:
    print("No se encontró solución con las restricciones actuales.")
