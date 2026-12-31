import time
from collections.abc import Callable


def mesurer(operations: Callable[[], None], repetitions: int = 5) -> float:
    """Mesure le temps moyen d'exécution en secondes."""
    durees = []

    for _ in range(repetitions):
        debut = time.perf_counter()
        operations()
        fin = time.perf_counter()

        durees.append(fin - debut)

    return sum(durees) / repetitions
