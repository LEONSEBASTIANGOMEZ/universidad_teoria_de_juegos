import random
import matplotlib.pyplot as plt

def jugador_aleatorio():
    return random.choice(["piedra", "papel", "tijera"])

def estrategia_reactiva(historial):
    if not historial:
        return jugador_aleatorio()
    return historial[-1] if random.random() < 0.7 else jugador_aleatorio()

def resultado(j1, j2):
    if j1 == j2: 
        return 0
    elif (j1 == "piedra" and j2 == "tijera") or (j1 == "papel" and j2 == "piedra") or (j1 == "tijera" and j2 == "papel"):
        return 1
    else:
        return -1

historial_j2 = []
puntos_ia = 0
evolucion_puntos = []


for _ in range(100):
    j1 = jugador_aleatorio()
    j2 = estrategia_reactiva(historial_j2)
    puntos_ia += resultado(j1, j2)
    historial_j2.append(j1)
    resultado_ronda = resultado(j1, j2)
    evolucion_puntos.append(puntos_ia)

print("Puntaje total de la IA:", puntos_ia)

plt.figure(figsize=(10, 5))
plt.plot(evolucion_puntos, label="Puntaje acumulado de la IA", color="blue")
plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)
plt.title("Evolución del rendimiento de la IA (100 partidas)")
plt.xlabel("Ronda")
plt.ylabel("Puntaje acumulado")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("resultados_original.jpg")
plt.close() 