# Time on a single work tape

## Target

For $N=2^n$ the input is a full truth table in increasing binary address order. Decide whether it has a circuit of size at most $S(n)$. Start with binary AND and OR, unary NOT and unrestricted fan-out. Specify the cost of constants, input gates and output wires for every source. Threshold shifts on an exact decision problem need an explicit reduction.

Use one fixed deterministic machine, an initially blank two-way work tape and one separate read-only input that can pause and advance, with no input rewind or external oracle. Specify whether length information is supplied, the end convention and the time spent on the final answer. The target demands worst-case time for exact membership with one answer. Do not assume an online stream of answers or mandatory resets.

## Sufficient lower bound

[Cheraghchi, Hirahara, Myrisiotis and Yoshida, Theorem 1](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2021.23) give a one-tape implication. In the [full proof of Theorem 47](https://eccc.weizmann.ac.il/report/2020/103/revision/1/download/#page=23), P equal to NP would give a fixed polynomial $p$ and one-tape time $O(Np(S))$ at suitable constructible thresholds, through McKay, Murray and Williams. The simulator's fixed polynomial degree is chosen **before** picking a small threshold exponent.

Consequently it suffices to exclude deterministic $O(N^{1.01})$ time for arbitrarily small positive rational constants $\mu$ at $S=\lfloor N^\mu\rfloor$, with the matching model and rounding. For any fixed degree $d\ge1$ one could choose such a $\mu$ with $`d\mu<0.01`$. A fixed common positive gain in place of $0.01$ works by the same argument. An $\Omega(N^{1+\mu})$ bound, even if valid for every fixed $\mu$, misses this requirement. Equality of exponents alone does not exclude big O.

## Evidence status

The [literature comparison](LITERATURE.md) distinguishes published results from recent machine-checked claims that have not been independently replayed here. The [opening argument](BASELINE.md) gives a limitation of one possible time charge. It has a Python replay and awaits independent review. It does not change any MCSP time bound or either class status.
