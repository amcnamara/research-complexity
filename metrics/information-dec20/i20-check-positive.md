# Independent check of the three-eighths entropy bound

**CHECK · i20-check-positive · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms [the two-copy
inequality](i20-mix-positive.md) at `5fc541532` and the necessary
[fixed-bias count bound](i20-mix-weak.md) at `1596672cf`. I saw
the board summary and recorded conditional symmetry, inconsistent
parity choices, duplicated entropy costs and the small-divergence
passage as failure tests. The count proof below uses the full target,
an exact identity for normalized powers and a finite error estimate.

For a visible pairwise law $q$ on $`N=3n`$ signs let $`s_i`$ denote
the parity product on disjoint triple $i$ and let $U$ be uniform.
In nats, with arbitrary fields and cross-triple edges,

```math
D(q\Vert U)\ge\frac38\sum_{i=1}^n|\mathbb E_q s_i|.
```

Consequently for fixed $`0\lt\rho\lt1`$, the product of triples
uniform within parity at parity mean $`\rho`$ requires at least

```math
\log M_n\ge n\big(3\rho/8-g(\rho)\big)-O(n^{3/4})
```

in log mixture count at global reverse second moment at most two.
Here $`g(a)`$ is the divergence of a sign of mean $a$ from a fair
sign. The proof below also recovers the coefficient $`c_\infty`$
in the parent converse. No slope optimality or vanishing-bias
decision is claimed.

## Conditional symmetry and a single entropy budget

Sample independent copies $`X,X'`$ and put $`Z_j=X_j X'_j`$.
For any fixed mask $z$, $`q(x)q(zx)`$ factors between agreeing and
disagreeing coordinates. For a crossing edge the two interaction
terms cancel. Within either part they double. Fields vanish on the
disagreeing part, whose joint law is invariant under reversal. This
is exact for positive factors by the log expansion, and limits pose
no problem by continuity of the final inequality. The mask is related
to the domains in [Houdayer v3, section 2.1](https://arxiv.org/pdf/cond-mat/0101116v3#page=2).
Only the explicit product expansion is needed here.

Write $`p_{i,z}`$ for the law of triple $i$ given the entire mask,
$`\mu`$ for uniform on that triple, and $`C_i=\mathbb E_Z D(p_{i,Z}\Vert\mu)`$. By entropy subadditivity on the disjoint
triples and the bijection between the pair and the first copy with
its mask,

```math
\sum_i C_i\le N\log2-H(X\mid Z)
=2D(q\Vert U)-D(\mathcal L(Z)\Vert U).
```

The subtracted term is nonnegative. No entropy of a triple
conditioned on all the other triples is charged.

Orient each parity by its **unconditional** mean under $q$. Consider
one oriented sign $s$ with $`m=\mathbb E_q s\ge0`$.

- An odd number of disagreements in the triple gives zero conditional
  mean by joint reversal.
- With exactly two disagreements, the agreeing bit and product of the
  two disagreeing bits are independent conditionally on $Z$. Their
  means $a,b$ therefore give absolute conditional parity mean $`|ab|`$.
  Under the uniform reference these statistics are independent and
  fair. Data processing bounds the local divergence below by
  $`g(a)+g(b)\ge(a^2+b^2)/2\ge|ab|`$, using
  $`g''(t)=1/(1-t^2)\ge1`$ and continuity at endpoints.
- With no disagreement, average over the remaining mask first.
  Write $p$ for the original triple marginal and $`w=\sum p^2`$.
  This event has probability $w$ and conditional triple law
  $`v=p^2/w`$. Its unconditional signed contribution satisfies
  $`\sum s p^2\le m/4+w-1/8`$ by expanding the square around $`1/8`$
  and using the balance of $s$. Jensen applied to $`1/\sqrt v`$
  under $v$ on its support gives
  $`H(v)\le2\log\sum\sqrt v=-\log w`$. Consequently the event's
  share of $`C_i`$ is at least
  $`wD(v\Vert\mu)\ge w\log(8w)\ge w-1/8`$ by convexity of
  divergence and the tangent bound at $`8w=1`$.

These charges are on disjoint events. Thus $`3m/4\le C_i`$ and the
single global budget proves the bound, including opposite signs on
different triples. The definition of $`c_\infty`$ in the parent
takes a positive expected **sum** in the denominator. The sum of
absolute means dominates it.

## Direct posterior test at the global cap

Let $P$ be the product target, $`Q=\sum_j w_j q_j`$ the visible
mixture and $`T=\sum_i s_i`$. Each $`q_j`$ may be arbitrarily dense.
The cap and positivity of $P$ force full support of $Q$. Give a
target word its proposal posterior label
$`\Pr(J=j\mid X=x)=w_jq_j(x)/Q(x)`$. Then for $`u_j=P_{X\mid J=j}`$,

```math
\mathbb E_J D(u_J\Vert q_J)\le D(P\Vert Q)
\le\log\sum_x P(x)^2/Q(x)\le\log2.
```

The first step is the chain rule applied to the joint laws, which
share a posterior. The second is Jensen. No restriction to a count
slice or individual component divergence bound is needed.

## Why the comparison survives small divergence per triple

For general labels assume $`\mathbb E_J D(u_J\Vert q_J)\le nb`$
with $`b=o(1)`$. First take positive proposals. Let
$`v=q^t/\sum q^t`$ for $`0\lt t\lt1`$ and write $`\delta=1-t`$.
Substitution of $`\log v=t\log q-\log\sum q^t`$ gives

```math
\delta\big(H(v)-H(u)\big)=
D(u\Vert v)-tD(u\Vert q)+tD(v\Vert q).
```

In particular the loss of entropy is at most $`tD(u\Vert q)/\delta`$.
This identity also gives $`D(u\Vert v)\le D(u\Vert q)+\delta n\log8`$
for any $n$-triple law. It is important to use the **original**
divergence for entropy retention and the **powered** divergence
for the next-coordinate test.

Put $`a=b+1/n`$, $`\delta=a^{3/4}`$ and
$`r=\lceil n a^{1/4}\rceil`$ for all sufficiently large $n$.
Choose an independent random permutation and a prefix length uniform
from zero through $`r-1`$. Draw prefix values from the labeled target.
On the resulting record let $`u_z,q_z,v_z`$ denote the three
conditional remainder laws. The normalized power commutes with fixing
the prefix and preserves visible pairwise structure.

The chain rule at each fixed prefix length gives
$`\mathbb E D(u_z\Vert q_z)\le nb`$. Averaging the first $r$ chain
increments against the powered proposal gives the **next triple**
mean divergence at most $`n(b+\delta\log8)/r=O(a^{1/2})`$. Given
the prefix, the next index is uniform on the remainder. Hence
Pinsker and Cauchy–Schwarz bound the expected absolute change of
the remaining total parity mean by $`O(na^{1/4})`$. Explicitly,
bound the absolute difference of sums by the sum of the absolute
differences, then bound each by twice its marginal TV. The prefix
itself contributes at most $r$.

The displayed identity applied to each remainder bounds expected
entropy loss by $`nb/\delta\le na^{1/4}`$, in addition to
$`r\log8`$ for the prefix. Any fixed nonnegative $c$ satisfying
$`H(v)+c\mathbb E_v T\le n\log8`$ for all pairwise laws of all
lengths therefore gives

```math
H(X\mid J)+c\mathbb E T\le n\log8+O(na^{1/4}).
```

This includes $`c=3/8`$ and $`c=c_\infty`$, since a nonpositive
parity mean needs only the uniform entropy bound. The latter
coefficient is finite by considering any biased product of signs.
For components in the closure, at each fixed length approximate the
positive-mass components by positive pairwise laws while keeping
the joint target and its labels fixed. Finite divergence ensures
continuity on every charged atom. Increase the averaged divergence
budget by at most one nat and absorb this in the error term.

Finally $`H(P)=n(\log8-g(\rho))`$, $`\mathbb E_P T=n\rho`$ and
$`H(P)-H(X\mid J)\le\log M_n`$. Here $`b=O(1/n)`$, yielding the
claimed count bound. For $`0\lt\rho\le1/5`$, integrating
$`g''`$ gives $`g(\rho)\le\rho^2/(2(1-\rho^2))\le\rho/8`$.
Thus the fixed-bias lower limit per triple is at least $`\rho/4`$
on this range.

## Reproduction and scope

[Exact replay](i20-check-positive.py) checked 16 dense six-sign
laws, eight with hard constraints, 768 positive masks, eight
opposite-sign examples and 16 posterior lifts at fixed bias.
The direct numerical lower certificate uses
$`D(q\Vert U)\ge2(1-\sum_x\sqrt{q(x)U(x)})`$ from the log
tangent bound, rounding every square root upward by integer
arithmetic. This certificate is only for the tested examples.

[Lean](i20-check-positive.lean) at `2fd106efd` verifies
`PositiveReview.powerIdentity` and `retained` assuming the normalized
power log equation. Posterior zeros are permitted. Both and the
[parent collision check](i20-mix-positive.lean) passed with only
`propext`, `Classical.choice` and `Quot.sound`. The entropy chain
rules and mask decomposition remain handwritten. Use Lean 4.19.0
with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-positive.py
file="$PWD/metrics/information-dec20/i20-check-positive.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Related families are [442](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md)
and [738](../../branches/pairwise-menus-for-positive-triples.md).
Reopen on nondisjoint triples, extra hidden variables within a
component or a different global error budget. Priority and class
obligations are unchanged.
