# Linear cost for failures concentrated on common seeds

[Setup and exchange](exchange.md) · [One-sided polynomials](Variation.lean) · [Finite checks](check_variation.py)

A failure set shared across all deletion rows **and all their fillings** does not defeat the linear bound. In fact the failed seeds may be different for different red tables. What matters for this argument is variation *within* a table as the addresses change. The following statements allow arbitrarily many endpoints on failed seeds.

## A condition on just the red table

Keep $k,n,w,p,q,e$ and the tests of [the exchange](exchange.md#printed-model-and-witness). Use $a=w/2$ for the setup threshold. For a fixed positive integer $M$, use the post-setup threshold

```math
h=\left\lfloor\frac{w-a}{2M+1}\right\rfloor.
```

For one ordered choice, consider the three events in the [exchange count](exchange.md#counting-the-three-applications). They ask for some light accepting name on the first monitored set, on the second monitored set, or on their union with a red report. In each comparison fix the outside addresses and a setup leaf respecting the setup threshold. Count the qualifying names, **before** replacing a positive count by one.

For this ordered choice call a seed regular if, for each comparison and each such conditioning on the red deletion $J$, its count on $J$ takes at most $M$ distinct **positive values** over the remaining fillings. The values may depend on the seed, outside addresses, comparison and leaf. There is no restriction on their magnitude or on counts on the other side. This is a sufficient condition, with no assertion that the assignment's hypotheses imply regularity.

Let $`\gamma`$ be the probability of a regular seed **and** success on $J$, averaged over uniform ordered choices, the given coins and uniform fillings of $J$. Then

```math
4\left(\frac{p}{a}+\frac{4q+e}{h+1}\right)\ge(n-2)(\gamma-1/3).\qquad (1)
```

In particular a fixed gap above $1/3$ gives $`p+4q+e=\Omega(N)`$ for fixed $M$. There is no additional condition on blue failures.

## Why the comparison is exact on regular seeds

Given the conditioning above, each accepting post-setup transcript fixes at most $h$ positions in each monitored row. Every product of at most $2M+1$ transcript indicators is identically zero or fixes at most $`(2M+1)h\le w-a`$ positions **per changed field**. Their expectations agree exactly by the conditional marginals in [the transport proof](exchange.md#transport-across-at-most-six-rows). Hence the count $Z$, a sum of indicators, has equal moments through order $2M+1$ in the two conditional laws. Paths for a fixed name are disjoint. The argument allows coincidences across names.

Let $V$ be the positive values on the red side. Form the polynomials

```math
R(z)=\prod_{v\in V}(1-z/v)^2,\qquad
L(z)=1-R(z),\qquad U(z)=1+(z-1)R(z).
```

For every nonnegative integer $z$,

```math
L(z)\le [z\ne0]\le U(z).
```

At zero both polynomials vanish. At a positive element of $V$ both equal one. Their degrees are at most $2M+1$, including for empty $V$. Thus both expectations on the other side equal the nonzero probability on $J$. They trap the other nonzero probability at this same value. Average over the identically distributed setup leaves and outside words. Heavy setup leaves do not contribute to the light events. Only the values on $J$ were needed, even for the transfer out of $J$.

For each regular seed the [three comparisons](exchange.md#counting-the-three-applications) therefore lose zero. Write $F_J,F_L$ for the two conditional failure probabilities at a fixed seed and choice. On every seed we have

```math
[\text{regular}](1-F_J)\le H_f+H_g+F_L ,
```

where the right side is nonnegative even on an irregular seed. Average and use the same four charges per marked row as in the exchange. If $`\gamma\le1/3`$ then (1) is immediate, otherwise use the lower bound on the number of ordered choices. This proves (1).

## Consequences for varying seeds

If on each red deletion there is seed mass at least $2/3$ succeeding for **every** filling of that deletion, take $M=1$. On those seeds every count is either zero or one. Thus $`\gamma\ge2/3`$ and (1) is linear even if the other seeds fail with arbitrary multiplicity. The simultaneous success sets may be different on different deletions. In particular the [shared failure example](coupling.md#shared-exceptional-seeds) cannot by itself invalidate linear cost.

There is also a necessary condition under just the original hypotheses. Suppose $`B=p+4q+e=o(nk)`$. Choose any integer $`M=M(k)\ge1`$ with $`M B=o(nk)`$. Equation (1) gives $`\gamma\le1/3+o(1)`$, because $`h+1\gt(w-a)/(2M+1)`$. Success on a random ordered red deletion has probability at least $2/3$. Thus with probability at least $`1/3-o(1)`$ the sampled filling succeeds **but the same seed and ordered choice are irregular**. For some comparison, some fixed outside addresses and some light setup history, more than $M$ positive counts must occur on that deletion. At most one positive value can occur on successful fillings. The others require failures on those same coins at different fillings. These witnesses of variation may be rare. Nothing in (1) gives them a uniform lower bound on probability.

## Why more moments alone need not work

Distinct positive values can matter even if arbitrarily many fixed moments are available. The following example concerns abstract counts only. For a positive integer $l$, take $`x_0=0`$ and $`x_i=16^{i-1}`$ for $`1\le i\le l+1`$. Give them signed weights

```math
a_i=\frac{1}{\prod_{j\ne i}(x_i-x_j)} .
```

By taking the leading coefficient in Lagrange interpolation on these nodes, $`\sum_i a_i x_i^j=0`$ for $`0\le j\le l`$. The positive and negative parts after separate normalization have identical moments through order $l$. Only one law charges zero. Its zero probability is

```math
\frac{1}{1+\sum_{i\ge2,\ i\ {\rm even}}|a_i/a_0|}
\ge\frac{1}{1+(15/14)^2/15}\gt 9/10 .
```

Indeed signs alternate. For $i\ge1$ the ratio in absolute value equals $`16^{-i(i-1)/2}`$ divided by two products of factors $`1-16^{-j}`$ over initial segments of positive indices. Each product is at least $`1-\sum_{j\ge1}16^{-j}=14/15`$. For $i\ge2$ the powers sum to at most $1/15$. These are abstract random counts. Realization by endpoint tests would require additional structure.

## Verification

[Variation.lean](Variation.lean) checks the pointwise sandwiches, transfer under matching polynomial expectations and the step from regular-seed success to the charge inequality. Polynomial degree, equality of the conditional moments, the covering of the events by transcripts and the averaging over the graph family are supplied by hand. [check_variation.py](check_variation.py) tests the sign and interpolation assertions with exact rational arithmetic. It also exhibits moment-matched counts with different nonzero probabilities when no restriction is placed on the number of values.

All four Lean 4.19.0 reports use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The finite checks cover 12,360 count and support pairs and the two laws at matched orders 1 through 20.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds
python3 -B "$d/check_variation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Variation.lean")
```
