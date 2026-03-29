"""
Problema 2: Cola circular para gestion de procesos (Round Robin).

- Se implementa una cola circular con lista de capacidad fija.
- Cada proceso tiene un tiempo restante de ejecucion.
- Se simula Round Robin con quantum = 3.
"""


class ColaCircular:
    def __init__(self, capacidad):
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser mayor a 0")

        self.capacidad = capacidad
        self.datos = [None] * capacidad
        self.frente = 0
        self.final = 0
        self._tamano = 0

    def is_empty(self):
        return self._tamano == 0

    def is_full(self):
        return self._tamano == self.capacidad

    def size(self):
        return self._tamano

    def enqueue(self, elemento):
        if self.is_full():
            raise OverflowError("La cola circular esta llena")

        self.datos[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self._tamano += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("No se puede hacer dequeue en una cola vacia")

        elemento = self.datos[self.frente]
        self.datos[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self._tamano -= 1
        return elemento

    def elementos_en_orden(self):
        resultado = []
        idx = self.frente
        for _ in range(self._tamano):
            resultado.append(self.datos[idx])
            idx = (idx + 1) % self.capacidad
        return resultado


class PlanificadorRoundRobin:
    def __init__(self, quantum=3, capacidad=20):
        self.quantum = quantum
        self.cola = ColaCircular(capacidad)

    def agregar_proceso(self, nombre, tiempo_ejecucion):
        if tiempo_ejecucion <= 0:
            raise ValueError("El tiempo de ejecucion debe ser positivo")
        self.cola.enqueue({"nombre": nombre, "restante": tiempo_ejecucion})

    def ejecutar(self):
        paso = 1
        while not self.cola.is_empty():
            proceso = self.cola.dequeue()
            tiempo = min(self.quantum, proceso["restante"])
            proceso["restante"] -= tiempo

            print(
                f"Paso {paso}: Ejecutando {proceso['nombre']} por {tiempo} unidades "
                f"(restante: {proceso['restante']})"
            )

            if proceso["restante"] > 0:
                self.cola.enqueue(proceso)
            else:
                print(f"  -> {proceso['nombre']} finalizado")

            restantes = [f"{p['nombre']}({p['restante']})" for p in self.cola.elementos_en_orden()]
            print("  Cola restante:", restantes if restantes else "[]")
            paso += 1


def demo_problema2():
    print("=== DEMO PROBLEMA 2: ROUND ROBIN CON COLA CIRCULAR ===")
    planificador = PlanificadorRoundRobin(quantum=3, capacidad=10)

    procesos = [
        ("P1", 7),
        ("P2", 4),
        ("P3", 9),
        ("P4", 5),
        ("P5", 2),
    ]

    for nombre, tiempo in procesos:
        planificador.agregar_proceso(nombre, tiempo)

    print("Procesos iniciales:", [f"{p[0]}({p[1]})" for p in procesos])
    planificador.ejecutar()


if __name__ == "__main__":
    demo_problema2()
