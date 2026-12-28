# QAOA for Maximum Independent Set

Connor Fierro · University of Delaware · Individual final project, Fall 2026

How often does a simulated quantum optimization circuit find the largest possible set of mutually nonadjacent vertices? In this experiment, the best feasible sample matched the exact solution size on **25 of 99 graphs**. On eight Barabási–Albert instances the solver returned the empty set.

[Open the notebook](MaximumIndependentSet.ipynb) · [Read the report](Report.pdf) · [Inspect the scoring tests](verify.py)

## Results

The size comparison covers 15 through 25 vertices, with three graph seeds per size and family. The times below are medians for the three 25-vertex instances in each family.

| Graph family | Matched exact size | QAOA on a local simulator | Exact classical search |
|---|---:|---:|---:|
| Erdős–Rényi | 10/33 | 10.6 min | 5.22 ms |
| Watts–Strogatz | 12/33 | 11.5 min | 6.02 ms |
| Barabási–Albert | 3/33 | 13.7 min | 4.10 ms |

These measurements include classical optimization of a simulated circuit. They show the cost of this implementation on small graphs. They cannot establish hardware performance, asymptotic scaling or quantum advantage. The recorded tables store set sizes. The three runnable examples also verify the selected vertices directly.

In a separate sweep, I varied the edge probability for 20-vertex Erdős–Rényi graphs using one graph seed. Six of the seven graphs were connected. From edge probability 0.30 to 0.40, the sampled size fell from five to four while its fraction of the optimum rose from 5/8 to 4/6. The sweep cannot isolate a causal effect of connectivity on solution quality. See Figure 3 and the discussion on page 6.

## What the solver measures

Each selected vertex earns one point and each edge with both endpoints selected costs two. The solver minimizes the corresponding QUBO cost

$$C(x)=-\sum_i x_i+2\sum_{(i,j)\in E}x_ix_j.$$

SciPy adjusts the circuit angles using the **mean cost** over 1,000 shots per evaluation. After optimization, the solver takes a final sample, rejects conflicting selections and returns the **largest feasible set observed**. NetworkX enumerates maximal cliques in the complement graph to compute the exact size.

For a concrete example, the seeded 20-vertex graph yielded a valid set of six vertices. The exact size was nine. The five-vertex path and six-vertex cycle both yielded three, matching their optima.

## Run locally

From this folder, run the fast checks with Python 3.14. They use only the standard library and load the two scoring functions directly from the notebook.

```sh
python3.14 verify.py -v
```

The first check compares every minimizing bitstring with brute-force independent sets for all 64 labeled simple graphs on four vertices. The second uses unequal shot counts to catch reversed bit order and incorrect weighting.

For the notebook, use a Python 3.14 environment. The following commands target macOS or Linux.

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install jupyterlab
python -m jupyter lab MaximumIndependentSet.ipynb
```

Choose the environment’s Python kernel and run all cells in order. The default run needs no external data or quantum hardware account.

1. **Solver and examples** runs the path, cycle and 20-vertex graph. Set `RUN_20 = False` for a quick demonstration.
2. **Experiment code** defines the sweeps. These are disabled by default and can take hours. The optional optimizer review writes a local CSV.
3. **Recorded results and plots** reads six embedded tables, checks graph counts and exact optima, and regenerates plots. New runs leave the embedded measurements intact.

The examples use fixed seeds. Numerical results and timings can vary by environment.

## Portfolio revision

This edition revises the graph structure discussion in the course report and clarifies the notebook cross-references. The experimental data and executable notebook cells are unchanged.

## AI assistance

I used AI tools, including OpenAI Codex, during this individual course project to help plan experiments, write and review code, check calculations, and draft and revise portions of the report. For this portfolio edition, Codex also prepared the README and additional scoring tests, checked the notebook against the recorded data, and helped revise the discussion of graph structure in response to instructor feedback.
