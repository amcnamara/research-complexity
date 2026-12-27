# Two covers defeat a particular degree correction at two addresses

**Claim.** At two addresses, two irredundant full-parent covers by subcubes of width at most two can defeat **every** common selector for the finite-difference correction with the first-containing-child partition. This holds for $`2\le D\lt n/2`$ at $n$ coordinates, over every field. Both projected covers themselves admit ordinary polynomial-calculus derivations of degree at most two. Thus this diagnoses the proposed transport method, leaving the actual lifting question open.

The comparison is to [the December 19 draft, Lemma 7, equations (11)–(13), pp. 12–14](https://shmcg.github.io/papers/explicit-monotone-lower-bounds.pdf#page=12), SHA-256 `ce82e02cc1f019ac3f7bd28778c89fd22d8e6b1a88e318a9a4bc0857a1726024`. Its upper bound on the fraction of exceptions for $J$ children of width at most $r$ is $`J2^n k^{-D+r}`$. It is vacuous for $k=2$ and $`0\le r\le D\le n`$. Even the exact count of common-list coordinates, $`J\sum_{i\lt n-D}\binom ni2^i`$ on a full parent, already reaches $`2^n`$ when $`D\lt n/2`$ and $`J\ge2`$. The following tests the linear equations themselves. It is independent of other losses in the draft and of the later threshold-block release.

## First-containing partition

In cover $`c\in\{0,1\}`$ write $`v_i=u_{i,c}`$ for the bits of that fixed column of Bob's table. Use the children, **in order**,

```math
\{v_i=1,v_{i+1}=0\}\quad (i=1,\ldots,n-1),
\qquad
\{v_n=1\},
\qquad
\{v_1=0\}.
```

They cover by descent from a virtual one on the left to a virtual zero on the right. Each is uniquely necessary on a prefix of ones followed by zeros, including both constant strings. If each table goes to the first child containing it, the indicator of the **last part** is

```math
H_c(u)=\prod_{i=1}^n(1-u_{i,c}).
```

Indeed avoiding the earlier children forces a nondecreasing column ending in zero.

For selector $y$, let $`u_{y,B}`$ put ones at exactly $`(i,y_i)`$ with $`i\in B`$. The full-parent difference is

```math
\Delta_y F=\sum_{B\subseteq[n]}(-1)^{n-|B|}F(u_{y,B}).
```

Fix the selector $x$ to be simulated. The correction seeks a linear combination of these differences reproducing the parent moments at $x$ and killing each partition indicator times $`\prod_{i\in T} u_{i,x_i}`$ whenever $`|T|\lt n-D`$. The coefficient of $`\Delta_x`$ must be one, by testing the full selected monomial as in (13).

Choose $c$ to be a most frequent address of $x$. For $`T=\{i:x_i\ne c\}`$ we have $`|T|\le n/2\lt n-D`$. Then

```math
\Delta_y\left(H_c\prod_{i\in T}u_{i,x_i}\right)
=\mathbf 1_{\{x=y\}}(-1)^{n-|T|}.
```

On $T$ the monomial forces $`y_i=x_i`$ and membership in $B$. Outside $T$, if $`y_i\ne c`$ the two choices of membership cancel, and if $`y_i=c`$ only nonmembership survives. This proves the identity even in characteristic two. Thus all other differences together leave a required test nonzero. The failure persists if the correction tests only monomials at the **particular** $x$ being simulated. Two covers, with columns zero and one, suffice to exclude every common selector. Even a single cover loses all but an exponentially small fraction when $D$ is bounded below by a positive multiple of $n$ and bounded away from $n/2$ by a positive multiple of $n$, by the binomial tail.

[Pivot.lean](Pivot.lean) factors the full alternating sum over Boolean membership vectors, proves the displayed value and rules out every linear combination having unit primary coefficient. `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0, trust zero. The choice of $T$, the cover interpretation and the following positive controls are by hand.

## Why the cover still transports

First, the unprojected endpoint and descent polynomials give a degree-two derivation. Starting with $`1-v_1`$, append $`1-v_{i+1}`$ to $`1-v_i`$ by one multiplication and subtraction. Add $`v_i(1-v_{i+1})`$ to obtain $`1-v_{i+1}`$. At the end add $`v_n`$. For a projection, assign all unread cells zero in this derivation. Each restricted premise is zero or the indicator of the projected child, so this still works. This also prices the inference when a projected child is the full cube.

Second, one can replace the partition **before** choosing $x$. Keep an interval with left value one and right value zero, initially the virtual endpoints. Query its midpoint and keep the half with the same endpoint condition until adjacent. This assigns a correct child using at most $`\lceil\log_2(n+1)\rceil`$ queries. Each part indicator has multilinear degree at most this depth, by summing the path indicators. If $D$ is at least this depth, multiplying by any test monomial of degree below $n-D$ still gives degree below $n$. Every difference annihilates these products. Thus the uncorrected $`\Delta_x`$ works for **all** selectors in that range.

Neither counterexample concerns arbitrary admissible table weights or arbitrary partition choices. The two covers need not arise from a particular odd-charge DAG. They falsify a universal shortcut in the proof for general covers. They give no counterexample to the external theorem at its actual alphabet. For inner product, the test applies to the proposed route through the Index restriction by unit vectors. A direct inner-product proof can have different degrees of freedom.

[tests.py](tests.py) checks 2,046 column words through length ten for coverage, irredundancy and midpoint depth, and checks midpoint indicator degree by multilinear inversion. It evaluates 10,920 alternating sums through length six. It also tests the independent [step lemma](separators.md#a-dispersed-step-with-controlled-congestion) on 48 finite pseudometric and scale choices, including zero lengths. The 2,160 ordered-pair comparisons enumerate all subsets with exact weights and use the slightly smaller constant $3/32$. These finite tests check local identities only.
