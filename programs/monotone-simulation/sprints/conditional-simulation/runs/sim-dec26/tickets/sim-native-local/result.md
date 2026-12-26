# NATIVE handback · local positive preprocessing

**Candidate for [native](../../../../../../OBLIGATIONS.md).** Distributed negative supports still preclude guaranteed linear enlargement for every sublinear output arity, even on a single old central weight. This covers arbitrary positive DAGs with unrestricted depth and fan-out.

Use native HALF-CLIQUE on $v$ labelled vertices, $`n=\binom v2`$ input bits, threshold $`\lceil v/2\rceil`$, and analogously $V,N,K$ for the physical graph. A fixed increasing map $F$ has at most $a$ essential old inputs per physical output and $`|F(x)|=c+2|x|`$ throughout the cube. Only positions outside the negative support may vary. Require exact preservation of the native bit on the chosen block.

For each fixed $`C_0\gt0`$ there are supports $`|R|\le C_0 V^2/(\ln V)^2`$ at all sufficiently large orders such that

```math
T(v)=\sqrt{\ln v/\ln\ln v},\qquad
V=\Omega\!\left(v\max\{1,\min\{T(v),v/a\}\}\right).
```

For $`a=O(v/T(v))`$, including fixed arity, the order $`\Theta(vT(v))`$ is sharp. For $`a\le v/2048`$ it is also sharp if the correctness block starts at a central weight and includes at least $`2a`$ weights. These are worst-case placement costs. No existence of a small signed circuit with an adversarial support is asserted.

## Evidence and boundaries

* [Incidence and the common witness](https://github.com/amcnamara/research-complexity/blob/c11ff179b38c3dd26ada876ec3b4a55d621e2e85/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/force.md). Conservation bounds essential output incidence by $`2^a`$, attained by a comparison tree, and limits changes per deletion to two. At the all-ones input those two positions certify the deleted label globally. A covering count over all physical clique patterns leaves room to restore up to two lost local outputs after deleting an internal edge. The restoration would create a false positive on the promise unless a common clique already certifies every internal pair. One raw copy per label follows by isolating the other endpoints of its certifying supports.
* [Distributed argument](https://github.com/amcnamara/research-complexity/blob/3087ad0483a8135e13599bb2b6d8d41309167033/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/support.md). This recovers [the prior condition (4)](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#a-pattern-can-certify-two-labels-at-once). A link with activation probability at least $`1/8`$ certifies at most three test pairs, regardless of arity. The argument also gives separate bounds if the weight identity itself is guaranteed only on two adjacent central layers or just one layer with arbitrary offset.
* [Placement and model comparison](https://github.com/amcnamara/research-complexity/blob/3087ad0483a8135e13599bb2b6d8d41309167033/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/mapping.md). With freedom to place the vector and adjust constants, one raw copy per label suffices at the upper order. In the range $`a=o(v/T(v))`$ this is also necessary there. A four-input path and its complement yield a positive example outside comparator networks on the same doubled wires.
* [Linear-arity limit](https://github.com/amcnamara/research-complexity/blob/b3c59c521c81532e37acabf565078b1d15f26a0e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/replacement.md). A star test using $`v-1`$ inputs can replace one missing raw edge. The comparison network costs $`2(v-1)`$ binary gates and preserves the bit on all layers. This defeats the global certificate argument on test sets containing three specified vertices. The placement still uses the prior upper order for distributed supports.

## Circuit consequence

Keep eventual ordinary size $`n^{A_0}`$. Additionally assume one signed circuit of size $`N^B`$ at every sufficiently large chosen order, correct on **all** graphs in a central band of $`D\to\infty`$ consecutive weights with the stated support bound. Exponents are fixed. The physical span is $`2d-1`$ for $d$ old weights. Set $`d=\lfloor(D+1)/2\rfloor`$, $`M=\lceil n/d\rceil`$ and $`q=\lceil\log_2 M\rceil`$. With $P$ binary gates in the shared preprocessing, one exact output costs at most $q$ NOTs and

```math
P+MN^B+2n^2+4(2^q-1)+q+2M+1
\qquad\text{total gates},\qquad N=O(n\ln n/\ln\ln n).
```

This has a fixed polynomial degree for the explicit placements, including $`P=0`$ with raw duplication. A prescribed map of growing arity needs its own gate bound. There is no new saving from ordinary size alone.

## Verification, priority and next test

[Local.lean](Local.lean) and [Replace.lean](Replace.lean) cover nine finite statements. The shared Mathlib build was temporarily unavailable during checking. Both files passed after the pinned revision and compiled imports were verified, using direct Lean 4.19.0 with trust zero. [Local counts](local.py), [block tests](blocks.py) and [replacement checks](replace.py) are finite controls. The graph instantiations, random support bounds, placement and gate counts are hand proofs. Each proof note describes the scope of its checks.

The program, history and public indexes were searched for conservative maps, comparator networks, influence, positive projections and threshold counting. Historical vectors were stale. The academic snapshot includes CS citations as of 2026-11-10 with citing years from 2020, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. Reference and citation checks included preprint and journal identifiers for the comparator and minor comparisons and the preprint identifiers for the threshold and clique comparisons. The CS entry for arXiv 2601.04072 uses an earlier title. The comparison in [the proof](force.md#verification-and-comparisons) is to v3. Edition coverage, priority and independent review remain open.

A distinct next test is to count how many pairs can simultaneously lose certification by vertex replacement at $`a=O(v)`$. A single substitution can be avoided by omitting a test vertex. If only $`O(v)`$ pairs must be dropped, their omission fits the error allowance in [the support count](support.md#the-pattern-obstruction-with-variable-multiplicity). The example leaves linear enlargement on all distributed supports at this arity open.
