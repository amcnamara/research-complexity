# A zero-error list criterion and a folding restriction

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · [Required maps (9)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family) · [Cost of the maps](budget.md)

A direct description of the missing inequality uses **zero-error list recovery**. There is no requirement on how the remaining seeds behave once one of them works. Zero error here refers exclusively to coordinate membership in lists. The separate [bad position budget](errors.md) applies to the reports.

## Exact translation

Represent a label $x$ by the word $`(g_1(x),\ldots,g_D(x))`$. For a vector of integer list widths $`l_i`$, let $`M(l)`$ be the largest number of **labels** whose words lie in one product $`A_1\times\cdots\times A_D`$ with $`|A_i|\le l_i`$. The alphabets may differ. Count identical words once per label. For an injective encoding this is the usual zero-error list size, as in [Lund and Potukuchi, RANDOM 2020, Definition 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol176-approx-random2020/LIPIcs.APPROX-RANDOM.2020.30/LIPIcs.APPROX-RANDOM.2020.30.pdf#page=1).

For any $`1\le d\le N`$,

```math
 M(l)\lt d\quad\Longleftrightarrow\quad
 \text{every }d\text{-set }T\text{ has some }i\text{ with } |g_i(T)|\gt l_i . \qquad (1)
```

A box with $d$ labels supplies a counterexample on choosing any $d$ of them. Conversely, if every coordinate fails on one $d$-set, take its image lists. Thus for $`0\le s_i\lt d`$, use $`l_i=d-s_i-1`$ for at most $`s_i`$ **lost images**. If the target caps are on **labels with peers**, the same list condition is necessary and the one with $`l_i=d-\lfloor s_i/2\rfloor-1`$ is sufficient. In a bin of load $`v\ge2`$, the two contributions are $`v-1`$ and $v$. Removing labels cannot create a peer. The same absolute caps therefore apply to all smaller supports.

It would suffice to give an explicitly indexable code with $N$ distinct words, length $`D=h=N^a`$, alphabet $`B=O(dh)`$ up to logs and zero-error lists

```math
 l=d-\lfloor s/2\rfloor-1,\qquad L=d-1,\qquad
 s=O((d/h)\mathrm{polylog} N).
```

Its rate for $`B=N^{\kappa+a+o(1)}`$ would be $`(\log_B N)/D=(1+o(1))/((\kappa+a)D)`$. The allowed relative list increase $`L/l-1`$ is only $`O(\mathrm{polylog}(N)/h)`$.

## Primary comparisons

* [Lund and Potukuchi, Theorem 10, p. 30:6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol176-approx-random2020/LIPIcs.APPROX-RANDOM.2020.30/LIPIcs.APPROX-RANDOM.2020.30.pdf#page=6) get output size $`(1+\alpha)l`$ by random puncturing. At zero radius their $`\gamma=\alpha`$, $`\sigma=1/2`$, unrelated to the position exponents. With $D$ retained coordinates their length hypothesis alone is $`D\ge2560\sqrt{l/\alpha}\log|\mathcal C|`$. The starting code needs at least $N$ words. Even with $`\alpha`$ at the largest admissible order this requires exponent at least $`(\kappa+a)/2\gt a`$. Their proof allows no free choice of a succinct successful puncturing. This fails already for the necessary width $`d-s-1`$.
* [Li and Shagrithaya, RANDOM 2025, Theorem 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol353-approx-random2025/html/LIPIcs.APPROX-RANDOM.2025.53/LIPIcs.APPROX-RANDOM.2025.53.html) require alphabet at least $`l^{8R/\epsilon+6}`$ for their random linear code statement. Even $`l^6`$ exceeds $N$ here. [Jeronimo and Shagrithaya, arXiv:2510.06185v2, Corollary 6.12, PDF p. 36](https://arxiv.org/pdf/2510.06185v2#page=36) give explicit zero-error recovery for fixed list width and rate, with an alphabet bound depending on output size and slack. The theorem does not supply this growing-width, vanishing-rate guarantee in a polynomial alphabet.

**The apparent near fit in the folded case.** [Brakensiek, Chen, Dhar and Zhang, arXiv:2510.13775v2, Proposition 2.9 and Theorem 3.1, equation (8), pp. 11–12](https://arxiv.org/pdf/2510.13775v2#page=11) give the relevant comparison. Write $j$ for their folding dimension, $k$ for input dimension, $D$ for block length. The displayed condition is

```math
 \frac{k-1}{D(j-L+1)}\lt 1-\frac{\log l}{\log(L+1)} .
```

Use this with **positive denominator** and the stated subspace design. Their proof translates a bad set of $`L+1`$ words and spans a space of dimension at most $L$. Proposition 2.9 needs that dimension at most $j$. Corollary 3.2 explicitly takes a large folding parameter in the proof. Taking $`j\ge L`$ costs alphabet at least $`2^L`$. Even retuning to a smaller output bound cannot help here, since $`L\ge l`$ is necessary for an injective code on at least $l$ labels. A dimension bound for a particular bad set could help, but no such promise is available in (1).

The sign issue matters if one reads the formula outside the proof's range. Over $`\mathbb F_5`$ take $`k=2`$, $`D=3`$, $`j=1`$, with maps $`x,y,x+y`$ on pairs $`(x,y)`$. Every line meets at most one of the three distinct kernels in positive dimension. This gives the required design bound one in dimension one, and dimension zero is automatic. Set $`l=L=3`$. The left side is $`-1/3`$ and the right side is positive. Yet the three identical lists $`\{0,1,2\}`$ admit six words, among them all four with both entries binary. The translated span can have dimension two. This counterexample rules out using the negative denominator literally. It leaves the large-folding application intact.

## Evidence

[Lists.lean](Lists.lean) proves (1) for a common width, counts peer labels by summing the loads of nonsingleton bins, and proves both list implications for size $d$. The four declarations use only `propext`, `Classical.choice` and `Quot.sound` in the [pinned build](occupancy.md#reproduction-and-scope). The extension to unequal widths and smaller supports, source analysis and field example are hand arguments. [lists.py](lists.py) compares maximum box occupancy with the subset formulation in 11,583 cases on five labels, including repeated vectors and unequal widths, and checks the field example.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-maps
python3 -B "$D/lists.py"
node graph/github_math.cjs "$D/lists.md"
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Lists.lean"
)
```
