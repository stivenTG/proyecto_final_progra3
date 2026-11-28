int: n_materias;
int: max_semestres;
int: max_creditos;

array[1..n_materias] of int: creditos;

int: n_prereq;
array[1..n_prereq, 1..2] of int: prereq;

int: n_correq;
array[1..n_correq, 1..2] of int: correq;

% Variable de decisión: en qué semestre se ve cada materia
array[1..n_materias] of var 1..max_semestres: semestre;

% 1. Prerrequisitos (A se ve estrictamente antes que B)
constraint forall(i in 1..n_prereq) (
    semestre[prereq[i, 1]] < semestre[prereq[i, 2]]
);

% 2. Correquisitos (A y B se ven en el mismo semestre)
constraint forall(i in 1..n_correq) (
    semestre[correq[i, 1]] = semestre[correq[i, 2]]
);

% 3. Límite de créditos por semestre
constraint forall(s in 1..max_semestres) (
    sum(m in 1..n_materias where semestre[m] == s) (creditos[m]) <= max_creditos
);

% Búsqueda completa guiada con óptimo global
solve :: int_search(semestre, first_fail, indomain_min) minimize max(semestre);
