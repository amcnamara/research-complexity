# Independent check of adaptive selection and repeated pinning

CHECK · `i20-check-adaptive` · 20 December 2026. Confirmed
[the adaptive criterion](i20-depend-adaptive.md) at `e3004101e`
using [the product result](i20-check-order.md). I previously
checked the [full exterior criterion](i20-check-contrast.md).
Before reading the new argument I singled out leakage from a
sample-dependent list, a second mask changing the history,
near-null sections and loss at the TV threshold. This audit
uses the overlap step of `87f82b25a` only and excludes stability
of signs alone.

Take a finite target $P$ on $n$ sites with alphabets bounded by $q$.
Zeros are allowed. A component of $Q$ has arbitrary visible factors
of arity at most $`d-1`$, including limits. A single hidden label
selects among $K$ components. For each supported $x$ and $d$-set
$B$ consider the true law on $B$ given all outside letters.
A strong law has a binary face of atom floor $s$ and absolute
alternating log contrast at least $b$, both positive. Drift is
mean TV change of the full row under true joint resampling of
the free sites, conditioning the independent mask of free probability $p$
on leaving $B$ free. All logs are natural.

If at least $`\alpha n`$ distinct sets are strong with drift
at most $`\delta`$ on mass at least $`\theta`$, TV error at
most $`\epsilon\lt\theta`$ forces $`\log K=\Omega(n)`$ at the
fixed parameters of the parent. In particular this holds with

```math
\gamma=\theta-\epsilon,\quad N=2^d,\quad t=\min(s/2,sb/(4N)),\quad \eta=\gamma t/24,\quad \delta=\gamma\eta/32 .
```

## Why the chosen list is legitimate

In a first mask cell let $R$ be the true remaining law. Acceptance
means there exists a strong reference row $`v_B`$ occurring in the
cell with expected distance of the full row from it at most $`\eta`$.
Choose the first such row and face in a fixed order. The rule
can inspect the law on all completions, never the unknown completion
itself.

A shorter disjointness check is to replace the whole conditional
kernel on $B$ by $`v_B`$. The distance of $R$ from
$`v_B\otimes R_{-B}`$ is exactly the average row distance, by
summing over exteriors. If another accepted set $D$ overlaps
$B$, projecting gives its marginal within $`\eta`$ of a product
on the two nonempty pieces. Its own reference is therefore within
$`2\eta`$ of this product. But changing a strong row by TV at most
$t$ keeps the face floor at least $`s/2`$ and changes its alternating
log sum by at most $`2Nt/s\le b/2`$. A split product positive on
that face has zero contrast. This is impossible. The related
joint-to-product TV statistic appears in [McDonald, Shalizi
and Schervish, Definition 2.1](https://arxiv.org/pdf/1103.0941#page=2).
Here the replacements use a particular reference row.

Fix a qualifying word temporarily. A qualifying set is free with
probability $`p^d`$, and fails the acceptance test conditional on
freedom with probability at most $`\delta/\eta=\gamma/32`$ by
Markov, since the word itself supplies a possible reference.
At a given site these acceptance events are disjoint. Hence at most
$`2/p^d`$ qualifying sets meet the site. Greedy packing gives
$`h\ge\alpha n p^d/(2d)`$ disjoint candidates. The free count in
this auxiliary packing has variance at most $`hp^d`$. Its lower
half-mean tail is at most $`4/(hp^d)\le\gamma/8`$ eventually.
By Markov at most $`hp^d/4`$ free members are rejected except on
probability $`\gamma/8`$. Thus with probability at least
$`\theta-\gamma/4`$ over the word and mask one can take

```math
r=\lfloor \alpha n p^{2d}/(8d)\rfloor
```

accepted groups. Order them by the first pins and mask alone.
The word-dependent packing has served only to count.

## The second partition

For every first success reveal all other coordinates and retain
a uniform $m$-subset of the $r$ groups, revealing the rest. Use
one permutation independent of the word to define these subsets
for all sizes. On failure reveal everything. For a fixed mask
and permutation, changing any final free values preserves the
first pins, list and final pins. Thus every cell is a full
coordinate section, including off the target support. Zero target
histories can be completed by singleton cells. Positive competitor
sections inherit their factors by restriction. A zero competitor
section has zero overlap.

Each retained marginal is the conditional expectation of its full
row given these pins, since the pins use only other coordinates.
Averaged over further pins its TV from the reference is at most
$`\eta`$ by convexity. The expected fraction losing the face
bounds is at most $`\gamma/24`$. Give a retained passing group
score $`k_0=s(1-1/\cosh(b/4))/(4N)`$, the verified product exponent.
Let $k$ sum these scores within a cell, zero on failures. With
$`\mu=\min(P,Q)`$, dropping from $P$ to this same submeasure costs
at most $`\epsilon`$ in successful mass for every realization.
The failure fraction can still be bounded under $P$. Consequently

```math
\frac1m\mathbb E\sum_x\mu(x)k(x)\ge k_0(\theta-\gamma/4-\epsilon-\gamma/24)=17k_0\gamma/24 .
```

This uses no uniform lower bound on the probability of a history.

## A pointwise overlap estimate

Form $V$ by preserving each cell mass of $P$ and replacing its law
by the product of retained marginals. Then $`P\ll V`$. By the
product lemma, summing over cells with geometric marginal weights
and over labels with square-root weights gives $`\sum_x w(x)\le1`$
where $`w=e^k\sqrt{VQ/K}`$. At each word,

```math
2\mu k\le \mu\log K +2w-\mu +P\log(P/V)+V-P .
```

For positive overlap use the identity
$`2k=\log K+2\log w-\log V-\log Q`$ and
$`\mu\log(w/\mu)\le w-\mu`$. Use $`\mu\le Q`$ and
$`\mu\le P`$ on the remaining logs. With $`a=P-\mu`$ the leftover
$`a\log(V/P)\le V-a`$ by the tangent bound, including $`a=0`$.
At zero overlap use $`P\log(P/V)+V-P\ge0`$ with the usual zero
convention. [Lean](i20-check-adaptive.lean) checks the inequality
from the positive-overlap log identity and support premises.
Summing gives the needed $`\log K+2+D(P\Vert V)`$ upper bound.

Given the first success and all pins outside its list, let $`f_m`$
be mean entropy of $m$ uniformly retained groups conditional on
the rest. Removing one more uniform group shows that average total
correlation is $`m(f_m-f_{m-1})-f_m`$. This also equals the average
conditional divergence to the product. Divide by $`m(m-1)`$
and telescope. Since the initial law on the list and the weighting
of success histories are common to every size,

```math
\sum_{m=l}^r \frac{\mathbb E D(P\Vert V)}{m(m-1)}\le d\log q .
```

Combining the last three displays using the weaker score fraction
$`\gamma/2`$ gives

```math
(1/(l-1)-1/r)(\log K+2)\ge k_0\gamma\log(r/l)-d\log q .
```

With $`l=\lfloor r\exp(-(1+d\log q)/(k_0\gamma))\rfloor`$ the
right side is at least one and $`l=\Theta(n)`$. This proves the
result for fixed positive margin. At equality of tolerance and
active mass, the parent's repeated visible gate and two uniform-data
components already give TV at most the active mass. Its active
groups have drift at most the probability all gate copies are free.
Thus the strict margin cannot simply be dropped.

## Checks

[Python](i20-check-adaptive.py) uses two identical visible ternary
gates and six data bits. The gate determines a matching of three
pairs with weak residual dependence from a shared reversal of
probability $`2^{-24}`$. A gate history of mass $`2^{-70}`$ is
missing from the proposal. At $`s=1/8,b=1/2,\gamma=1/2`$ and
$`p=10^{-4}`$, the diameter of possible full rows plus $`p^2`$
bounds the designated drift. The replay tests first cells with
both gates pinned and all data free. It then uses all three accepted
groups to stress 183 further sections. It checks acceptance and
distance by fractions and the entropy profile with 60-digit
decimal arithmetic. It does not infer the asymptotic count from
the small example.

A negative control takes four independent fair bits and selects
the first pair exactly when its hidden values coincide. Learning
that selection and fixing the last two bits leaves two possible
first pairs, with a rank-two table. Merely fixing those last two
would have left four possibilities and a product law. This
illicit selection violates the coordinate-section argument.
Reopen for selection inspecting unrevealed data or for changes
to the joint resampling rule.

`AdaptiveReview.point` reports only `propext`, `Classical.choice`
and `Quot.sound` under Lean 4.19.0 with Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Parent script and
Lean replay passed. All other steps are handwritten. No priority
claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-adaptive.py
file="$PWD/metrics/information-dec20/i20-check-adaptive.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
