# zero-forcing

Code for the paper *A Correction to the Zero Forcing Number of the Generalized Petersen
Graphs P(n,3)* by Arnav Krishnan ([arXiv:2607.19412](https://arxiv.org/abs/2607.19412)).

## Setup

Needs a C compiler and Python 3 (standard library only).

```sh
cc -O2 -o zf zf.c
```

## Usage

| Script | Reproduces |
|---|---|
| `zf.c` | `./zf n k s` searches all s-vertex subsets of P(n,k) for a zero forcing set |
| `sweep.sh` | `./sweep.sh 3 7 20 8`: Table 1 (C); also the checks against Theorems 2.5 and 2.6 of Rashidi et al. |
| `table.py` | Table 1 for 7 <= n <= 15 (Python) |
| `check_claims.py` | Lemma 2 and Figure 2, Propositions 3 and 4, Section 4.1 and Figure 3 |

`python run_all.py` builds `zf` and runs everything, writing the outputs to `results/`.
It takes under a minute.
