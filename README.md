# Planificación Curricular - Ingeniería de Sistemas y Computación (UTP)

Proyecto final de **Programación III** que modela y resuelve la planificación de asignaturas del plan de estudios de **Ingeniería de Sistemas y Computación (Jornada Especial - 52 asignaturas, 164 créditos)** mediante tres enfoques computacionales:

1. **Parte I — Programación por Restricciones (CSP):** Modelo exacto implementado en **MiniZinc** (solver *Chuffed*) conectado desde Python para encontrar una asignación válida en un máximo de 12 semestres respetando prerrequisitos, correquisitos y tope de créditos.
2. **Parte II — Sistemas Basados en Heurísticas:** Simulación semestre a semestre mediante algoritmos voraces (*greedy*) para dos perfiles de estudiante:
   - **Alumno Esforzado:** Prioriza asignaturas de mayor a menor número de créditos aprovechando el límite máximo permitido (18 créditos/semestre).
   - **Alumno Ocupado:** Limita su carga académica a un máximo de 15 créditos por semestre sin priorizar materias de alta carga.
3. **Módulo Opcional (+1.0) — Aprendizaje por Refuerzo:** Agente basado en **Q-Learning tabular** entrenado durante 1,500 episodios mediante recompensas y penalizaciones para aprender a planificar la malla curricular.

---

## Estructura del Proyecto

- `datos_malla.py`: Diccionario con las 52 asignaturas oficiales de la UTP, créditos, prerrequisitos y correquisitos.
- `modelo.mzn`: Modelo de satisfacción y optimización de restricciones en MiniZinc.
- `heuristicas.py`: Implementación de las simulaciones para *Alumno Esforzado* y *Alumno Ocupado*.
- `rl_agente.py`: Agente de aprendizaje por refuerzo (*Q-Learning*).
- `main.py`: Script principal que ejecuta todos los modelos e imprime los planes detallados y la tabla comparativa.

---

## Cómo ejecutar el proyecto

### Requisitos previos
1. Tener instalado **Python 3.10+** y **MiniZinc IDE / Binarios** ([minizinc.org](https://minizinc.org)).
2. Clonar o descargar este repositorio y abrir la carpeta en VS Code.

### Instalación y ejecución
Abre una terminal dentro de la carpeta del proyecto e instala el conector de MiniZinc para Python:

```bash
pip install minizinc
python main.py
```

*(Nota: Los módulos `heuristicas.py` y `rl_agente.py` utilizan únicamente librerías estándar de Python y pueden ejecutarse de forma independiente sin requerir MiniZinc).*

---

## Resumen Comparativo de Resultados

| Enfoque / Estrategia | Semestres Totales | Promedio Créditos/Sem | ¿Cumple límite ≤ 12 semestres? |
| :--- | :---: | :---: | :---: |
| **Parte I: Modelo Exacto CSP (MiniZinc)** | 11 | 14.91 | Sí (Válido) |
| **Parte II: Alumno Esforzado (≤ 18 cr.)** | 11 | 14.91 | Sí (Válido) |
| **Parte II: Alumno Ocupado (≤ 15 cr.)** | 16 | 10.25 | No (Excede) |
| **Opcional: Agente Q-Learning (≤ 18 cr.)** | 11 | 14.91 | Sí (Válido) |
