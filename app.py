import random
import matplotlib.pyplot as plt

opciones = ["piedra", "papel", "tijera"]

def jugador_aleatorio():
    return random.choice(opciones)

def estrategia_ia_frecuencia(historial):
    if not historial:
        return jugador_aleatorio()
    
    #? Contar frecuencia de movimientos del oponente
    conteo = {op: historial.count(op) for op in opciones}
    prediccion = max(conteo, key=conteo.get)  #? Movimiento más frecuente

    #? Contrarrestar el movimiento más frecuente del jugador
    estrategia_contra = {"piedra": "papel", "papel": "tijera", "tijera": "piedra"}
    return estrategia_contra[prediccion]

def resultado(j1, j2):
    if j1 == j2:
        return 0
    elif (j1 == "piedra" and j2 == "tijera") or \
         (j1 == "papel" and j2 == "piedra") or \
         (j1 == "tijera" and j2 == "papel"):
        return 1
    else:
        return -1

historial_jugador = []
puntos_ia = 0
evolucion_puntos = []
victorias = empates = derrotas = 0
total_partidas = 100

for _ in range(total_partidas):
    jugador = jugador_aleatorio()
    ia = estrategia_ia_frecuencia(historial_jugador)
    r = resultado(jugador, ia)
    puntos_ia += r
    historial_jugador.append(jugador)
    evolucion_puntos.append(puntos_ia)

    if r == 1:
        victorias += 1
    elif r == 0:
        empates += 1
    else:
        derrotas += 1

print("Puntaje total de la IA:", puntos_ia)
print("Victorias:", victorias)
print("Empates:", empates)
print("Derrotas:", derrotas)

print(f"✅ Victorias: {victorias / total_partidas * 100:.2f}%")
print(f"➖ Empates: {empates / total_partidas * 100:.2f}%")
print(f"❌ Derrotas: {derrotas / total_partidas * 100:.2f}%")

plt.figure(figsize=(10, 5))
plt.plot(evolucion_puntos, label="Puntaje acumulado IA (estrategia por frecuencia)", color="green")
plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)
plt.title("Rendimiento IA basada en frecuencia del oponente (100 partidas)")
plt.xlabel("Ronda")
plt.ylabel("Puntaje acumulado")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("resultados.jpg")
plt.close()
