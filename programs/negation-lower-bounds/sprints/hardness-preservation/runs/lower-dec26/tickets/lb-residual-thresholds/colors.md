# Compare the winning witnesses themselves

This finite reduction needs only one comparison per observer on a given row, even when that comparison fails on the union of the rows. It will let us use ordinary threshold gates on completely unrelated subsets.

## The comparison

Let $t$ be a fixed positive integer. Let $h$ be the target, $`F_j`$ the actual Boolean answers for $`j\in[t]`$, and $G$ any auxiliary vector. Suppose we have

```math
a=(t-1)2^t+1 \qquad (1)
```

winning witnesses $`W_i`$, and for every map $`f:[a]\to[t]`$ a losing word $`N_f`$. Suppose that for all $`i,f`$ we have

```math
G(W_i)=G(N_f),\qquad
F_{f(i)}(W_i)\le F_{f(i)}(N_f). \qquad (2)
```

Then there are a winner $P$ and loser $N$ from these lists such that

```math
G(P)=G(N),\qquad F_j(P)\le F_j(N)\quad\text{for every }j. \qquad (3)
```

Color the **witnesses** by the entire vector of $t$ answers. Some color occurs at least $t$ times by (1). Take different rows $`i_j`$ of this same color, one for each $j$. Set $`f(i_j)=j`$ and fill the rest arbitrarily. Take $`P=W_{i_1}`$ and $`N=N_f`$. For each $j$,

```math
F_j(P)=F_j(W_{i_j})\le F_j(N).
```

Thus the same losing input works for all comparisons. Any decoder increasing in the answers for fixed control vector fails. The argument permits incomparable answers and does not ask which of the alternatives makes the decoder succeed.

[Colors.lean](Colors.lean) proves the multiplicity bound (`plenty`), the assignment of the labels (`assign`), and (3) from the input and comparison hypotheses (`simultaneous`). It takes arbitrary finite lists covering the labels and colors with their actual lengths. In (1) use the enumerations without repetitions. Lean 4.19.0 with warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound` for the three declarations. The existence of qualifying words satisfying (2) in the application is separate.

## The form used for the seed

Use the [joint private sets](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) and [common minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md#one-common-minimization) in the [embedding](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md#common-minimization-one-map-and-unchanged-pins). Thus $R$ is a background, $`Y_i`$ are sampled images, $`U=\bigcup_i Y_i`$, and $`R\subseteq X\subseteq R\cup U`$. For each retained row we have a qualifying support $`W_i\subseteq X`$ of size at most $k$, and a private set $`K_i\subseteq(W_i\cap Y_i)\setminus R`$ disjoint from every other witness. Each unretained row can be disabled by deleting its private set. These facts hold also after applying the common affine relabelling.

Choose a private point $`x_{ij}\in K_i`$ for each retained row and observer. Form $`N_f`$ from $X$ by disabling all unretained rows and removing $`x_{i,f(i)}`$ from every retained row. This loses by the private set property. For each $i$,

```math
R\subseteq N_f,\qquad W_i\setminus N_f=\{x_{i,f(i)}\}. \qquad (4)
```

In particular the second part of (2) follows if, for $`x=x_{ij}`$, the supplied data for observer $j$ on $`W_i`$ are at most those on $`R\cup(W_i\setminus\{x\})`$ and the readout and data are increasing. It suffices to check this on the **one sparse witness**, even for a threshold depending on nearly every position. The first part of (2) follows for increasing controls that vanish on $`R\cup U`$.

The [previous ordered comparison](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/swap.md#the-line-with-replacements) compared a word with full variable rows to the losing endpoints of a combinatorial line. That method handled nonmonotone dependence on data preserved exactly. Here the input comparison only goes in one direction. We can shrink to an actual witness and keep the whole background on the losing side, which can increase many supplied bits. This distinction will be used in estimating dense intersections.
