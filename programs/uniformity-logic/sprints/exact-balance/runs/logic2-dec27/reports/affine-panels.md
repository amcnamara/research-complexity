# Sampling with fewer fixed bits per panel

28 December 2026 · Supervisor · [Decision](../../../../../OBLIGATIONS.md) · Conditional candidate

**Source decision.** Retain [PRIOR's attribution](https://github.com/amcnamara/research-complexity/blob/50a8b16a1a08ca01f95c17c81ee7621e228874c2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/sources.md#sampling-precedent-and-attribution). In Goldreich and Wigderson's author PDF dated 21 March 1997, the title page is numbered zero. [Theorem 6.2 on printed page 18](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GW94/tiny.pdf#page=19) gives an additive sampler. [Section 6.2 and Lemma 6.7 on printed page 21](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GW94/tiny.pdf#page=22) choose a common vertex uniformly and then pairwise independent indices into its neighbor list. [Equations (23) and (24) on printed page 22](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GW94/tiny.pdf#page=23) separately control the neighborhood average and the sample average relative to that neighborhood. The [Boolean sampler of Lemma 6.6](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GW94/tiny.pdf#page=21) uses every neighbor. These references concern the March copy. The [IAS record](https://www.math.ias.edu/avi/node/867) lists the earlier conference publication.

CLOCK needs a simultaneous estimate for a rare disagreement and a possibly dense count, on a dyadic domain with fixed suffixes preserving each leaf's permutation. Duplicating all draws preserves every sample average and removes every singleton hit. Thus the additive conclusion alone is insufficient. The explicit architecture is useful.

**Decision consequence.** A threshold counts hits without regard to the order of the draws. Dropping $j$ intercept bits in a modified sampler of arity $`D=2^j`$ preserves the full law of these counts after averaging over the common base. In the [earlier conditional comparison](https://github.com/amcnamara/research-complexity/blob/51c1e8c4e59acfd8876e9fab46eaa0fe22bb2a92/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/narrow-panels.md), the map width drops from $`(6+1/128)b+o(n)`$ to $`(4+1/128)b+o(n)`$. This raises the two sufficient exponents with the movement loader. The premise machine is still unknown. The [original CHECK verdict](https://github.com/amcnamara/research-complexity/blob/a5d1ce655dea95a06ef83179422586bb56bd3906/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-thresholds/review.md) covers the older construction only.

## Compressing a single stage

Work on $`H=2^m`$ old addresses. At a [CLOCK threshold step](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#one-step), take
```math
 D=2^j,\quad j\ge2,\quad
 s=\lceil j/2\rceil+\lceil\log_2 m\rceil+1,\quad Q=2^{2s}.
```
Use binary polynomial bases for the fields of sizes $Q$ and $`2^s`$. For $x$ in the larger field split its $`2s`$ bits into two elements $a$ and $c$ of the smaller field. There is no algebraic compatibility requirement between the bases. Use the [Alon, Goldreich, Håstad and Peralta shift, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10)
```math
 \psi(x)_i=\langle {\rm bin}(a^i),{\rm bin}(c)\rangle\bmod 2,
 \qquad 0\le i\lt m,\qquad a^0=1.
```
For uniform $x$, each nonconstant sign character has absolute expectation at most $`(m-1)/2^s\le 1/(2\sqrt D)`$. Its mask defines a nonzero polynomial in $a$ of degree below $m$. Outside the roots, averaging over $c$ gives zero.

Let $U$ be the binary span of the low $j$ basis vectors in the larger field and $V$ the span of the remaining basis vectors. Thus $`|U|=D`$. For the reference experiment choose a uniform $m$-bit base $z$ and independent uniform field elements $`C,B`$ of the larger field. The addresses are
```math
 z\oplus\psi(B+Cu),\quad u\in U.
 \qquad (1)
```
The indices of any two distinct slots are independent uniform field elements, by two-point interpolation. See also [Vadhan, Construction 3.23 and Proposition 3.24](https://people.seas.harvard.edu/~salil/pseudorandomness/basic.pdf#page=16).

For the actual construction choose only $C$ and a uniform independent $`y\in V`$ in addition to the base. Use
```math
 z\oplus\psi(C(y+u)),\quad u\in U .
 \qquad (2)
```
These two experiments give exactly the same distribution of the **multiset of addresses**, including multiplicities.

* Fix $`C\ne0`$. In (1), $`B/C=y+t`$ for uniform independent $`y\in V,t\in U`$. Replacing $u$ by $`u+t`$ permutes the slots. This argument works with any fixed $z$.
* For $`C=0`$ all $D$ addresses coincide. In (1) the common value is $`z\oplus\psi(B)`$, and in (2) it is $`z\oplus\psi(0)`$. Both are uniform after averaging over $z$. Keeping this slope preserves the dyadic weights. The equivalence at zero slope need not hold conditionally on $z$.

In particular the joint count law for any two old Boolean vectors agrees. The slots of (2) need not themselves have pairwise independent indices. Indeed the whole choice of suffix in (2) has only $`Q^2/D`$ equally likely possibilities, fewer than $`Q^2`$. Every fixed suffix still translates the base once per slot. Its cost in bits is
```math
 4s-j=j+4\lceil\log_2 m\rceil+4+2(j\bmod 2).
 \qquad (3)
```

## The two estimates and a limit of exact reuse

For an indicator of density $w$ use (1) for the analysis. Conditional on $z$ the two-slot expectation is the square of the conditional mean. The averaging operator multiplies every nonconstant character by a bias of magnitude at most $`1/(2\sqrt D)`$. The total squared mass on these characters is $`w(1-w)`$. Thus the two-slot expectation averaged over $z$ is at most $`w^2+w(1-w)/(4D)`$.

Take current distance $`0\lt p\lt2^{-32}`$ and the largest dyadic $`D\le 1/(4p)`$. For $J$ disagreement hits and $X$ first-string ones of density $w$, counting repetitions, set $`t_0=Dp\in(1/8,1/4]`$. The joint law transfer gives for (2)
```math
 \mathbb E J=t_0,\qquad
 \mathbb E[J(J-1)]\le t_0^2+t_0/4\le t_0/2,\qquad
 {\rm Var}(X)\le(5D/4)w(1-w)\le D/2.
```
Consequently $`J=1`$ has probability at least $`1/16`$ by subtracting the factorial moment. Losing at most $`1/32`$ for $`|X-Dw|\gt4\sqrt D`$ leaves a separating threshold among at most $`10\sqrt D`$ integers. One threshold gives distance at least $`1/(320\sqrt D)\ge 2^{-8}\sqrt p`$. This is enough for exactly the distance recurrence used before.

**Cost of reproducing this precise count law.** Suppose $K$ equally likely suffixes each specify $D$ translations of the uniform base, reproducing the hit count law of (1) even just on a singleton. There must be a suffix with all translations equal, because the reference has positive probability of $D$ hits at slope zero. Its contribution to the second factorial moment is at least $`D(D-1)/(KH)`$. The two-slot bound above with $`w=1/H`$ therefore forces
```math
 \frac1K\le\frac1H+\frac{1-1/H}{4D}.
```
For $`H\gt4D-1`$ this gives $`K\gt2D`$. With a fixed binary suffix length one needs at least $`j+2`$ bits. Equation (3) has the same leading cost when $`\log m=o(j)`$. This argument requires exact count reproduction. Other threshold families can omit the all-equal outcome. No corresponding lower bound on separation or decision is asserted.

## Effect on the moving-table comparison

Keep the [premise, second stage and interpretation of the two outputs](https://github.com/amcnamara/research-complexity/blob/51c1e8c4e59acfd8876e9fab46eaa0fe22bb2a92/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/narrow-panels.md#a-stronger-conditional-comparison-for-review). Explicitly, fix rational $`\eta\gt0`$, put $`\mu=\min(1,\eta)`$ and let $`a_t(r)=\lfloor(1+t)\log_2(r+1)\rfloor`$. At length $r$ and exponent $a$ a word counts once when there is a legal accepting history from time zero through tick $`2^a`$ inclusive. The forced bit is zero at fractions at most $`1/3`$ and one at fractions at least $`2/3`$.

Assume one deterministic procedure on separated unary length $L$ and literal table, with total time $`2^{O(L+1)}`$. At the deadline exponent $`a_\eta(L)`$, on every sufficiently large dyadic shell $`[W,2W)`$, require separately for each valid literal of at most $`\eta\log_2 W`$ bits that the number of wrong forced bits divided by $W$ is at most
```math
 1/4-2^{-\lfloor\sqrt{\mu\log_2 W}/8192\rfloor}.
```
This allows different exceptional lengths. Every fixed allowance below a quarter suffices. The onset is common to the moving family.

Set $`N=2^n`$, $`b=\lceil tn\rceil`$, $`q=2^b`$. With the cited movement loader and panel arguments, I obtain the following at every sufficiently large shell $`[N,2N)`$, for valid sources $e$ of at most $b$ bits. The procedures charge $`2^{O(N)}`$ total bit time for all indicated readings on the shell.

| Mode | Earlier $t$ | Here $t$ | Guarantee |
| --- | --- | --- | --- |
| Forced bits | $`\mu/23`$ | $`\mu/18`$ | Fewer than $`3N/q`$ mistakes per source at actual deadline exponent $`a_t(r)`$ |
| Fractions | $`\mu/28`$ | $`\mu/23`$ | Mean absolute error below $`2/q`$ for each fixed source, prefix of at most $b$ bits and fixed integer $`0\le a\le\lfloor(1+t)(n+1)\rfloor`$ |

In the second row take the fraction of **all** words of length $r$ starting with the prefix and successful at exponent $a$. A change in the first row's parameter also changes the tested deadline.

### What is reused

Let $`I=4\lceil\log_2(b+2)\rceil`$, $`J_*=2b+16I`$. Use all schedules of at most $I$ initial threshold steps with arity exponents summing to at most $`J_*`$. Indeed, writing $`u=\log_2(1/p)`$ and $v$ for its value after a successful step gives $`v\le u/2+8\le 3u/4`$ and $`j\le2(u-v)+16`$. This pays all steps until distance reaches $`2^{-32}`$. The new suffix total by (3) is at most $`J_*+O(\log^2(n+2))`$ bits. The thresholds cost at most $`J_*`$ more plus framing. Current address widths remain $`O(n)`$, since even through a first putative crossing of $`32n`$ these increments sum to at most $`2b+O(\log^2(n+2))`$.

Use the [unchanged second stage](https://github.com/amcnamara/research-complexity/blob/51c1e8c4e59acfd8876e9fab46eaa0fe22bb2a92/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/narrow-panels.md#approach-half-while-keeping-one-marginal-central) with $`k=\lfloor\sqrt b/1024\rfloor`$, $`d_0=2^{-k}`$, $`R=1024+32k`$ and $`l=4k`$. It takes arbitrary paired strings at distance at least $`2^{-32}`$. Its hypotheses concern the distance on the entire expanded space and fresh field pairs at the later gates. They do not require any ordering of the earlier slots. In particular no independence assertion about the compressed ordered indices enters. For large $n$ the second stage costs at most $`b/128+o(n)`$ more bits and yields distance at least $`1/2-3d_0`$.

Fix the entire suffix only at the end. At least one such fixing attains the average distance. Following a leaf from the last stage down, each shift is determined by a block of fixed bits up to translations already determined above it. Thus on the original $N$ addresses each leaf position gives a permutation. The total map index length is at most $`(4+1/128)b+o(n)`$, and the leaf count is bounded by $`U_*=2^{J_*+R+\lceil\log_2 l\rceil}=2^{2b+o(n)}`$.

### New costs

Index the two modes by $`f=0,1`$ respectively. In the [grid construction](https://github.com/amcnamara/research-complexity/blob/51c1e8c4e59acfd8876e9fab46eaa0fe22bb2a92/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/narrow-panels.md#grid-and-actual-clocks) use $`W=8N`$, $`M=16\cdot 2^k U_*q^f`$ columns and $`T=1024U_* M^2`$ trials. The same permutation bound charges all columns with too many inputs within $`1/(16M)`$ of a threshold. Each label is near in at most one column. At most $`M/(16q^f)`$ columns have more than $`d_0 N/U_*`$ near labels. Every other column loses at most $`d_0 N`$ rows per map to such labels. Elsewhere the probability of any empirical error on a row is at most $`64U_*M^2/T=1/16`$. All eight lengths there force the true row bit. The premise gives report error at most $`1/4-4d_0`$ eventually, since $`1024\sqrt{23}\lt8192`$. The true vector is thus within $`1/4-3d_0`$ of the replies in every map. Twice that distance is strictly below the separation. Minimizing maximum distance on all eight copies gives fewer than $`N/q`$ errors in each good column. For bits all the thresholds from $`3/8`$ to $`5/8`$ agree on the promised side. A wrong majority needs at least $`7M/16`$ mistakes in good columns, which together have fewer than $`MN/q`$ errors. For fractions, averaging the estimates at thresholds $`i/M`$, $`1\le i\le M`$, costs at most $`1/q+1/(16q)+1/M\lt2/q`$ in mean absolute error including rounding.

The literal payload length is bounded by
```math
 P\le (1+f)b+(2+f)b+(4+1/128)b+o(n)
     =(7+2f+1/128)b+o(n).
```
The terms pay for the source and optional prefix, the column, then the map. All lengths, exponents and schedule framing are included. The [movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) costs below $`(5/2)P+o(n)`$. Since $`(5/2)(7+2f+1/128)\lt18+5f`$, it fits within $`\eta\log_2 W`$ for $`t=\mu/(18+5f)`$. The fixed interpreter computes both field sizes, multiplies in the larger field, then splits the result into the two smaller-field coordinates. The larger size $`Q=O(m^2D)`$ keeps monic enumeration with trial division within $`D^2\,\mathrm{poly}(n+1)`$ per initial node. The later fields have subexponential size in $n$. Across the tree this costs $`N^{6t+o(1)}`$.

As before, $`T=N^{(6+2f)t+o(1)}=o(N)`$, so the common mask and overlapping windows fit the available seed. Pay for at most $`U_*T`$ trials and all resets, [one shared legal row history per selected trial](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence), and the true inclusive cutoff on each leaf. All branches cost at most $`N^{1+(9+2f)t+o(1)}=o(N^{1+\eta})`$. This fits the rounded physical deadline. Computing all replies including unary inputs and output, then checking $`2^N`$ candidate strings separately per column, still costs $`2^{O(N)}`$. No procedure at the premise has been established.

### Optional stronger loading premise

If the [separate CLOCK bank (8)–(11)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/bank.md) is granted, each row of the table holds throughout the rational range from the displayed $t$ up to **strictly below** $`\mu/(9+2f)`$. Its rate $`\lambda`$ satisfies $`\lambda\gt5/6`$ since the defining root is below $`5/9\lt2^{-5/6}`$. Hence $`(7+2f+1/128)/\lambda\lt9+2f`$. Increase the state numbers by one and use two initial rows to replace the first input letter by the required zero letter before loading. Start the shared empirical seed at the **second** letter. Every seed still has the same number of extensions since $`4N+T\le W`$ eventually. Renumbering and adding these two rows costs at most a constant times the sum of row count and tape count, sublinear in $P$ by (11). The successful load starts its continuation with bank heads parked. Include the polynomial setup time and the fixed continuation. The strict upper bound on $t$ pays for the branch cost above. Across this range $`k-\lfloor\sqrt{\mu\log_2 W}/8192\rfloor`$ still tends to infinity. This variant is conditional on the additional bank argument and is independent of the two movement-loader bounds.

## Verification limits

[AffinePanels.lean](AffinePanels.lean) checks slot reindexing, the zero-slope translation, suffix length, rare count arithmetic, a necessary cost inequality and the two rate comparisons for the movement loader. All six declarations passed at trust zero with warnings as errors. Run `python3 -B affine_panels.py` here. The [finite replay](affine_panels.py) compares full multiset histograms including repeated addresses. Five small fields and arities used 2,113,536 reference rows and 446,464 reduced rows, including 211,648 reduced rows with repeated positions. The histograms before averaging over the base differed in all five cases. Further checks covered 576 subsets and 11,392 field budgets. I reran [the second-stage controls](narrow_panels.py) separately.

The finite comparison does not check the entire iterative table implementation. The character estimate, composition, asymptotic charges and prior applications remain hand arguments. Review the order of averaging and fixing at (1)–(3), then the later stage and literal charges separately. Priority, unrestricted decision and the existence of a premise procedure remain open.
