# Lista de días de la semana
dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

# Lista de 5 ciudades principales del Ecuador
ciudades = ["Quito", "Guayaquil", "Cuenca", "Ambato", "Machala"]

# Matriz de temperaturas (5 ciudades x 2 semanas x 7 días)
temperaturas = [
    [  # Quito
        [18, 19, 21, 20, 22, 23, 24],
        [17, 18, 20, 19, 21, 22, 23]
    ],
    [  # Guayaquil
        [28, 29, 30, 31, 32, 33, 34],
        [27, 28, 29, 30, 31, 32, 33]
    ],
    [  # Cuenca
        [15, 16, 17, 18, 19, 20, 21],
        [14, 15, 16, 17, 18, 19, 20]
    ],
    [  # Ambato
        [16, 17, 18, 19, 20, 21, 22],
        [15, 16, 17, 18, 19, 20, 21]
    ],
    [  # Machala
        [26, 27, 28, 29, 30, 31, 32],
        [25, 26, 27, 28, 29, 30, 31]
    ]
]

# Mostrar los promedios por ciudad y por semana
for i, ciudad in enumerate(ciudades):
    print(f"\n📍 Temperaturas promedio en {ciudad}:")
    for semana_idx, semana in enumerate(temperaturas[i]):
        promedio = sum(semana) / len(semana)
        print(f"  Semana {semana_idx + 1}: {promedio:.2f} °C")