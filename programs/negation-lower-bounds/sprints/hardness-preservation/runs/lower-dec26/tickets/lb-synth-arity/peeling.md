# Deleting whole signals at their actual weights

This is a weight-sensitive version of [Beimel and Nir, Theorem 4.1(iii) and Lemma 4.2](https://opencryptology.org/2026/2415.pdf#page=21). It supplies a second way to transfer the [reviewed real lower bound](https://github.com/amcnamara/research-complexity/blob/01f6f80267d0ba1bcd032cc0aaf2542df618e51e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md). It does not need the later descent. Compare [the earlier integer recursion](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/peeling.md) which can decrement a single multiplicity many times.

## Cost

Use the [same formal gate](span.md#definitions-and-a-sharper-parameter) on $r$ distinct Boolean signals. Write $X$ for a support and $`W(X)=\sum_{i\in X}w_i`$ for its score, with real $`w_i\ge0`$. For span $D$ form

```math
\mathcal I=\{S\subseteq [r]:W(S)\le D\},\quad
V=|\mathcal I|,\quad
K=\sum_{S\in\mathcal I}(1+r-|S|).
```

**Claim.** One gate costs $O(K)$ unary or binary monotone real gates. Alternatively $K$ ordinary span-zero gates suffice if arbitrarily long finite lists are free. The final outputs in either simulation are exact bits. Scale all weights and endpoints together in either direction without changing the estimate.

For unit weights and integer span $d$, the part of $K$ counting remaining signals is $`r\sum_{j=0}^d\binom{r-1}{j}`$, as in the source for $`r\gt0`$. At positive integer weights the number of sets $V$ is bounded by $`\sum_{j=0}^d\binom rj\le\binom{r+d}d`$, since subsets inject into multisets of size at most $d$. For example take $t$ weights one, arbitrarily many other weights strictly above $D$, and $D=t$. Then $V=2^t$, even if the number of other signals is exponential in $t$. The distinction concerns the cost of this simulation. No optimality claim is needed.

## The recurrence

Identify the formal input coordinates by $[r]$. For a deletion set $S$, put $`R=[r]\setminus S`$ and use the rule on $`X\subseteq R`$

```math
F_S(X)=F(X)\ \lor\ [W(X)+W(S)>a+D].
\qquad (4)
```

Here $F(X)$ has all deleted coordinates off. The empty deletion gives $F$. Outside $`\mathcal I`$ this is simply the displayed strict threshold, since $`F(X)=1`$ implies $`W(X)\ge a`$. At an internal state $`S\in\mathcal I`$ take the child bit $`z_i=F_{S\cup\{i\}}(X\setminus\{i\})`$ for each $`i\in R`$. Let $Z$ be the set of indices giving one.

* If $`F_S(X)=1`$, every absent index belongs to $Z$. The original support is unchanged and the overflow score can only increase.
* If $`F_S(X)=0`$, every present index lies outside $Z$. Removing it cannot make $F$ true. The overflow score is unchanged since the whole weight of that signal passes to the deletion set.

Hence the following **one ordinary slice** on the $`2|R|`$ positions of $X,Z$ computes the answer.

```math
[|X|+|Z|>|R|]\ \lor
\big([|X|+|Z|=|R|]\land F_S(X)\big).
\qquad (5)
```

The tie is a table entry. Any table on that layer defines a monotone slice on all assignments since strict containment increases cardinality. An empty remaining set gives a constant. In particular there is no recursive call to the current state. Compared with the source, (5) retains the raw positions alongside the child flags. This avoids having to infer which originals were present from a score of the children when different weights cross the top by different amounts.

## Sharing and prices

Evaluate (4) for each affordable deletion set only once, in decreasing order of its size. A fixed original input selects the same $X$ on the remaining coordinates regardless of deletion order. Every internal child is thus available for reuse. All costs below for one state with $k$ remaining signals are $`O(k+1)`$.

* **Free finite lists.** There is at most one terminal threshold per remaining signal and one slice (5). A strict test on a finite cube is constant or a weak test at the least passing score. [Rounding](span.md#two-ways-to-pay-for-the-auxiliary-bits) then realizes it with repetitions, at span zero.
* **Real gates.** Compute all sums omitting one signal using prefix and suffix sums of the remaining weighted bits. Each terminal test needs only an addition and a threshold beyond those two scans. For (5), number its bits from zero and compute two scores $`2^{2k}\sum_j u_j\pm\sum_j 2^j u_j`$. Both are increasing. Higher count strictly increases both. Different words at the same count give incomparable score pairs. One coordinatewise nondecreasing binary function, the indicator of the upward closure of the accepted pairs, realizes (5). Its description is free.

The prefix and suffix scans matter for the linear charge. Computing a new sum on $k$ bits independently for each terminal test would give a quadratic estimate.

## Consequence on the fixed host

Use the [three-slot witness](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) with $`3h\le m\le3h+2`$ bits. Substitute at each positive gate once. Write $s$ for the original size and $`V_*`$ for the maximum $V$ at a gate, at least one. The exact real lower bound from [the earlier review](https://github.com/amcnamara/research-complexity/blob/01f6f80267d0ba1bcd032cc0aaf2542df618e51e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md) gives, for some absolute $`c\gt0`$ and all sufficiently large $h$,

```math
2^{ch}\le m+O\left(1+\sum_g K_g\right)
\le O\big((s+1)(m+s+1)V_*\big).
```

It follows that $`\log_2(s+h+2)+\log_2 V_*=\Omega(h)`$. The latter also holds for input-independent finite mixtures with both caps on every draw and pointwise success at least $2/3$. Use $`O(m+1)`$ independent draws, take the majority and fix them by a bounded-trial tail bound and union over $2^m$ words. The final majority costs linear real size and the extra logarithmic charge is absorbed.

In particular $`\log V_*=o(h)`$ gives exponential size even if some gates have extremely many distinct heavy signals. This condition holds if only $O(h)$ signals per gate individually fit and the maximum number fitting together is $o(h)$, by the binomial sum estimate. A long list of different unit signals can still violate it. [The subsequent review](https://github.com/amcnamara/research-complexity/blob/ce90c4963949c0cfc1a4a567bc6e05d23b1236ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-arity/review.md) confirms equation (18) by a different argument that covers those lists.

## Verification

[Peel.lean](Peel.lean) proves the empty and terminal identities, monotonicity, and the exact slice recurrence for arbitrary finite supports and nonnegative real weights. The assembly of the shared DAG, cost and consequence for matching are by hand. With the existing [Lean 4.19.0 setup](obstruction.md#checks), from the repository root run

```sh
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-arity"
python3 -B "$ticket/peel.py"
(cd ../math && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Peel.lean")
```

The five printed declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. [peel.py](peel.py) uses [the finite tables](span.py). It checked 54,876 choices of rule and parameters through four starting signals, 417,145 shared states and 1,874,814 state inputs including 545,395 ties. It checked 679,768 terminal uses with the prefix and suffix implementation and 3,945,980 child lookups. These are finite implementation checks.
