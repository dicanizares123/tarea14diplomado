"""
Problema 1: Implementacion de cola basica con lista enlazada.

Requisitos cubiertos:
- enqueue(elemento)
- dequeue()
- front()
- is_empty()
- size()

Incluye demostracion de funcionamiento al ejecutar el archivo.
"""


class Nodo:
	def __init__(self, valor):
		self.valor = valor
		self.siguiente = None


class Cola:
	def __init__(self):
		self.frente = None
		self.final = None
		self._tamano = 0

	def enqueue(self, elemento):
		nuevo = Nodo(elemento)
		if self.is_empty():
			self.frente = nuevo
			self.final = nuevo
		else:
			self.final.siguiente = nuevo
			self.final = nuevo
		self._tamano += 1

	def dequeue(self):
		if self.is_empty():
			raise IndexError("No se puede hacer dequeue en una cola vacia")

		valor = self.frente.valor
		self.frente = self.frente.siguiente
		self._tamano -= 1

		if self.frente is None:
			self.final = None

		return valor

	def front(self):
		if self.is_empty():
			raise IndexError("La cola esta vacia")
		return self.frente.valor

	def is_empty(self):
		return self._tamano == 0

	def size(self):
		return self._tamano

	def __repr__(self):
		elementos = []
		actual = self.frente
		while actual:
			elementos.append(str(actual.valor))
			actual = actual.siguiente
		return "Frente -> " + " -> ".join(elementos) + " <- Final"


def demo_problema1():
	print("=== DEMO PROBLEMA 1: COLA BASICA ===")
	cola = Cola()

	print("Cola vacia?", cola.is_empty())
	print("Tamano inicial:", cola.size())

	for elemento in ["A", "B", "C", "D"]:
		cola.enqueue(elemento)
		print(f"enqueue({elemento}) -> {cola}")

	print("Elemento al frente:", cola.front())
	print("Tamano actual:", cola.size())

	while not cola.is_empty():
		atendido = cola.dequeue()
		print(f"dequeue() = {atendido} -> {cola}")

	print("Cola vacia al final?", cola.is_empty())


if __name__ == "__main__":
	demo_problema1()
