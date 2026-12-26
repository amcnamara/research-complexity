# Randomized bounds on one expanding host per length

**Candidate for `host`.** For every admissible length $N=3m$, $`m\ge3`$, there is one logspace-generated simple connected cubic bipartite edge expander with $N$ distinct, essential input bits. The same family works for both of the following total monotone functions, each with one Boolean output.

* PM asks whether the selected graph has a perfect matching. It belongs to P.
* EVEN asks whether every component has even order, including isolated vertices. It belongs to deterministic logspace and has a logspace-uniform binary monotone span program with one vector per input bit.

Fix the host **before** choosing an interval, resource bounds or distribution. Use arbitrary depth and sharing, binary AND and OR, charged unary NOT, and constants. Let the distribution on circuits be finite and independent of the input. Every outcome uses at most $s$ gates and at most $q$ NOTs. Let $`I=[l,l+D-1]\subseteq[0,N]`$ be a nonempty interval of integer weights containing either rounding of $N/2$. Require success probability at least $2/3$ on each input of weight in $I$, with no condition elsewhere. All logarithms below have base two.

1. At $q=0$, $`s\ge2^{\Omega(D)}`$ for all sufficiently large $D$.
2. For each fixed $`A\ge0`$, at $`s\le N^A`$ we have $`D=O_A(2^q\log N)`$ uniformly over the intervals for all large admissible $N$.
3. On the full input space the corresponding conclusions are $`s\ge2^{\Omega(N)}`$ for zero NOTs and, at polynomial size of exponent $A$,

```math
q\ge L-\lfloor\log_2 L\rfloor-O_A(1),\qquad L=\lfloor\log_2 N\rfloor.
```

The same full-input estimates follow from agreement on any such interval of length at least a fixed positive fraction of $N$, allowing the constants to depend on that fraction. The bound is on the per-outcome cap. Deterministic circuits are included.

## Source and exact length loss

Use the [exact-edge source](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/bands.md) from `neg-host` at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. At $`N_0=4n`$ it supplies the first two estimates for intervals $[2n,2n+d-1]$ with $`1\le d\le n`$, for either function separately. This is a hand theorem relying on the [fixed blueprint and packing](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md) and [checked finite implications](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). The underlying seed lower bound and separation for EVEN come from the matching construction. [The audit](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) distinguishes it from CF's randomized CLIQUE conclusion. The interval result for this particular matching family requires the additional packing.

Take $t,a$ from the [embedding lemma](cycles.md). For $`m\ge17`$ and $`a\ge9`$ set

```math
n=\left\lfloor\frac{9a-48}{13}\right\rfloor,\qquad
N_0=4n,\qquad d=\min(D,n).
```

Use the source graph for $G$. To verify the vertex budget write $`R=\lfloor4n/24\rfloor`$ for its core pairs, $E$ for its core edge count and $4n-E=9u+e$ with $`0\le e\le8`$. It adds $u$ copies of $`K_{3,3}`$ and $e$ single edges. Since $`R\le E\le3R`$, its pair count satisfies

```math
r=R+3u+e\le\frac{2R+4n+16}{3}
\le\frac{13n+48}{9}\le a,\qquad 4n\le3r.
```

The embedding therefore applies. At $`m\ge17`$ with $`a\lt9`$ use its empty source with zero pairs. Smaller lengths use the single cycle construction. The resulting hosts need no advice varying with length. The generator uses fixed finite tables from the source proof. They are existential constants, with no executable extraction of the large hard instances claimed here.

We have $`a=N/51+O(\sqrt N)`$ and $`n=3N/221+O(\sqrt N)`$. For $`t\ge450`$ even the finite inequality $`N+1\le74n`$ holds. Indeed $`3m+1\le51(t+1)^2`$ and $`13n\ge9t^2-60`$, with $`3t^2\ge1326t+5103`$ in this range. Hence $`D\le74d`$ for every $`D\le N+1`$. For $`D\le n`$ the entire width is preserved.

## Recenter once, before the coins

Choose the promised center $`w\in I`$ and put $`j=\min(w-l,d-1)`$. Center the source weight $b=2n+j$ using the embedding. The $d$ source layers now map to

```math
[w-j,\ w-j+d-1]\subseteq I.
```

If $j=w-l$ the first layer maps to $l$. Otherwise the last maps to $w$. The substitution is fixed on the entire source cube and sends weight $h$ to $w+h-b$. It preserves the predicates exactly, with a different input bit for each original edge. This also covers odd $N$ and intervals ending at the chosen center.

Precompose each circuit with that same substitution. Wire selection costs no gates, the two constants can be shared, and the new size and NOT budgets are $s+2,q$. For each source input in its band the set of successful outcomes agrees exactly with the successful outcomes on its image. There is no averaging over the promised inputs or resampling of circuits.

If the source exponent at zero NOTs is $`c\gt0`$, then $`s+2\ge2^{cd}\ge2^{cD/74}`$ for large $D$. For any fixed $A$ and large $N$, $`s\le N^A`$ gives $`s+2\le N_0^{A+1}`$ since $`N_0`$ is a fixed positive fraction of $N$ asymptotically. Using the source constant $`C_{A+1}`$ gives

```math
D\le74d\le74C_{A+1}2^q\log_2 N_0
\le74C_{A+1}2^q\log_2 N.
```

For the full input space take $D=N+1$ and apply logarithms in the polynomial case. The logarithmic correction survives without a change of leading coefficient.

For the two upper complexity claims, apply bipartite matching in polynomial time or count the parity of each vertex's component by repeated [undirected logspace reachability](https://doi.org/10.1145/1391289.1391291) with adjacency recomputed on demand. For EVEN, each edge contributes the sum of its endpoint unit vectors over the binary field. Their span contains the all-ones vector exactly when all components are even. Each column has even parity within its component, and for sufficiency one can pair each component's vertices and sum along paths joining the pairs. No reduction of EVEN to a decision oracle for PM is needed.

## Receipts

[Transfer.lean](Transfer.lean) passed with the pinned CF environment in [the replay instructions](cycles.md#dependencies-and-verification). Replace `Expansion.lean` by `Transfer.lean` for the second run. `fit_source` checks the row arithmetic. `width` checks the finite factor 74. `restrict_band` uses the CF Boolean DAG model to check the new band, same distribution, error and both costs given a substitution satisfying the predicate and weight identities. The only axioms reported for these three declarations were `propext`, `Classical.choice` and `Quot.sound`. Constructing that substitution from the wiring, the prior asymptotic estimates and the final asymptotic inferences are hand arguments.

From this directory run `python3 check.py` with Python 3.10 or later. [The controls](check.py) passed on 14 initial hosts and 1,100 embeddings with 798,468 edge occurrences, including all $`17\le m\le273`$ and both sides of six further square thresholds. They check color classes, connectivity after cycle contraction, decoding port positions, neutral pieces with all optional links off or on, and 24,348 placements. The tests include empty, irregular and saturated sources, all 128 local path states and all 530 cuts on the tori of sides 1 through 3. They check structural identities. The exponential estimates use the source theorem.
