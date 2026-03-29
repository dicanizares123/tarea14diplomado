# Tarea 14 - Listas enlazadas, pilas y colas (Parte 3)

Este proyecto contiene la solucion de cuatro problemas sobre colas:

- Problema 1: Cola basica con lista enlazada.
- Problema 2: Cola circular aplicada a Round Robin.
- Problema 3: Cola de prioridad para emergencias.
- Problema 4: Aplicacion real (banco) usando dos tipos de colas.

## Estructura de archivos

- `problema1.py`: implementacion de `Cola` con lista enlazada y demostracion.
- `problema2.py`: implementacion de `ColaCircular` y simulacion de procesos Round Robin.
- `problema3.py`: implementacion de `ColaEmergencias` con prioridad estable por llegada.
- `problema4.py`: sistema de banco (opcion C) con cola simple y cola de prioridad por servicio.

## Como ejecutar

Desde la carpeta del proyecto:

```bash
python problema1.py
python problema2.py
python problema3.py
python problema4.py
```

## Problema 1 - Cola simple (lista enlazada)

Operaciones implementadas:

- `enqueue(elemento)`
- `dequeue()`
- `front()`
- `is_empty()`
- `size()`

La cola mantiene punteros a frente y final para que insertar al final y extraer al frente sea eficiente.

## Problema 2 - Cola circular (Round Robin)

Se utiliza una cola circular de capacidad fija para representar la cola de listos del CPU.

- Quantum fijo: 3 unidades.
- Cada proceso ejecuta `min(quantum, tiempo_restante)`.
- Si no termina, se reencola al final.
- Se muestra el estado de la cola tras cada ejecucion.

La cola circular evita desplazamientos de elementos porque solo mueve indices modulo capacidad.

## Problema 3 - Cola de prioridad (emergencias)

Se implementa con `heapq` y una tupla:

- `(urgencia, orden_llegada, paciente)`

Esto garantiza:

- Menor urgencia numerica se atiende primero (1 > 5 en prioridad real).
- En empate de urgencia, primero en llegar es primero en ser atendido.

## Problema 4 - Aplicacion real (banco)

Se eligio la opcion C. El sistema contiene tres servicios:

- caja
- prestamos
- consultas

Cada servicio tiene:

- Una cola simple para clientes regulares.
- Una cola de prioridad para clientes prioritarios.

Politica de atencion:

- La atencion rota entre servicios en forma circular para repartir carga.
- En cada servicio se atiende primero la cola de prioridad y luego la regular.

Esta estrategia respeta prioridad y mejora el tiempo de espera de clientes sensibles.

## Analisis comparativo: cola simple vs circular vs prioridad

### 1) Complejidad temporal (operaciones basicas)

| Estructura                       | Enqueue  | Dequeue  | Front/Peek       | Espacio   |
| -------------------------------- | -------- | -------- | ---------------- | --------- |
| Cola simple (lista enlazada)     | O(1)     | O(1)     | O(1)             | O(n)      |
| Cola circular (arreglo circular) | O(1)     | O(1)     | O(1)             | O(n) fijo |
| Cola de prioridad (heap binario) | O(log n) | O(log n) | O(1) para minimo | O(n)      |

Notas:

- En cola de prioridad, consultar el siguiente elemento suele ser O(1), pero insertar y extraer son O(log n).
- En cola circular con capacidad fija, cuando se llena hay que rechazar o redimensionar.

### 2) Ventajas y desventajas

**Cola simple (FIFO)**

Ventajas:

- Muy facil de implementar y mantener.
- Excelente para procesamiento por orden de llegada.

Desventajas:

- No considera urgencia ni importancia.
- Poco flexible para politicas complejas.

**Cola circular**

Ventajas:

- Uso eficiente de memoria en buffers de tamano fijo.
- Ideal para patrones repetitivos (planificacion cíclica).

Desventajas:

- Capacidad limitada si se usa arreglo fijo.
- Manejo de indices puede ser propenso a errores si no se valida bien.

**Cola de prioridad**

Ventajas:

- Atiende primero lo mas critico/importante.
- Muy util en sistemas de emergencias, planificadores y redes.

Desventajas:

- Mayor complejidad de implementacion.
- No preserva FIFO global, solo dentro de la misma prioridad (si se diseña para ello).

### 3) Escenarios de uso optimos

- Cola simple:
  - Filas de atencion general.
  - Procesamiento secuencial sin prioridad.

- Cola circular:
  - Round Robin en sistemas operativos.
  - Buffers de streaming, telemetria o audio.

- Cola de prioridad:
  - Triage hospitalario.
  - Sistemas de tickets con SLA.
  - Gestion de tareas criticas en tiempo real suave.

## Conclusiones

- Si la regla central es "primero en llegar, primero en salir", la cola simple es la mejor opcion.
- Si hay ciclos repetitivos y capacidad conocida, la cola circular es muy eficiente.
- Si el criterio principal es urgencia/impacto, la cola de prioridad ofrece mejor resultado operativo.
- En aplicaciones reales, combinar tipos de colas suele producir mejores resultados que usar una sola estructura.
