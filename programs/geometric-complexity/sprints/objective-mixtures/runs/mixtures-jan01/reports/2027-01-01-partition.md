# The exact exponential rate for the subset table

**Supervisor · mixtures-jan01 · 1 January 2027 · [slack and faces](../../../../../OBLIGATIONS.md).** A binary completion of partial unique disjointness can attain the covering lower bound up to a polynomial even with **disjoint rectangles**. It can also be zero on all double intersections. On restoring every numerical loss, the exponential rate is the same. This gives the exact rate in the [mixture test](../../../MODEL.md) for bodies whose winning sets depend only on the singleton frequencies. General bodies may still beat it.

For $m$ positions and **all** pairs of subsets $A,W$, set $`j=|A\cap W|`$ and $`g(j)=(j-1)(j-2)/2`$. Write $`K_m`$ for the least number of disjoint rectangles whose union contains every pair with $j=0$ and no pair with $j=1,2$. They must be disjoint even on the unspecified entries. For a nonnegative matrix $T$, let $`r_{\mathbb N}(T)`$ count products of nonnegative integer factors and $`r_+(T)`$ count products of nonnegative real factors, minimizing separately. Put $`G_m=[g(j)]`$, $`C_m^{\mathrm{sq}}=[(1-j)^2]`$ and $`R_m=r_+(G_m)`$. Then

```math
 (3/2)^m\le K_m\le 64(m+1)^4(3/2)^m,                                  \qquad (1)
```

```math
 (3/2)^m\le r_+(T)\le r_{\mathbb N}(T)
        \le (3/2)^m\exp(O(\log^2(m+2)))
         \quad(T=G_m,\ C_m^{\rm sq}).                                  \qquad (2)
```

In particular the partial table specifying just $j=0,1$ has **partition rank** between the same two bounds in (1). A partition controls multiplicity exactly. A cover allows overlaps.

The key change from the [earlier estimate](2027-01-01-colours.md) at `53178ddbd07edbe012f32e643edf872675ee3cc9` is to forget row coordinates outside one larger set containing the column. Inside that set a common colouring can recognize **all** the disjoint rows of a column at once. Columns choose a single successful block. Thus each output is zero or one, including entries that were previously paid by several fractions.

## 1. Paying for one block

Treat columns of size $q$ together. Choose a random subset $U$ by independent fair bits on $[m]$. Write $`u=|U|`$. Discard a draw with $`u\lt q`$. Otherwise take

```math
 b=\lceil\log_2(2(m+1)^2)\rceil,\qquad
 E=\mathbb F_2^{\,u-q+b},\qquad L=|E|=2^{u-q+b}.
```

Independently label each position in $U$ by a uniform element $`v_i`$ of $E$. Use zero outside $U$. A row $A$ has one colour $`c(A)=\sum_{i\in A}v_i`$. The draw is eligible for $W$ only if $`W\subseteq U`$. For such $W$, take

```math
 D_W=\mathrm{span}_{\mathbb F_2}\{v_i:i\in U\setminus W\}
 \quad\text{and}\quad \pi_W:E\longrightarrow E/D_W .
```

It succeeds for $W$ when the $q$ images $`\pi_W(v_i)`$ for $`i\in W`$ are nonzero and pairwise distinct. Conditional on the outside labels, $`|D_W|\le 2^{u-q}`$. Each zero or coincidence event has probability $`|D_W|/L`$, by uniformity and independence inside $W$. Thus

```math
 \Pr(\text{failure}\mid U,\ W\subseteq U)
 \le \left(q+\binom q2\right)2^{-b}\le 1/2 .
```

This requires no independence between different columns. It includes $q=0$ and $q=m$.

For a column assigned to this successful draw, accept exactly when $`c(A)\in D_W`$. Indeed

```math
 \pi_W(c(A))=\sum_{i\in A\cap W}\pi_W(v_i).
```

The empty sum vanishes. A single image is nonzero. Two distinct images in a binary vector space have nonzero sum. No value is prescribed for more hits.

For each colour $c$ take the rectangle

```math
 \{A:c(A)=c\}\ \times\,
 \{W: W\text{ assigned to this draw and } c\in D_W\}.
```

There are at most $L$ rectangles in a draw. The subspace depends on the column only. No index for a subspace is paid, since all columns using the same colour are in its one column set. Each column is assigned **once** and each row has exactly one colour in that draw. This proves global disjointness, including at all larger intersections. Replacing membership by nonmembership gives a simultaneous partition of the complement at the same cost.

Two controls explain the conditions. If the two labels on a column are equal and nonzero modulo the outside span, that double intersection is incorrectly accepted. If we require the raw colour to vanish, a disjoint row carrying one nonzero outside label is incorrectly rejected. A triple may genuinely be accepted, for example with labels $1,2,7$ and outside label $4$ written as three-bit vectors. Their sum is $4$.

## 2. One finite family works for all columns

For each $q$ take $`N_q=4(m+1)2^q`$ independent draws. A particular $W$ succeeds in one draw with probability at least $`2^{-q-1}`$, since including $W$ costs exactly $`2^{-q}`$. The union bound over $2^m$ columns gives failure probability at most $`2^m e^{-2(m+1)}\lt 1/4`$. In a successful family assign each column its first successful draw.

Independently of success, the expected number of colours charged in a draw at size $q$ is at most

```math
         2^{b-q}\mathbb E[2^{|U|}]
         =2^{b-q}(3/2)^m .
```

Discarded draws cost zero. The identity is the product of the means $(1+2)/2$ on the $m$ positions. Consequently the expected total across all layers is at most

```math
       \sum_{q=0}^m N_q 2^{b-q}(3/2)^m
       =4(m+1)^2 2^b(3/2)^m
       \le 16(m+1)^4(3/2)^m .
```

With probability at least $3/4$ the cost is at most four times this last bound by Markov's inequality. The two good events intersect. Fix one such family. There is no random error in the resulting table. This proves the upper bound of (1).

For the lower bounds use the [Kaibel–Weltge count, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), also proved in [the independent lists check](../tickets/om-check-lists/review.md) at `f93e0499e457245ce8f06b39f814b6ff76da0dd2`. Any rectangle avoiding one-hit pairs contains at most $2^m$ of the $3^m$ disjoint pairs. Briefly, project its disjoint pairs by deleting the final bits and call the resulting sets $`A_0,B_0,C_0`$ for endings $00,10,01$. The latter two cannot overlap. Each of $`A_0\cup B_0`$ and $`A_0\cup C_0`$ still avoids single hits across its rows and columns. Their sizes sum to at least the original count. Induct from one empty pair. Each nonnegative product has rectangular positive support and the specified zeros forbid a single hit. This also proves the lower bound for either fully specified matrix, even over the reals.

## 3. Paying for exact values

Take $a+b'=m$ with $`a=\lfloor m/2\rfloor`$. Denote hits in the first block by $j$ and in the second by $s$. Let $h$ be the zero or one paid by (1) on the actual first-block pair. As in [the earlier identity (4)](2027-01-01-colours.md#2-exact-losses-from-bounded-overlap),

```math
 g(j+s)=h g(s)+(g(j)-h)+(j-1+h)s+(1-h)\binom s2 .
```

All coefficients are nonnegative integers. At zero hits $h=1$, at one and two hits $h=0$, and at three or more hits $`g(j)\ge1`$. Individual entries at higher hits can disagree in their value of $h$ without changing the sum. Let $`T_m=r_{\mathbb N}(G_m)`$. Products of factors on the two blocks and one term per first-block row for each of the last three coefficients give

```math
       T_m\le K_a T_{b'}+2^a\left(1+b'+\binom{b'}2\right).
```

The multipliers $s$ and $`\binom s2`$ use the singleton and pair indicators in the second block. The integer factors in this step are allowed to exceed one. The disjoint partition claim concerns (1) alone.

For $`m\ge2`$ we have $`2^a\le(3/2)^m`$. Divide by $(3/2)^m$ and put $`U_m=1+T_m/(3/2)^m`$. Thus $`U_m\le 70(m+1)^4 U_{\lceil m/2\rceil}`$. There are at most $`\lceil\log_2 m\rceil`$ steps down to $`T_1\le2`$, giving (2) for $`G_m`$. The identity $`(1-j)^2=g(j)+\binom j2`$ costs at most $`\binom m2`$ further products. This gives (2) for the square as well. The argument gives a quasipolynomial overhead for the specified matrices. A polynomial overhead is open here.

## 4. Price after varying the negative body

Return to the [known common winner](../../../MODEL.md) with $`r=\lfloor n/12\rfloor`$, $k=3r$ and $D=n(n+1)/2$. Write $`B_1`$ for the minimum with the extra condition that the set of maximizing negative vertices depends only on the singleton frequencies. By the [threshold comparison](2027-01-01-thresholds.md) at `18c5ee4c42549440eb9ad71603465ca2408e01bf`,

```math
 c(3/2)^{2r}\le c R_{2r}\le B_1(n)
    \le \mathrm{poly}(n) R_{2r}
    \le (9/4)^r\exp(O(\log^2(r+2)))                                      \qquad (3)
```

for an absolute $`c\gt 0`$ and all sufficiently large $n$. The exponent is now sharp in this restricted class. The upper bound uses its same physical body with $`O(k\log k)`$ inequalities in a lift. The position tests use the **exact** $`G_m`$ on up to $2r+4$ positions, so (2) applies with only a constant factor in the exponential. All law weights, all words and vertices, all ties and all losing deficits are paid simultaneously by one factorization. This is unconditional on any external comparison body.

The upper bound carries to $B$ by minimization. The lower bound in (3) uses a common optimizer across a fixed marginal fiber. Pair-dependent winners need not satisfy this premise. The unrestricted question remains **Open**. No super-counting lower bound, polynomial affordability, full sum upper bound or class implication follows. In particular $`B\le V(C_n)`$ is one way. No change to the two lower arguments selected at [hour three](2027-01-01-124251-hour-03.md) is needed.

Separately, the factor $`\mathrm{poly}(n)R_{2r}`$ in the candidate [SWITCH outer transfer](../tickets/om-switch-outer/grid.md) at `e0b11aefc`, [DUAL fixed-body transfer](../tickets/om-dual-losers/conditional.md) at `f7042b78f` and [KERNEL centered transfer](../tickets/om-kernel-radial/thresholds.md) at `b5aa15c5a` would give the same upper rate in their respective estimates. These use their own external hypotheses. No lower rate for those bodies is asserted.

## 5. Comparison and checks

[Sergeev, 29 July 2026, v1, Theorems 1 and 2](https://arxiv.org/pdf/2607.27014v1#page=3) gives a partition bound below $1.89^m$ asymptotically and the $1.5^m$ covering rate up to a polynomial for the partial table specifying disjoint and single-hit entries. His definitions distinguish covering, nonnegative real and nonnegative integer rank. Here the column assignment and common colours give the covering rate for the stronger partition requirement and also exclude double hits. The specified quadratic tables in (2) require the additional identity. This compares mathematical statements. Priority is open. The local program and academic searches for unique disjointness and a public preprint search have incomplete coverage.

[Lean](MixturePartition.lean) verifies eight steps at trust zero. These cover the sum in the quotient, the tests at zero through two hits, the binary group cancellation, one block and colour per entry, the expected-weight step, the collision estimate, the square identity and the halving inequality. The block identity and coefficient signs are checked in [MixtureColours.lean](MixtureColours.lean). The probability argument, dimensions, rank assembly, asymptotics and physical transfer are hand proofs. Independent review of the new result is open.

[Exact controls](mixture_partition.py) for $m=1$ through $9$ assigned 1,022 columns with 150 blocks serving multiple columns. Of 1,063 tested eligible columns, 41 failed the quotient test. Among 349,524 entries the partition accepted 367 higher intersections and rejected 130,185. Every pair belonged to exactly one of the two complementary partitions. Both full numerical tables agreed on all 349,524 pairs after recursive splitting. The 2,097,144 additional suffix checks used each whole table as a first block. The size identities and inequalities passed through 256 positions.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/mixture_partition.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MixturePartition.lean")
node graph/github_math.cjs "$d/2027-01-01-partition.md"
```
