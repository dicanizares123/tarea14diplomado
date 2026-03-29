"""
Problema 3: Cola de prioridad para servicio de emergencias.

- Urgencia de 1 a 5, donde 1 es mas urgente.
- Si la urgencia es igual, se respeta orden de llegada.
"""

import heapq


class ColaEmergencias:
    def __init__(self):
        self._heap = []
        self._contador_llegada = 0

    def agregar_paciente(self, nombre, urgencia):
        if not 1 <= urgencia <= 5:
            raise ValueError("La urgencia debe estar entre 1 y 5")

        self._contador_llegada += 1
        registro = (urgencia, self._contador_llegada, nombre)
        heapq.heappush(self._heap, registro)

    def atender_paciente(self):
        if self.esta_vacia():
            raise IndexError("No hay pacientes en espera")

        urgencia, orden, nombre = heapq.heappop(self._heap)
        return {"nombre": nombre, "urgencia": urgencia, "orden_llegada": orden}

    def esta_vacia(self):
        return len(self._heap) == 0

    def lista_espera(self):
        vista = sorted(self._heap)
        return [
            {"nombre": nombre, "urgencia": urgencia, "orden_llegada": orden}
            for urgencia, orden, nombre in vista
        ]



def demo_problema3():
    print("=== DEMO PROBLEMA 3: COLA DE PRIORIDAD EN EMERGENCIAS ===")

    cola = ColaEmergencias()
    pacientes = [
        ("Ana", 3),
        ("Luis", 1),
        ("Marta", 4),
        ("Carlos", 2),
        ("Elena", 1),
        ("Pedro", 5),
        ("Sofia", 2),
        ("Jorge", 3),
    ]

    for nombre, urgencia in pacientes:
        cola.agregar_paciente(nombre, urgencia)

    print("Lista de espera inicial:")
    for paciente in cola.lista_espera():
        print(
            f"  - {paciente['nombre']} (urgencia {paciente['urgencia']}, "
            f"llegada {paciente['orden_llegada']})"
        )

    print("\nAtencion de pacientes:")
    while not cola.esta_vacia():
        atendido = cola.atender_paciente()
        print(
            f"  Atendido: {atendido['nombre']} "
            f"(urgencia {atendido['urgencia']}, llegada {atendido['orden_llegada']})"
        )


if __name__ == "__main__":
    demo_problema3()
