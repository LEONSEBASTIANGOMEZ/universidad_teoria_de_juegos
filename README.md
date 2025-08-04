# IA en Piedra-Papel-Tijera — Estrategias Reactivas en Python

Este proyecto implementa y compara dos estrategias de inteligencia artificial en el juego clásico piedra-papel-tijera:

1. 🎲 **IA reactiva básica:** imita la última jugada del oponente.
2. 📊 **IA basada en frecuencia:** analiza el historial del oponente y predice su movimiento más común.

El objetivo es evaluar cuál IA obtiene mejor rendimiento al enfrentar a un jugador aleatorio durante 100 partidas.

---

## 📁 Estructura del proyecto

```
universidad_teoria_de_juegos/
├── app.py              # Codigo del proyecto mejorado reactiva
├── original.py         # Codigo del proyecto original de la reactiva basica
├── requirements.txt    # Lista de dependencias necesarias para el proyecto
```

## 📦 Instalación del proyecto

Descarga el codigo fuente mediante el comando git clone https://github.com/LEONSEBASTIANGOMEZ/universidad_teoria_de_juegos

## 📦 Instalación de dependencias

Se recomienda implementar un entorno virtual con Python 3.11, una vez activado el entorno virtual ejecutar el comando.

```
pip install -r requirements.txt
```

## ▶️ Ejecución del código original

```
python original.py
```


## ▶️ Ejecución del código mejorado

```
python app.py
```

Esto realizará las siguientes acciones:

- Simulara una IA en un entorno simple de juego en el cual apredera de las decisiones del oponente a traves del analisis estadistico y visualizara su rendimiento en forma cuantitativa grafica


## 📚 Créditos

- Librerías: matplotlib