# Two fillings on the same coins

[Exchange](exchange.md) · [Exact moment comparison](variation.md) · [Lean](Tail.lean) · [Finite checks](check_tail.py)

How often must very large counts occur if the bit cost is sublinear? There is an answer on the red deletions alone, with fully adaptive proposals and no assumption on the target locality. The two-thirds success hypothesis still applies to both colours. It is important to use the **same coins** in this test.

Draw a uniform ordered choice in [the exchange](exchange.md#two-controls-two-promised-tables), with red deletion $J$. Draw one seed from the prescribed law, independently. Draw two independent uniform fillings of $J$. Let $R_M$ be the probability of success on the first and at least $M$ genuine nonzero target endpoints on the second, where $M\ge2$. In particular the second run fails. Count the whole event just once.

**Consequence.** For any fixed $M\ge2$ and $c\gt0$, if $`R_M\le n^{-c}`$ for all sufficiently large widths then

```math
p+4q+e=\Omega_{c,M}(N).
```

This includes a different set of globally bad seeds on every red table, with arbitrary counts on those seeds. It also allows exceptional seeds whose success varies from filling to filling and whose counts become arbitrarily large. Only the probability of the specified pair of outcomes must be small. There is no additional hypothesis on failures on blue completions.

## Quantitative statement

Put $`b=4q+e`$ and suppose $`p\le w(n-2)/192`$. Define

```math
a=w/2,\qquad h=\left\lfloor\frac{96b}{n-2}\right\rfloor.
```

The case $h=0$ is impossible. For $h\gt0$ and $3h\le w-a$ let $m$ be the largest integer with $`(2m+1)h\le w-a`$. Put $`H=\lfloor(m+1)^2/48\rfloor`$. Then for all integers $`2\le M\le 1+\max(m,H)`$,

```math
R_M\ge\frac3{256}\,2^{-\min(6Mh,18k)}.\qquad (1)
```

In particular a sublinear example along any sequence would have $h=o(k)$ and $`m\to\infty`$. For every $M$ with $`M h=o(k)`$ and $M\ge2$ the bound would be $`R_M\ge n^{-o(1)}`$. This proves the stated consequence by passing to a sequence with vanishing cost ratio if no linear bound holds. Also, the maximum number of names forced on some fillings grows at least quadratically in $m$.

## Local comparison of counts

Use the original light test, with setup threshold $a$ and post-setup threshold $h$ on each monitored row. For each of the three comparisons condition on the addresses of **all unchanged fields**, and on a light setup leaf. Keep the ordered choice and coins fixed. The unchanged fields can include some fields of a changed row. If two prescriptions agree there, sample them identically. The conditional laws have the same moments for the number $Z$ of qualifying names through order $2m+1$, exactly as in [the product argument](variation.md#why-the-comparison-is-exact-on-regular-seeds). In the third comparison the red report is required. The red deletion is one side in every comparison.

Call the conditioning regular for this comparison if **either** of the following holds across the conditional fillings of $J$.

* $Z$ has at most $m$ different positive values.
* $`Z\le H`$ everywhere.

The nonzero probabilities under the two laws differ by at most $1/48$ in either case, with no hypothesis on the count outside the red side. The first case has zero error by [the exact sandwich](variation.md#why-the-comparison-is-exact-on-regular-seeds). Include heavy setup leaves as regular, since then the light count vanishes. If $h=0$, light transcripts read no fresh changed bits and every comparison is exact on every leaf.

For the second case suppose $H\ge1$. Let $U_j$ be the Chebyshev polynomials of the second kind, given by $`U_{-1}=0`$, $U_0=1$ and $`U_{j+1}(t)=2tU_j(t)-U_{j-1}(t)`$. Set

```math
Q(z)=\frac{U_m(1-z/H)}{m+1},\qquad
L(z)=1-Q(z)^2,\qquad V(z)=1+(z-1)Q(z)^2 .
```

Since $U_m(1)=m+1$, both bounds vanish at zero. At all positive integers $`L(z)\le1\le V(z)`$. For $`0\le t\le1`$, the recurrence gives

```math
(1-t)U_m(t)^2\le(1-t^2)U_m(t)^2
\le (1-t^2)U_m(t)^2+\big(U_{m-1}(t)-tU_m(t)\big)^2=1,
```

where the last expression is invariant in $m$ and starts at one. Hence for $`0\le z\le H`$,

```math
V(z)-L(z)=zQ(z)^2\le H/(m+1)^2\le 1/48 .
```

Both probabilities are between the same two expectations by moment equality through degree $2m+1$. Their distance is at most the expected gap on the red side.

## Success must occur inside irregular classes

For each of the three comparisons a given red filling determines its conditioning class. Call the red filling exceptional if **at least one** of these classes is irregular. Let $g$ be the conditional probability of success and exceptionality for the current ordered choice and seed.

In the first comparison, the probability on $J$ of being regular for that comparison and **missing** the corresponding light event is at most $`H_f+1/48`$. Indeed sum over just those classes, using the common masses of the conditioning data. Here $H_f$ is the probability that the chosen accepting test on the first control marks a monitored row. The second comparison gives $`H_g+1/48`$ with the analogous notation. A successful nonexceptional red filling covered by both events has a unique name light on the union and reporting red. Such a filling is regular for the third comparison too. Summing over these regular classes, the red light event there has probability at most the blue failure probability plus $1/48$.

Write $x$ for the success probability on the red deletion with this seed. We have

```math
x-g\le H_f+H_g+\Pr[\text{blue failure}]+3/48 .
```

Use the [same four charges](exchange.md#counting-the-three-applications). A control marks at most

```math
D_*=\frac p a+\frac b{h+1}\le\frac{n-2}{48}
```

rows. Thus $`\mathbb E[H_f+H_g]\le4D_* /(n-2)\le1/12`$ over the ordered choices and seeds. It follows that

```math
\mathbb E g\ge 2/3-1/3-1/12-3/48=3/16 .
```

In the case $h=0$ there are no exceptional fillings, giving the claimed contradiction for that case.

## How much probability accompanies the many names?

Within any one irregular class the maximum count exceeds $H$ and the set of counts has at least $m+1$ distinct positive elements, so its maximum is at least $`1+\max(m,H)`$. Choose a filling attaining that maximum. Keep the post-setup transcripts of any $M$ of its qualifying names. Together they fix at most $6Mh$ remaining changed bits. On the conditional affine set of fillings, a consistent assignment of that many bits has probability at least $`2^{-6Mh}`$, since each new bit either has already been determined or costs a factor two. It forces $M$ different accepting names. No independent sampling of name events has been assumed.

For the other exponent in (1), the changed fields concern at most six whole pointers. Relative to the blue table the red deletion differs by the presence of three edges, each with two ports. Each pointer has four fields of $3k/4$ free bits each. The conditional fibre therefore has dimension at most $18k$. A single filling has probability at least $`2^{-18k}`$ in this class.

Write $`\delta=2^{-\min(6Mh,18k)}`$. For this ordered choice and seed let $y$ be the probability of at least $M$ nonzero endpoints on a uniform red filling. For each of the three comparisons separately, $y$ is at least $`\delta`$ times the mass of the irregular classes in that comparison. By the union bound $`3y\ge\delta g`$. Since $`x\ge g`$, independence of the two fillings conditional on the common table and coins gives

```math
R_M=\mathbb E[xy]\ge\frac{\delta}3\mathbb E[g^2]
\ge\frac{\delta}3(\mathbb E g)^2\ge\frac{3\delta}{256}.
```

This proves (1). A fixed failure cap of $1/3$ does not imply the required decay of $R_M$ for any fixed $M$.

## Verification boundary

[Tail.lean](Tail.lean) proves the recurrence invariant, normalization, pointwise sandwich and dimension-free gap bound on the specified interval. It also proves the three-set charge and final averaging inequality given their probability hypotheses. All eight printed Lean 4.19.0 reports use `propext`, `Classical.choice` and `Quot.sound` at trust zero. The polynomial degree and matching expectations, construction of the three conditioning classes, probability lower bound within each irregular class and use of the graph family are hand steps.

[check_tail.py](check_tail.py) checks the polynomial inequalities exactly for 5,018 combinations of counts and degrees. It also tests overlap of three partitions for all 6,561 disjoint pairs of success and tail sets on eight points. These checks exercise the inequalities independently of target realizability.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds
python3 -B "$d/check_tail.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Tail.lean")
```
