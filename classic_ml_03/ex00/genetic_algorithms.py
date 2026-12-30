#!/usr/bin/env python3
"""Genetic algorithm that optimizes the 4 antenna frequencies of Forty2."""

import argparse
import os
import platform
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

FREQ_MIN = 45.0
FREQ_MAX = 50.0
GENES = 4
LOCATIONS = ("dorms", "kitchen", "showers", "cluster", "entrance")


def find_binary(path):
    """Return the absolute path of the cellular binary."""
    if path is None:
        name = "cellular_macos" if platform.system() == "Darwin" else "cellular_linux"
        here = os.path.dirname(os.path.abspath(__file__))
        candidates = [os.path.join(d, n)
                      for d in (os.getcwd(), here)
                      for n in (name, "cellular")]
        path = next((p for p in candidates if os.path.isfile(p)), None)
    if path is None or not os.path.isfile(path):
        sys.exit("Error: cellular binary not found (use --binary PATH).")
    if not os.access(path, os.X_OK):
        sys.exit(f"Error: binary is not executable, run: chmod +x {path}")
    return os.path.abspath(path)


def random_gene():
    return round(random.uniform(FREQ_MIN, FREQ_MAX), 2)


def random_individual():
    return tuple(random_gene() for _ in range(GENES))


def evaluate(binary, individual):
    """Run the binary and return the 5 reliability indices."""
    args = [binary] + [f"{gene:.2f}" for gene in individual]
    result = subprocess.run(args, capture_output=True, text=True,
                            check=True, timeout=10)
    values = {}
    for line in result.stdout.splitlines():
        key, sep, value = line.partition(":")
        if sep:
            values[key.strip()] = float(value)
    return tuple(values[location] for location in LOCATIONS)


def fitness(indices, balance):
    """Average quality, plus a bonus for the weakest location."""
    return sum(indices) / len(indices) + balance * min(indices)


def select(ranked, size):
    """Tournament selection: the best of `size` random individuals wins.

    `ranked` is sorted from best to worst, so the lowest index wins.
    """
    return ranked[min(random.randrange(len(ranked)) for _ in range(size))]


def crossover(first, second, rate):
    """Blend two parents (arithmetic crossover), or copy the first one."""
    if random.random() >= rate:
        return first
    child = []
    for a, b in zip(first, second):
        alpha = random.random()
        child.append(round(alpha * a + (1 - alpha) * b, 2))
    return tuple(child)


def mutate(individual, rate, strategy, strength):
    """Change each gene with probability `rate`."""
    child = []
    for gene in individual:
        if random.random() < rate:
            if strategy == "reset":
                gene = random_gene()
            else:
                gene += random.gauss(0, strength)
                gene = round(min(FREQ_MAX, max(FREQ_MIN, gene)), 2)
        child.append(gene)
    return tuple(child)


def next_generation(ranked, opts):
    """Build a new population with a stable size."""
    population = ranked[:opts.elite]
    immigrants = int(opts.population * opts.immigrants)
    while len(population) < opts.population - immigrants:
        child = crossover(select(ranked, opts.tournament),
                          select(ranked, opts.tournament),
                          opts.crossover_rate)
        population.append(mutate(child, opts.mutation_rate,
                                 opts.mutation, opts.strength))
    while len(population) < opts.population:
        population.append(random_individual())
    return population


def describe(individual, indices, score):
    frequencies = " ".join(f"{gene:.2f}" for gene in individual)
    quality = " ".join(f"{name}={value:.3f}"
                       for name, value in zip(LOCATIONS, indices))
    return f"freq [{frequencies}] fitness={score:.3f} | {quality}"


def run(binary, opts):
    cache = {}
    best = None
    population = [random_individual() for _ in range(opts.population)]

    with ThreadPoolExecutor(max_workers=opts.workers) as pool:
        for generation in range(1, opts.generations + 1):
            new = list({ind for ind in population if ind not in cache})
            results = pool.map(lambda ind: evaluate(binary, ind), new)
            cache.update(zip(new, results))

            scores = {ind: fitness(cache[ind], opts.balance)
                      for ind in population}
            ranked = sorted(population, key=scores.get, reverse=True)
            leader = ranked[0]
            if best is None or scores[leader] > best[0]:
                best = (scores[leader], leader, cache[leader])

            print(f"Gen {generation:4d}: "
                  f"{describe(leader, cache[leader], scores[leader])}",
                  flush=True)
            population = next_generation(ranked, opts)

    score, individual, indices = best
    print("\n=== Best settings found ===")
    print(describe(individual, indices, score))


def bounded(cast, low, high=None):
    """argparse type that rejects values outside [low, high]."""
    def parse(text):
        try:
            value = cast(text)
        except ValueError:
            raise argparse.ArgumentTypeError(f"invalid number: {text}")
        if not (value >= low and (high is None or value <= high)):
            limit = f"between {low} and {high}" if high is not None \
                else f"at least {low}"
            raise argparse.ArgumentTypeError(f"{text} must be {limit}")
        return value
    return parse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Optimize antenna frequencies with a genetic algorithm.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    positive = bounded(int, 1)
    rate = bounded(float, 0.0, 1.0)
    parser.add_argument("-g", "--generations", type=positive, default=50)
    parser.add_argument("-p", "--population", type=bounded(int, 2),
                        default=1000)
    parser.add_argument("-c", "--crossover-rate", type=rate, default=0.8)
    parser.add_argument("-m", "--mutation-rate", type=rate, default=0.15)
    parser.add_argument("--mutation", choices=("gaussian", "reset"),
                        default="gaussian", help="mutation strategy")
    parser.add_argument("--strength", type=bounded(float, 0.0), default=0.3,
                        help="standard deviation of gaussian mutation")
    parser.add_argument("--tournament", type=positive, default=3,
                        help="selection pressure")
    parser.add_argument("--elite", type=bounded(int, 0), default=5,
                        help="best individuals copied unchanged")
    parser.add_argument("--immigrants", type=rate, default=0.05,
                        help="share of new random individuals")
    parser.add_argument("--balance", type=bounded(float, 0.0), default=1.0,
                        help="weight of the weakest location in fitness")
    parser.add_argument("--workers", type=positive, default=os.cpu_count() or 4)
    parser.add_argument("--seed", type=int, help="reproducible run")
    parser.add_argument("--binary", help="path to the cellular binary")
    opts = parser.parse_args()
    opts.elite = min(opts.elite, opts.population)
    return opts


def main():
    opts = parse_args()
    random.seed(opts.seed)
    binary = find_binary(opts.binary)
    try:
        run(binary, opts)
    except KeyboardInterrupt:
        sys.exit("\nInterrupted by user.")
    except (OSError, subprocess.SubprocessError, KeyError, ValueError) as error:
        sys.exit(f"Error: could not evaluate with the binary ({error!r}).")


if __name__ == "__main__":
    main()
