"""Delivery-route genetic algorithm. Ahmed Mohammed Mahmoud AbuAlrub, 25005930."""
import random

LABELS = "ABCDEFG"
DISTANCE = [
    [0, 4, 8, 6, 7, 9, 5],
    [4, 0, 5, 7, 3, 8, 6],
    [8, 5, 0, 4, 6, 3, 7],
    [6, 7, 4, 0, 5, 6, 8],
    [7, 3, 6, 5, 0, 4, 6],
    [9, 8, 3, 6, 4, 0, 5],
    [5, 6, 7, 8, 6, 5, 0],
]
STOPS = list(range(1, 7))
SEED, POPULATION_SIZE, GENERATIONS = 25, 40, 120
CROSSOVER_RATE, MUTATION_RATE, ELITES = 0.90, 0.15, 2


def total_distance(route):
    journey = [0] + route + [0]
    return sum(DISTANCE[a][b] for a, b in zip(journey, journey[1:]))


def select_parent(population, rng):
    # The shortest of three sampled routes wins the tournament.
    return min(rng.sample(population, 3), key=total_distance)


def crossover(first, second, rng):
    # Copy a segment, then fill empty positions in the other parent's order.
    left, right = sorted(rng.sample(range(6), 2))
    child = [None] * 6
    child[left:right + 1] = first[left:right + 1]
    unused = iter(stop for stop in second if stop not in child)
    for index in range(6):
        if child[index] is None:
            child[index] = next(unused)
    return child


def solve():
    rng = random.Random(SEED)
    population = [rng.sample(STOPS, 6) for _ in range(POPULATION_SIZE)]
    for generation in range(1, GENERATIONS + 1):
        population.sort(key=total_distance)
        next_population = [route[:] for route in population[:ELITES]]
        while len(next_population) < POPULATION_SIZE:
            first = select_parent(population, rng)
            second = select_parent(population, rng)
            child = (crossover(first, second, rng)
                     if rng.random() < CROSSOVER_RATE else first[:])
            if rng.random() < MUTATION_RATE:
                a, b = rng.sample(range(6), 2)
                child[a], child[b] = child[b], child[a]
            assert sorted(child) == STOPS
            next_population.append(child)
        population = next_population
        if generation == 1 or generation % 20 == 0:
            best = min(population, key=total_distance)
            print(f"Generation {generation}: {total_distance(best)} km")
    return min(population, key=total_distance)


if __name__ == "__main__":
    best = solve()
    full_route = [0] + best + [0]
    print("Best route:", " -> ".join(LABELS[i] for i in full_route))
    print(f"Total distance: {total_distance(best)} km")
