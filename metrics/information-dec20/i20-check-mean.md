# Independent check of the single-proposal mean bound

**CHECK · i20-check-mean · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the signed-score theorem](i20-depend-mean.md) at
`35b213265a0108e2d04e370c38d556563a1c8b82`. Prior exposure was
the [fixed orientation review](i20-check-orientation.md) and
supervisor summary. Before reading the proof I recorded ties,
sign reversals, swapping under the wrong exterior law, and extreme
proposal fields that could hide a large variance in the negative
tail. This check gives a smaller interaction coefficient and a
separate pair-difference proof of the likelihood estimate.

Let $P$ be positive on $r$ visible binary triples. At every exterior
of block $i$, its conditional law $`p_i`$ satisfies
$`\min_t p_i(t)\ge s\gt0`$ and
$`|\Delta_i|=|\sum_t\pi(t)\log p_i(t)|\ge d\gt0`$,
where $`\pi(t)=(-1)^{|t|}`$. Use natural logs. For pair $`i,j`$
let $`w_{ij}`$ be the maximum absolute log cross ratio of the
eight by eight table obtained by fixing the other blocks at their
actual values, and $`W=\sum_{i\lt j}w_{ij}`$. Put

```math
c=\max\{1,4/d\},\qquad h=dr\sqrt{\frac{s}{8(r+c\mathbb E_P W)}}.
```

For any one visible pairwise Gibbs law $Q$ on the individual bits,

```math
\log\sum_x\frac{P(x)^2}{Q(x)}\ge 2\log\cosh h\ge2h-\log 4.
```

In particular fixed positive $`s,d`$ and $`\mathbb E_P W=O(r)`$
give a lower bound of order $`\sqrt r`$ on log cost. The parent
uses $`1+4/d`$ in place of $c$. No bound on the finite fields of
$Q$ is needed. This review addresses one proposal only.

## Conditional swaps at fixed exterior

If $Q$ vanishes anywhere the cost is infinite. Otherwise each
term of $`\log Q`$ on a section depends on at most two of its
three bits. Flipping the unused bit cancels the term in the parity
sum. This identity persists for positive limits by continuity.
With $`F=\log(P/Q)`$, set
$`S_i=\mathrm{sign}(\Delta_i)\pi(x_i)/p_i(x_i)`$ and
$`S=\sum_i S_i`$. Fixing every other block, the sign is constant
and the conditional probability cancels. Hence

```math
\mathbb E_i S_i=0,\qquad \mathbb E_i S_i^2=\sum_t1/p_i(t)\le 8/s,\qquad \mathbb E_i(S_i F)=|\Delta_i|.
```

Here $`\mathbb E_i`$ integrates just block $i$ under the target
conditional. The normalization of the section of $P$ contributes
a constant which also cancels.

Fix the remaining exterior $z$ of two blocks. Write $`q_a(b)`$
for the conditional on $j$ given $`x_i=a`$ and $z$.
For two rows $`a,a'`$ the differences
$`g_b=\log q_a(b)-\log q_{a'}(b)`$ have range at most
$`w=w_{ij}(z)`$. The minimum is nonpositive and maximum
nonnegative because the rows are normalized. In particular
$`|g_b|\le w`$. Pair each even word with a different odd word by
flipping one fixed bit. The sum of the four differences of $g$
is the contrast change, at most $`4w`$ in magnitude. Ties at
the extremes are allowed. A zero contrast is excluded by $d$.

- For equal row signs the mean value theorem for the reciprocal
  in log coordinates bounds the change of $`S_j`$ at fixed $b$ by
  $`w/s`$.
- For opposite signs the change is at most $`2/s`$. The contrast
  gap forces $`4w\ge2d`$, so this costs at most $`4w/(ds)`$.

These are disjoint cases. Now fix $`x_j=b`$ and integrate over
$i$. For any bijection $`\tau`$ from even to odd words,

```math
\mathbb E_i(S_i S_j)=\mathrm{sign}(\Delta_i)\sum_{\pi(a)=1}\big(S_j(a,b,z)-S_j(\tau(a),b,z)\big).
```

The signs within $`S_j`$ may differ at the two arguments. Its
change was bounded with $b$ fixed. Thus each ordered cross
moment costs at most $`4cw/s`$ before averaging over $`b,z`$.
The row swap is an identity for a signed sum. It does not
assume that the target law is invariant under the swap.
Averaging with **the actual target weights**, counting both orders,

```math
\mathbb E_P S^2\le\frac8s(r+c\mathbb E_P W),\qquad \mathrm{Cov}_P(S,F)\ge dr.
```

Therefore $`v=\mathrm{Var}_P F\ge h^2`$ by Cauchy–Schwarz.

## A direct likelihood calculation

Let $`M=\mathbb E_P e^F`$, $`L=\log M`$. Since $P$ is positive
and $Q$ normalized, $`\mathbb E_P e^{-F}=1`$. In particular for
$`a\ge0`$ the two likelihood tails satisfy

```math
P(F\le-a)\le e^{-a},\qquad P(F\ge L+a)\le e^{-a}.
```

The parent balances both tails at $`L/2`$. Indeed
$`\mathbb E\cosh(F-L/2)=e^{L/2}`$, and the power series for
$`\cosh\sqrt x`$ on nonnegative $x$ is convex term by term.
This controls variance about the mean even if the mean is far
from the balancing center.

For an independent proof take two independent target samples and
write $`Y=F-F'`$. Then $`\mathbb E e^Y=M`$ and $Y$ is symmetric.
Let $`m_k=\mathbb E Y^{2k}`$. Subtracting the common mean before
expansion gives

```math
m_1=2v,\qquad m_2=2\mathbb E(F-\mathbb E F)^4+6v^2\ge8v^2.
```

Consequently $`m_2\ge4v m_1`$. For each $`k\ge1`$,

```math
m_{k+2}-4v m_{k+1}=4v(m_{k+1}-4v m_k)+\mathbb E[Y^{2k}(Y^2-4v)^2].
```

Inductively $`m_k\ge(4v)^k/2`$ for every positive $k$.
Summing even powers on the finite sample space gives

```math
M=\mathbb E\cosh Y\ge\frac{1+\cosh(2\sqrt v)}2=\cosh^2\sqrt v.
```

This proves the stated estimate. It also applies to the log
maximum ratio since the maximum dominates the target mean.
No truncation, bound on the field sizes or change to the
exterior distribution enters the calculation.

## Controls and limits

The [exact replay](i20-check-mean.py) uses three targets on
three blocks. In the first, for the three parity signs $`a,b,c'`$,
use base-two log weight $`2c'+ab`$ at positive $`c'`$ and
$`2c'+a+b`$ otherwise. This includes sections with no interaction
and reversals exactly at $`2w=d`$. The second target has gap two
bits, testing the other regime of the maximum. The third adds
unary terms to the first. For base-two gap $`d_2`$ and cross
ratio $`w_2`$ in bits, the replay uses the stronger rational test
$`\max(2/3,4/d_2)w_2`$ since $`\ln 2\gt2/3`$ by the first term
of its odd series at $`1/3`$.

Four parity-reversing pairings in both directions give 4,096
reversals exactly at threshold across the first and third models.
All models include equal score values on swaps. The exact mean
interaction in bits is $`520/69,4,520/69`$ respectively.
The replay checks covariance and pair differences through degree
ten for three complete-graph field multipliers including $`10^{30}`$.
Additive log normalizers cancel in those tests.

[Independent Lean](i20-check-mean.lean) verifies `ScoreReview.grow`
and `ScoreReview.allMoments` given the first two moment bounds on
$`Y^2`$. Only `propext`, `Classical.choice` and `Quot.sound` occur.
The section identities, initial moments and exponential-series
passage are handwritten. Both parent replays passed. Use Lean
4.19.0 with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-mean.py
file="$PWD/metrics/information-dec20/i20-check-mean.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Chatterjee, Lemma 1.2](https://arxiv.org/pdf/math/0604634#page=4)
concerns a pseudolikelihood score under a spin model. No external
estimation hypothesis is used here. A mixture can have nonzero
log contrast even when its components have zero contrast.
Reopen if the floor or absolute contrast gap holds only typically
or the proposal includes hidden variables. Construction claims,
mixture bounds and priority are separate.
