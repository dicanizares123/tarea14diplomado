"""
Problema 4 (Opcion C): Sistema de atencion al cliente en un banco.

Se usan al menos dos tipos de colas:
1) Cola simple (FIFO) por servicio para clientes regulares.
2) Cola de prioridad por servicio para clientes premium/adulto mayor.

Servicios:
- caja
- prestamos
- consultas

Estrategia de atencion:
- El sistema rota servicios en orden circular para repartir atencion.
- En cada servicio se atiende primero la cola prioritaria, luego la regular.
"""

import heapq


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None


class ColaSimple:
    def __init__(self):
        self.frente = None
        self.final = None
        self._tamano = 0

    def enqueue(self, elemento):
        nuevo = Nodo(elemento)
        if self.frente is None:
            self.frente = self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self._tamano += 1

    def dequeue(self):
        if self.frente is None:
            raise IndexError("Cola vacia")
        valor = self.frente.valor
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self._tamano -= 1
        return valor

    def is_empty(self):
        return self._tamano == 0

    def size(self):
        return self._tamano

    def to_list(self):
        salida = []
        actual = self.frente
        while actual:
            salida.append(actual.valor)
            actual = actual.siguiente
        return salida


class ColaPrioridad:
    def __init__(self):
        self._heap = []
        self._orden = 0

    def enqueue(self, cliente, nivel_prioridad):
        self._orden += 1
        heapq.heappush(self._heap, (nivel_prioridad, self._orden, cliente))

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cola de prioridad vacia")
        _, _, cliente = heapq.heappop(self._heap)
        return cliente

    def is_empty(self):
        return len(self._heap) == 0

    def size(self):
        return len(self._heap)

    def to_list(self):
        return [cliente for _, _, cliente in sorted(self._heap)]


class SistemaBanco:
    SERVICIOS = ["caja", "prestamos", "consultas"]

    def __init__(self):
        self.regulares = {serv: ColaSimple() for serv in self.SERVICIOS}
        self.prioritarios = {serv: ColaPrioridad() for serv in self.SERVICIOS}
        self._indice_servicio = 0

    def llegada_cliente(self, nombre, servicio, es_prioritario=False, nivel_prioridad=3):
        if servicio not in self.SERVICIOS:
            raise ValueError(f"Servicio invalido: {servicio}")

        cliente = {
            "nombre": nombre,
            "servicio": servicio,
            "prioritario": es_prioritario,
            "nivel": nivel_prioridad,
        }

        if es_prioritario:
            self.prioritarios[servicio].enqueue(cliente, nivel_prioridad)
        else:
            self.regulares[servicio].enqueue(cliente)

    def _atender_en_servicio(self, servicio):
        if not self.prioritarios[servicio].is_empty():
            cliente = self.prioritarios[servicio].dequeue()
            return f"{cliente['nombre']} (PRIORITARIO, nivel {cliente['nivel']}) en {servicio}"

        if not self.regulares[servicio].is_empty():
            cliente = self.regulares[servicio].dequeue()
            return f"{cliente['nombre']} (regular) en {servicio}"

        return None

    def atender_siguiente(self):
        intentos = 0
        while intentos < len(self.SERVICIOS):
            servicio = self.SERVICIOS[self._indice_servicio]
            self._indice_servicio = (self._indice_servicio + 1) % len(self.SERVICIOS)

            atendido = self._atender_en_servicio(servicio)
            if atendido is not None:
                return atendido

            intentos += 1

        return "No hay clientes en espera"

    def hay_clientes(self):
        for servicio in self.SERVICIOS:
            if not self.regulares[servicio].is_empty() or not self.prioritarios[servicio].is_empty():
                return True
        return False

    def mostrar_estado(self):
        print("Estado actual de colas:")
        for servicio in self.SERVICIOS:
            prioridad = [
                f"{c['nombre']}(n{c['nivel']})"
                for c in self.prioritarios[servicio].to_list()
            ]
            regular = [c["nombre"] for c in self.regulares[servicio].to_list()]
            print(f"  {servicio.upper()} -> Prioridad: {prioridad} | Regular: {regular}")


def demo_problema4():
    print("=== DEMO PROBLEMA 4: BANCO (COLA SIMPLE + COLA DE PRIORIDAD) ===")

    banco = SistemaBanco()

    llegadas = [
        ("Laura", "caja", False, 3),
        ("Miguel", "prestamos", True, 1),
        ("Nora", "consultas", False, 3),
        ("Ricardo", "caja", True, 2),
        ("Paula", "prestamos", False, 3),
        ("Gloria", "consultas", True, 1),
        ("Hector", "caja", False, 3),
        ("Irene", "prestamos", True, 2),
        ("Tomas", "consultas", False, 3),
    ]

    print("Llegada de clientes:")
    for nombre, servicio, es_prioritario, nivel in llegadas:
        banco.llegada_cliente(nombre, servicio, es_prioritario, nivel)
        tipo = "PRIORITARIO" if es_prioritario else "regular"
        print(f"  + {nombre} -> {servicio} ({tipo}, nivel {nivel})")

    print()
    banco.mostrar_estado()
    print("\nInicio de atencion por rondas:\n")

    turno = 1
    while banco.hay_clientes():
        resultado = banco.atender_siguiente()
        print(f"Turno {turno}: {resultado}")
        banco.mostrar_estado()
        print()
        turno += 1


if __name__ == "__main__":
    demo_problema4()
