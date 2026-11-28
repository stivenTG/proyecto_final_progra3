# Pensum oficial: Ingeniería de Sistemas y Computación - Jornada Especial (UTP) - 12 Semestres

MATERIAS = {
    # --- SEMESTRE 1 ---
    "BA170": {"nombre": "Humanidades I (Base)", "creditos": 2, "prereq": [], "correq": []},
    "BU101": {"nombre": "Deportes I", "creditos": 1, "prereq": [], "correq": []},
    "CB1B3": {"nombre": "Matemáticas Fundamentales", "creditos": 3, "prereq": [], "correq": []},
    "IS142": {"nombre": "Desarrollo del Pensamiento Lógico", "creditos": 2, "prereq": [], "correq": []},
    "IS193": {"nombre": "Introducción a la Informática", "creditos": 3, "prereq": [], "correq": []},

    # --- SEMESTRE 2 ---
    "IS105": {"nombre": "Programación I", "creditos": 5, "prereq": list(("IS142", "IS193")), "correq": []},
    "CB2A3": {"nombre": "Cálculo Diferencial", "creditos": 3, "prereq": list(("CB1B3",)), "correq": []},
    "CB234": {"nombre": "Física I", "creditos": 4, "prereq": list(("CB1B3",)), "correq": list(("CB242",))},
    "CB242": {"nombre": "Laboratorio de Física I", "creditos": 2, "prereq": list(("CB1B3",)), "correq": list(("CB234",))},
    "BA372": {"nombre": "Humanidades II", "creditos": 2, "prereq": list(("BA170",)), "correq": []},

    # --- SEMESTRE 3 ---
    "CB223": {"nombre": "Álgebra Lineal", "creditos": 3, "prereq": list(("CB1B3",)), "correq": []},
    "CB334": {"nombre": "Física II", "creditos": 4, "prereq": list(("CB234", "CB2A3")), "correq": list(("CB342",))},
    "CB342": {"nombre": "Laboratorio de Física II", "creditos": 2, "prereq": list(("CB242",)), "correq": list(("CB334",))},
    "IS284": {"nombre": "Programación II", "creditos": 4, "prereq": list(("IS105",)), "correq": []},
    "CB3A4": {"nombre": "Cálculo Integral", "creditos": 4, "prereq": list(("CB2A3",)), "correq": []},

    # --- SEMESTRE 4 ---
    "CB4A4": {"nombre": "Cálculo Multivariado", "creditos": 4, "prereq": list(("CB3A4",)), "correq": []},
    "IS304": {"nombre": "Estructura de Datos", "creditos": 4, "prereq": list(("IS284",)), "correq": []},
    "IS474": {"nombre": "Fundamentos de Electrónica", "creditos": 3, "prereq": list(("CB334",)), "correq": list(("IS543",))},
    "IS482": {"nombre": "Teoría de Sistemas", "creditos": 2, "prereq": [], "correq": []},
    "IS543": {"nombre": "Laboratorio de Electrónica", "creditos": 2, "prereq": list(("CB342",)), "correq": list(("IS474",))},

    # --- SEMESTRE 5 ---
    "CB4A3": {"nombre": "Ecuaciones Diferenciales Ordinarias", "creditos": 3, "prereq": list(("CB3A4", "CB223")), "correq": []},
    "IS323": {"nombre": "Lógica", "creditos": 3, "prereq": list(("IS142",)), "correq": []},
    "IS453": {"nombre": "Programación III", "creditos": 3, "prereq": list(("IS304",)), "correq": []},
    "IS503": {"nombre": "Administración de Empresas", "creditos": 3, "prereq": [], "correq": []},
    "IS634": {"nombre": "Electrónica Digital", "creditos": 3, "prereq": list(("IS474",)), "correq": list(("IS773",))},
    "IS773": {"nombre": "Laboratorio de Electrónica Digital", "creditos": 2, "prereq": list(("IS543",)), "correq": list(("IS634",))},

    # --- SEMESTRE 6 ---
    "CB434": {"nombre": "Física III", "creditos": 4, "prereq": list(("CB334",)), "correq": list(("CB442",))},
    "CB442": {"nombre": "Laboratorio de Física III", "creditos": 2, "prereq": list(("CB342",)), "correq": list(("CB434",))},
    "IS405": {"nombre": "Gramáticas y Lenguajes Formales", "creditos": 4, "prereq": list(("IS323",)), "correq": []},
    "IS512": {"nombre": "Estadística", "creditos": 2, "prereq": list(("CB3A4",)), "correq": []},
    "IS553": {"nombre": "Programación IV", "creditos": 3, "prereq": list(("IS453",)), "correq": []},

    # --- SEMESTRE 7 ---
    "IS184": {"nombre": "Técnicas de la Comunicación", "creditos": 2, "prereq": [], "correq": []},
    "IS614": {"nombre": "Arquitectura de Computadores", "creditos": 4, "prereq": list(("IS634",)), "correq": []},
    "IS623": {"nombre": "Computación Gráfica", "creditos": 3, "prereq": list(("CB223", "IS453")), "correq": []},
    "IS644": {"nombre": "Base de Datos I", "creditos": 4, "prereq": list(("IS304",)), "correq": []},
    "IS692": {"nombre": "Estadística Especial", "creditos": 2, "prereq": list(("IS512",)), "correq": []},

    # --- SEMESTRE 8 ---
    "IS653": {"nombre": "Investigación de Operaciones", "creditos": 3, "prereq": list(("CB223", "IS512")), "correq": []},
    "IS714": {"nombre": "Ingeniería de Software I", "creditos": 4, "prereq": list(("IS644", "IS553")), "correq": []},
    "IS723": {"nombre": "Comunicaciones I", "creditos": 3, "prereq": list(("CB434",)), "correq": []},
    "IS734": {"nombre": "Sistemas Operativos I", "creditos": 4, "prereq": list(("IS614",)), "correq": []},

    # --- SEMESTRE 9 ---
    "IS753": {"nombre": "Compiladores", "creditos": 3, "prereq": list(("IS405", "IS453")), "correq": []},
    "IS784": {"nombre": "Inteligencia Artificial", "creditos": 3, "prereq": list(("IS304", "IS323")), "correq": []},
    "IS884": {"nombre": "Ingeniería de Software II", "creditos": 4, "prereq": list(("IS714",)), "correq": []},
    "IS842": {"nombre": "Legislación, Ética y Contratación", "creditos": 2, "prereq": [], "correq": []},
    "IS053": {"nombre": "Gerencia de Proyectos", "creditos": 3, "prereq": list(("IS503",)), "correq": []},

    # --- SEMESTRE 10 ---
    "IS823": {"nombre": "Comunicaciones II", "creditos": 3, "prereq": list(("IS723",)), "correq": []},
    "IS845": {"nombre": "Computación Blanda", "creditos": 4, "prereq": list(("IS784",)), "correq": []},
    "IS873": {"nombre": "Laboratorio del Software", "creditos": 3, "prereq": list(("IS884",)), "correq": []},
    "IS893": {"nombre": "Sistemas Distribuidos", "creditos": 3, "prereq": list(("IS734", "IS723")), "correq": []},
    "IS953": {"nombre": "Administración de Proyectos de Software", "creditos": 3, "prereq": list(("IS884",)), "correq": []},

    # --- SEMESTRE 11 ---
    "IS924": {"nombre": "Arquitectura Cliente-Servidor", "creditos": 4, "prereq": list(("IS893",)), "correq": []},
    "IS962": {"nombre": "Proyecto de Grado I", "creditos": 2, "prereq": list(("IS884",)), "correq": []},
    "IS023": {"nombre": "Auditoría de Sistemas", "creditos": 3, "prereq": list(("IS953",)), "correq": []},
    "IS9A0": {"nombre": "Electiva A1 (Base)", "creditos": 6, "prereq": list(("IS884",)), "correq": []},

    # --- SEMESTRE 12 ---
    "IS031": {"nombre": "Constitución Política", "creditos": 1, "prereq": [], "correq": []},
    "IS066": {"nombre": "Proyecto de Grado II", "creditos": 6, "prereq": list(("IS962",)), "correq": []},
    "IS073": {"nombre": "Emprendimiento", "creditos": 3, "prereq": list(("IS053",)), "correq": []},
    "IS0A0": {"nombre": "Electiva A2 (Base)", "creditos": 6, "prereq": list(("IS9A0",)), "correq": []},
}

MAX_SEMESTRES = 12
MAX_CREDITOS_SEMESTRE = 18  # En jornada especial la carga por semestre oscila entre 11 y 17 créditos
