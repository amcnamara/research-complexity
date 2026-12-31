# Checking the rank estimate with an arbitrary offset

[Symmetric.lean](Symmetric.lean) proves a finite version of [selection, equation (5)](selection.md#3-one-random-vector-tests-many-symmetric-forms-at-once), pinned at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c`. This is a second derivation by summing ranks on successive kernels.

Let $X$ have dimension $d$ and inject linearly into symmetric forms on $E$ by $`x\mapsto S_x`$. For a list $`v_i`$ of $N$ draws in $E$, including repetitions, suppose each proper affine hyperplane misses at least $2p$ draws with $`0\lt2p\le N`$. Let $`J:E^*\to Y`$ be linear injective and $`A:X\to Y`$ linear. The theorem `symmetricRank` states that, for integer $`q\ge0`$,

```math
 4q^2N\lt pd\quad\Longrightarrow\quad
 \#\{i:\mathrm{rank}\,(x\mapsto A(x)+J(S_x(v_i,\cdot)))\gt q\}\ge p .
```

To apply it, take $X$ to be the current space of forms, and $`v_i`$ the list of signed coordinate draws in Section 2. Realize the law with $4m$ entries by giving each signed root $m$ copies and each other signed coordinate one. Repeat the entire list until $`2^{15}`$ divides $N$. Set $`p=2^{-15}N`$, $`q=\lfloor 2^{-9}\sqrt d\rfloor`$. Then $`4q^2N\le 2^{-16}dN\lt pd`$ for $`d\gt0`$, and (3) gives the miss hypothesis. This proves (5), with a strict rank excess over the real threshold.

**How the count works.** Suppose fewer than $p$ draws have rank above $q$. Pick a low-rank draw as center and subtract its map from all the other low-rank maps. Call the resulting family $`f_i`$, of rank at most $R=2q$. Compose a linear left inverse to $J$ with evaluation at each centered vector to obtain $`g_i`$. Then $`g_i f_j=g_j f_i`$. For each nonzero $x$, the hyperplane hypothesis twice gives a surviving $j$ with at least $p$ surviving $i$ satisfying $`g_i f_j(x)\ne0`$. At most $p-1$ draws were discarded.

Inside any nonzero subspace $L$ of $X$, choose such an $x$ and intersect $L$ with the kernel of $`f_j`$. The dimension lost is at most $R$. For each of the indicated $i$, the image under $`f_i`$ loses at least one dimension, since $`g_j`$ now vanishes there but detected $`f_i(x)`$ before. By induction `aggregate` gives $`p\dim L\le R\sum_i\dim f_i(L)`$. Taking $L=X$ yields $`pd\le R^2N`$, the contradiction in `escape`. The proof allows arbitrary dependence between output entries.

## Replay and coverage

Use the checkout's pinned Lean 4.19.0 and the adjacent mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root run

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Symmetric.lean")
```

All three declarations printed only `propext`, `Classical.choice` and `Quot.sound`. The list instantiation and rounding above, the existence of the binary fiber, the successive random draws, global face selection, the inequality-count implication and the examples are hand arguments. The formal check is author evidence.
