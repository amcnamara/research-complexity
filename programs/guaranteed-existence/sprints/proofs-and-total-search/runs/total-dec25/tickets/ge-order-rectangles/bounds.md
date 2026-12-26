# The signed cost of alternating rectangles

**Candidate obstruction.** Take $n$ independent rows and $n$ independent columns in the sense that **all** $`n^2`$ cells are free bits. A violation is an all-one row, an all-zero column or either alternating pattern on two rows and two columns. Charge literal products containing any such violation, with both polarities allowed on any additional cells. For a finite pointwise identity
```math
\sum_W c_W W=1
\qquad (c_W\in\mathbb R)
```
on the entire Boolean cube, discard conflicts and repetitions of a literal and merge equal products. Let $S$ count remaining nonzero terms, $`M=\sum_W|c_W|`$, and let $D$ be their maximum number of fixed cells. Then
```math
S\ge 2^{\Omega(n)},\qquad
M\ge 2^{\Omega(\sqrt n)},\qquad
D\ge 2n-1.
\qquad (6)
```
In particular quasipolynomial mass is impossible even at unrestricted degree and precision over the reals. The integer minimum mass and both minimum supports have exponential order $`2^{\Theta(n)}`$ by the [previous construction](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333`. This is a stronger obstruction than the paired projection from tournaments alone. The proof will only use the equality on ordered inputs.

## The row terms must decide the winning side

Let $`\mathcal R`$ consist of terms containing a full row of ones. On the ordered inputs of [the word lemma](words.md) at `04303b72c9ca58d807bf92fbabc664af78ee80f0`, an alternating rectangle is impossible. A zero column rules out every full row of ones. Thus
```math
f=\sum_{W\in\mathcal R} c_W W
\qquad (7)
```
on these inputs, where $f$ indicates a last row. Complementing and transposing interchanges the two types of sources. Every estimate below on row terms also holds on column terms separately.

At $m=n$ apply (1). Some $W$ in (7) needs at least $n$ vertices to cover its fixed pairs. In particular it touches every row. Since it contains one full row, at least $2n-1$ cells are fixed. This proves the degree assertion for every $`n\ge1`$.

## One fewer factorial on a fixed product

We need only bound the word functional on a **single** subcube $W$ of an $m$ by $m$ matrix. We claim
```math
|\Lambda_m(W)|\le 18^m (m-1)! .
\qquad (8)
```

Fix an order of the $m$ marked row labels. Each column has an allowed interval among these rows. A required zero means the column must follow the row, and a required one means it must precede the row. Use the last required predecessor and the first required successor. An empty interval kills the contribution. Each column expands into at most two signed deadlines, by the same rule as in [the marked observation calculation](words.md#what-a-set-of-marked-vertices-can-see). This gives at most $`2^m`$ lists of length $m$ with outside powers, each of absolute expansion cost at most $`3^{2m}`$ by (4). There are $m!$ row orders. Column labels and permutations within deadlines are already counted by the shuffle powers. With the normalization in (5) this costs at most
```math
\frac{(m-1)!\,m!}{(m!)^2}\,m!\,2^m3^{2m}
=18^m(m-1)! .
```
The endpoint powers may also be discarded when nonconstant because they never contribute to the desired basis element.

## Forcing many marked endpoints

Choose uniformly and independently an $m$-subset of rows and an $m$-subset of columns, called the block. Place all block labels after the remaining labels, with the remaining labels in a uniformly random relative order. Inside the block use the ordered inputs from (1). For every fixed placement and tail, $f$ on the whole matrix equals the winning side on the block. A fixed subcube $W$ reduces to a subcube $`W_\rho`$ inside or to zero. The restriction is the same for the entire list.

Write $`p=m/n\le1/5`$. For every fixed $W$,
```math
\Pr_\rho[\Lambda_m(W_\rho)\ne0]\le (5p)^m .
\qquad (9)
```
Choose a maximal matching of size $q$ among its fixed pairs and let $P$ be its $2q$ endpoints. They cover every fixed pair. If $a$ endpoints belong to the block, these cover the internal pairs, so $`a\ge m`$ is necessary by (1). Each specified $a$-set enters with probability at most $`p^a`$, by sampling without replacement on each side independently. Conditional on the exact intersection with $P$, at least $q-a$ matching pairs lie outside. The uniform tail order satisfies their prescribed directions with probability at most $`2^{a-q}`$, since the pairs are disjoint. This upper bound is still valid if $`a\gt q`$.

Use [the exponential moment in (5)](../../reports/2026-12-26-053558-truncated-mass.md#two-estimates-on-the-same-restriction) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431`. In this calculation the threshold is linear in the block size. With $`z=1/(5p)\ge1`$ the probability is bounded by
```math
2^{-q}\sum_{a\ge m}\binom{2q}a(2p)^a
\le z^{-m}2^{-q}(1+2pz)^{2q}
=(5p)^m (49/50)^q .
```
We use only the terms through $a=2q$. No assumption on the degrees or neighborhoods of vertices off the matching is needed.

For each restriction apply $`\Lambda_m`$ to (7). The left side is one. Some row term therefore has nonzero response. Union bounding with (9) gives
```math
|\mathcal R|\ge (n/(5m))^m.
\qquad (10)
```
Taking absolute values and then expectation, (8)–(9) give the separate estimate
```math
\sum_{W\in\mathcal R}|c_W|
\ge \frac{(n/(90m))^m}{(m-1)!}
\ge \left(\frac{n}{90m^2}\right)^m .
\qquad (11)
```
Take $`m=\lfloor n/10\rfloor`$ in (10) and $`m=\lfloor\sqrt{n/180}\rfloor`$ in (11) for sufficiently large $n$. Each right side is at least $`2^m`$. These choices prove (6). The support estimate does not bound real mass on its own because arbitrarily small nonzero coefficients are allowed. For integers $`M\ge S`$ regardless of the choice of signs.

The same proof works for an $a$ by $b$ matrix with $`n=\min(a,b)`$. Both sides still have $m$ selected vertices, now with inclusion rate at most $m/n$ on either side. The degree argument can alternatively restrict a square block of side $n$ above the rest. On the smaller side of a one-row matrix the threshold stays one. The first zero or the all-one row partitions that cube into only $b+1$ legal terms.
