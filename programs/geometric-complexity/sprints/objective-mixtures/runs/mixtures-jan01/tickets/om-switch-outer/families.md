# A large bill for the individual word families

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author adverse test of [the subexponential proof](trace.md) at `d1ce277fa2acc517dd8cf9d358d5faa4d649c3df`. Same [direct model and fixed comparison geometry](menu.md#model-and-first-adverse-tests). This is specific to the family of inequalities in [equation (5)](trace.md#2-a-certificate-for-one-family-of-words).

Consider a single true exposure at the first live prefix. Even allow separate valid first digits and witnesses for each certificate at this row. Use any collection of successful triples $`(U,D,s)`$, with $`U\cap D=\varnothing`$, covering all words of mode $01$ by the intervals $`U\subseteq V\subseteq U\cup D`$. No tree, fixed depth or common cap $s$ is imposed. Count at least one unit per distinct interval used and, within a certificate, count the nonnegative weights indexed by **all** subsets of $D$ of size at most $s$, as in (5).

There are open rows at which this charge is at least

```math
                          \exp(\Omega(\sqrt r\log r)).                \qquad (1)
```

The two charges need only be bounded individually by the budget. Identical intervals can be reused freely. In particular this applies to the displayed construction in [the depth proof](trace.md#4-nested-word-families) since on an accepted binary prefix its successful final intervals cover the words. There is no lower bound here against a simultaneous description omitting weight coordinates, a more general family than (5), or arbitrary intermediate lifts.

## One row with separated outside frequencies

Take $`t=\lfloor\sqrt r\rfloor`$ for large $r$. Use a common core of $r-t$ labels. On the $N=2r+t$ outside labels $X$ use the [tilted layer](cone.md#5-a-limit-even-after-adjoining-the-class-test), giving every $t$-set weight proportional to the sum of its local indices from one to $N$. Let $w$ be its pair frequencies. Its outside frequencies sum to $t$. Each is at most $`2t/N`$, and each pair of outsiders has joint frequency at most $`2t(t-1)/(N(N-1))`$, since the density relative to the uniform layer is at most two. Successive frequencies differ by

```math
            \frac{\binom{N-2}{t-1}}{\binom Nt\, t(N+1)/2}
                    =\frac{2(N-t)}{N(N-1)(N+1)} .
```

Thus the outside labels remain distinct even at precision $`6/C`$ by the pair readings against any core label.

Perturb to any generic full-support law $w'$ within $1/C$ of $w$ in pair maximum norm. This is possible in a relative open set by spanning. For any forced first digits at contact with $w'$ use $`A_1=\|w'\|_\infty\le1`$ and rescale the witness and weights of (4)–(5) by $`A_1/q_1`$. Denote the rescaled array by $y$. By (3) and (4) there,

```math
                         \|y-w\|_\infty\le3/C .                      \qquad (2)
```

There is no assumption that $y$ is a mixture or that different witnesses agree.

## Three possible prices

Test only words $`V\subseteq X`$ of size $`m=\lfloor t\log r\rfloor`$ with the natural log. Intervals meeting this layer have $`U\subseteq X`$. Write $`D'=D\cap X`$. For a successful certificate with $`|U|\lt t/16`$ and $`|D'|\ge7N/8`$, summing the singleton demands gives

```math
   \sum_{l\in D'}\left(P_l(y)-\sum_{j\in U}y_{lj}\right)
                  \le s\sum_S\lambda_S\le s F_U(y).                 \qquad (3)
```

Each weight covers at most $s$ labels of $D'$. At $w$ the singletons in this sum contribute at least $`3t/4`$. The cross pairs cost at most $`(t-1)|U|\cdot2t/N\le t/16`$ since each mask has exactly $t$ outsiders and $`N\ge2t^2`$. Passing to (2) costs at most $`(12k+3k^2)/C\le t/16`$, where $k=3r$. Also

```math
 F_U(y)\le 1+\binom{|U|}2\frac{2t(t-1)}{N(N-1)}
                      +\frac{36+12k+3k^2}{C}\ \le\ 9/8
```

for large $r$. Thus $`s\gt t/2`$.

The count now follows for an arbitrary family of intervals.

1. If $`|U|\ge t/16`$, the fraction of uniform $m$-sets covered is at most $`(m/N)^{|U|}\le r^{-t/64}`$ for sufficiently large $r$.
2. Otherwise, if $`|D'|\lt7N/8`$, the available union has size at most $`15N/16`$ on $X$. The fraction covered is at most $`(15/16)^m`$.
3. In the remaining case (3) forces a charge of at least $`\binom{|D'|}{\lfloor t/2\rfloor}\ge t^{\lfloor t/2\rfloor}`$ within that certificate.

Both fraction bounds follow by multiplying the successive factors for sampling without replacement. Either the third price occurs or a union bound on the first two gives (1).

## Checks

[Exact controls](families.py) check 102 outsider marginals and 37 growing layers, including error estimates, counting inequalities and integer caps. The sampled layer sizes use a binary length in place of a natural logarithm, within a constant factor. [Lean](Families.lean) checks (3) given the incidence bounds, the scalar consequence, one factor in the hypergeometric comparison and the union count. Four trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The estimates on the growing layer, coverage, size charges and interpretation of (2) are hand proofs. The [original source scope](trace.md#6-what-has-been-checked) still applies. This does not change the upper bound or establish priority.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/families.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Families.lean")
```
