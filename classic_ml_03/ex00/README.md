# Module 3: Genetic Algorithms

Antenna frequency optimizer for Forty2, built with a genetic algorithm.

## 1. Problem

Forty2 is a historic fort on the west coast of France with weak cellular
reception. Four antenna frequencies, each between **45.0 and 50.0**, must be
tuned to get good reception in five places: dorms, kitchen, showers, cluster
and entrance.

The provided `cellular` program receives the four frequencies and returns one
reliability index per place. Its formula is unknown to us, so we search for
good values instead of calculating them.

```
$ ./cellular_linux 46.26 49.89 45.12 47.47
Cellular quality
 dorms   : 0.035
 kitchen : 2.185
 showers : 1.166
 cluster : 4.028
 entrance: 0.290
```

## 2. Requirements

- Python 3 (standard library only)
- The provided binary: `cellular_linux` or `cellular_macos`

Put the binary next to the script (or pass `--binary PATH`) and make it
executable:

```bash
chmod +x cellular_linux      # or cellular_macos
```

## 3. Usage

```bash
python3 genetic_algorithms.py
python3 genetic_algorithms.py -g 100 -p 500 -m 0.3 -c 0.9
python3 genetic_algorithms.py --mutation reset --seed 42
python3 genetic_algorithms.py --help
```

| Option | Default | Meaning |
|---|---|---|
| `-g`, `--generations` | 50 | Number of iterations |
| `-p`, `--population` | 1000 | Individuals per generation |
| `-c`, `--crossover-rate` | 0.8 | Probability of mixing two parents |
| `-m`, `--mutation-rate` | 0.15 | Probability of mutating each gene |
| `--mutation` | gaussian | `gaussian` (small step) or `reset` (new random value) |
| `--strength` | 0.3 | Size of a gaussian mutation (standard deviation) |
| `--tournament` | 3 | Candidates per tournament; higher means more pressure |
| `--elite` | 5 | Best individuals copied unchanged |
| `--immigrants` | 0.05 | Share of new random individuals |
| `--balance` | 1.0 | Weight of the weakest place in the fitness |
| `--workers` | CPU count | Parallel evaluations |
| `--seed` | none | Makes a run reproducible |
| `--binary` | auto | Path to the `cellular` binary |

## 4. Algorithm

```
Initial population (random)
        |
        v
    Evaluate  <-----------------+
        |                       |
        v                       |
  Show the best                 |
        |                       |
        v                       |
Selection -> Crossover -> Mutation (new generation)
        |
        v  after the last generation
  Best settings found
```

| Step | Function | Description |
|---|---|---|
| Initialization | `random_individual` | 4 random frequencies per individual |
| Evaluation | `evaluate` | Runs the binary and parses the 5 indices |
| Fitness | `fitness` | `average + balance * minimum` |
| Selection | `select` | Tournament selection |
| Crossover | `crossover` | Weighted blend of two parents, gene by gene |
| Mutation | `mutate` | Random change, kept inside 45.0 to 50.0 |
| New generation | `next_generation` | Elite + children + immigrants |
| Main loop | `run` | Repeats and prints the best of each generation |

### Design choices

- **Fitness:** the average rewards overall quality, and the minimum penalizes
  settings that leave one place with poor reception.
- **Elitism:** the best individuals are never lost.
- **Immigrants:** new random individuals keep the population diverse.
- **Cache:** an individual already evaluated is not evaluated again.
- **Threads:** several copies of the binary can run at the same time.

## 5. Example output

`python3 genetic_algorithms.py -g 10 -p 20 --seed 1` (shortened):

```
Gen    1: freq [47.60 46.97 47.45 45.15] fitness=2.842 | dorms=2.396 kitchen=0.285 showers=3.949 cluster=5.038 entrance=1.118
...
Gen   10: freq [47.50 46.26 46.89 47.20] fitness=3.557 | dorms=1.970 kitchen=1.049 showers=2.428 cluster=5.248 entrance=1.844

=== Best settings found ===
freq [47.50 46.26 46.89 47.20] fitness=3.557 | dorms=1.970 kitchen=1.049 showers=2.428 cluster=5.248 entrance=1.844
```

## 6. Error handling

The program stops with a clear message if the binary is missing or not
executable, if an option is out of range, if the binary's output cannot be
read, or if the user presses `Ctrl+C`.

## 7. Limitations

A genetic algorithm does not guarantee the global optimum. Different seeds may
end with different settings. More generations or a larger population explore
more, but take longer.
