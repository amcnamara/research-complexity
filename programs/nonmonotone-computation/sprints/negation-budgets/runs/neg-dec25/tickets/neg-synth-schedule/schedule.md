# Prescribed deletion at quadratic source size

**SYNTH · reuse · comparison for HOST and RESIDUAL.** The [supervisor's growing-deletion claim](https://github.com/amcnamara/research-complexity/blob/1b208c62bafb4f0e6928cb2deaccb54d3192f7d1/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-062058-growing.md#claim) is an infinitely-often power bound. At the requested schedule I obtain a separate **every sufficiently large length** consequence of existing layer and rank lemmas, at a weaker power. The size exponent of the source is two throughout.

## Exact first

Fix the schedules before choosing any hard length. For each sufficiently large integer $N$ put

```math
L=\lfloor\log_2 N\rfloor,\qquad
r=\lfloor\log_2 L\rfloor=\lfloor\log_2\log_2 N\rfloor,\qquad K=2^r .
```

Use one total increasing bit, essential in all $N$ coordinates. Circuits are nonuniform DAGs with binary AND and OR, charged unary NOTs including on inputs, free constants and wires, unrestricted depth and sharing. Let $u$ be the minimum size over **all** exact circuits for the chosen bit with at most $r$ NOTs. Such circuits exist by positive DNF. The exact source is allowed $2r$ NOTs and at most $`N^2`$ gates.

| Hardness input and comparison | Lower bound on $`\log_N u`$ | Lengths |
|---|---|---|
| Linear log hardness, pinned (1) | $(1-o(1))K$ | Infinitely many |
| One-shape Hall, pinned (1) | $`(64/33-o(1))K^{1/32}`$ | Infinitely many |
| Linear log hardness, direct layer and rank consequence below | $`\Omega(K/\log_2 L)`$ | Every sufficiently large |
| Dense matching, same direct construction | At most $1+o(1)$, even with zero NOTs | Every sufficiently large |

The first two entries are **specializations of the candidate**, without a proof review. In the pin's notation $t=K$, $`A=K^2-1`$, $b=K$, and $`\ln K=\ln\ln N+O(1)`$. Thus the coefficient is $`2/(1+\theta)`$ multiplying $`K^\theta`$ to leading order. The last two entries concern different constructions from the pin. A lower bound at every length with the smaller power does not imply its first row. The third row exceeds the second in magnitude using a stronger assumption.

## What the existing lemmas give directly

Assume that for every sufficiently large $m$ there is a total increasing Boolean function $`g_m`$ of ordinary size polynomial in $m$ and minimum positive size $`M(g_m)\ge2^{\lambda m}`$ for one constant $`\lambda\gt0`$. This follows from the [degree-three host premise](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107) with the [edge-slot interpretation](https://github.com/amcnamara/research-complexity/blob/e4cbf6daf035dc1fe02eab1f8f1c13c889b3ba4a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md). Hardwire the host, give each left vertex three slots, and fix missing slots. Flattening a positive computation to the all-pairs promise adds at most polynomial cost for ports and constants. Taking side $`\lfloor m/3\rfloor`$ and ignoring spare coordinates preserves a linear exponent. Selection of the host can be nonuniform. No randomized hardness is required.

**Choice of lengths.** Set

```math
D=\lfloor L/(r+1)\rfloor,\qquad B=K,\qquad m=BD-1,\qquad T=K.
```

Use the OR of $T$ disjoint copies of $`g_m`$. This is a quota with threshold one. Each copy preserves both endpoints by monotonicity and nonconstancy. The copies use at most $`Tm=O(L^3)`$ data bits. In particular, the source and the later padding both use the **original** value of $r$.

**Source.** Divide the $m+1$ weights of one copy into $B$ consecutive intervals of $D$ weights. Rank by the interval index from zero. The even cuts of twice the rank plus the output are weight thresholds. Each odd cut is the function clipped to one interval, with values zero below and one above. [Kardeş, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) and [Fathi, Lemma 29 and Proposition 31, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) give the cost bound and the use of this grouping with growing widths. Each cut costs at most $`(m+2)^D`$ times a fixed polynomial in $m$.

Use [Fathi, Proposition 11, p. 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) on the OR. Its total width is at most $`T(B-1)\le K^2-1`$, hence $2r$ NOTs suffice. The proposition states polynomial size. Here the **degree in the cut cost** matters. In the displayed construction share every local cut once, take positive counts of the ranks, form the indicated ANDs and ORs and do one bisection. The counts and all wiring gates beyond the local cuts cost a polynomial in $T,B$. Thus the whole cost before padding is at most $`L^{O(1)}(m+2)^D`$, with a fixed exponent.

For $`r\ge2`$, $`L\lt2K`$ gives $`D\le K-1`$, hence $`m+2\le K^2`$. Consequently

```math
(m+2)^D\,2^{2D}\ \le\ 2^{2(r+1)D}\ \le\ 2^{2L}\ \le\ N^2. \qquad (2)
```

Since $`D/\log L\to\infty`$, the unpadded cost is $`o(N^2)`$. Restrict all irrelevant variables to zero on the unpadded OR. With $j$ essential bits left, conjoin $N-j$ fresh bits, charging $N-j$ binary gates and no NOTs. Each old essential witness survives at fresh ones. A positive setting of the OR makes each fresh bit essential. The total fits $`N^2`$ eventually.

**Target.** Set every fresh bit to one. A receiver on the remaining essential inputs gives a circuit on the original $Tm$ bits by ignoring the discarded ones. At cut budget $u$, [Fathi, Lemma 7 and Theorem 9, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) give for this OR

```math
T w_u(g_m)\ \le\ w_u(\mathrm{OR\ of\ copies})\ \le\ K-1.
```

Here $`w_u`$ is minimum rank width with positive size at most $u$ per score cut. As $T=K$, this forces width zero on one ballot and $`u\ge M(g_m)`$. The receiver may share gates arbitrarily across blocks and change every internal signal. Since $`m=\Theta(KL/\log L)`$, this proves the third row. The choice of $N$ was arbitrary above a fixed threshold.

## What fails with the Hall input

The [reviewed one-shape separator](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) takes two shores of size $z$, with $`z^2`$ independent edge bits. It charges more than $`z^{k/200}`$ gates at $`1\le k\le z^{1/16}`$ for sufficiently large $z$. Every exact monotone matching circuit separates its two test sets. With $`z=\lfloor\sqrt m\rfloor`$ and $`k=\lfloor z^{1/16}\rfloor`$, this gives log hardness $`\Omega(m^{1/32}\log m)`$. It is a different premise from an exponential cost on a host with linearly many edges.

The obstruction for the direct substitution is stronger than a weak lower estimate. At the chosen $m$ the **whole dense matching ballot has positive size** $`2^{o(L)}`$. Indeed the monotone formula bound is $`2^{O(z)}`$. To see the bound, pad the shores to the next power of two with forced pairs. A split of the left shore into two halves allows at most $`2^z`$ choices of the corresponding equal halves on the right. A positive OR of the conjunctions of the two smaller matching predicates is exact, since the two chosen right sets partition that shore. On powers of two the log of size plus a constant is at most its value at half the length plus $O(z)$, giving the bound by a geometric sum. Here $`z=O(L/\sqrt{\log L})=o(L)`$. Taking $T$ copies, restricting and padding as above costs at most $`N+2^{o(L)}`$ positive gates.

More generally, consider the same recipe with $`T\ge K`$ identical copies and entire weight range divided into $B$ intervals, with $`T(B-1)\le K^2-1`$. Then $`B\le K`$. When the source price is certified by requiring the displayed layer factor $`(m+2)^D\le N^2`$ for maximum thickness $D$, one has $`m+1\le BD`$. If $`m\ge L`$ then $`D=O(L/\log L)`$, and smaller $m$ already fits the resulting bound. Thus $`m=O(L^2/\log L)`$ in either case. With $T$ polynomial in $L$ the same positive upper bound applies. Even for a sparse seed a positive DNF on $m$ bits costs $`O((m+1)2^m)`$, capping the power of **this recipe** at $`O(K/\log L)`$ after padding.

This limit concerns an explicit price certificate for whole ballots. It places no lower bound on the price of compiling a particular interval. In particular the pinned claim can choose children by their actual positive complexities, with a much larger parent universe. The direct recipe does not test that argument.

## If the format changes

**External randomness.** Use the pin's finite input-independent distributions of circuits, pointwise success at least $2/3$ and worst-case gate and NOT caps per draw. The direct linear-hardness comparison also works at every sufficiently large length for an **exact source and a randomized target**. Keep $D$ unchanged and take

```math
T=3(K-1)+1,\qquad B=1+\left\lfloor\frac{K^2-1}{T}\right\rfloor,\qquad m=BD-1.
```

Then $`K/3\le B\le K`$ and $`T(B-1)\le K^2-1`$. The same source and padding accounting works. Any purported target of size $u$ restricts to a law on the unpadded OR. For each pair of yes and no laws on one ballot, let $`\eta`$ be the maximum directed difference of acceptance probabilities of a positive size-$`u`$ test. [Sheshadri v2, Theorem 17, (35), p. 30](https://arxiv.org/pdf/2608.07611v2#page=30) gives

```math
K-1\ \ge\ T(1/3-\eta),\qquad \eta\ \ge\ 1/(3T).
```

The [minimax and threshold comparison in Fathi, p. 12](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) therefore bounds $`M(g_m)`$ by $`J u+2J^2`$ with $`J=\lceil36(m+1)T^2\rceil`$. The price is polynomial in $L$ times $u+1$. The loss in log size is $`O(\log L)`$ and the lower power remains $`\Omega(K/\log L)`$. A point mass supplies a randomized source as well. This covers all four formats at this coarser power. Freezing inputs passes this lower bound to internal random circuits with the same gate and NOT caps.

**Do not reuse the exact coefficient.** For the pin's sharper infinitely-often claim put $`c_s,c_t`$ equal to one for exact and three for randomized. Then

```math
b=1+\left\lfloor \frac{c_s(K^2-1)}{c_t(K-1)+1}\right\rfloor
  =\frac{c_s}{c_t}K+O(1).
```

The asserted leading coefficient of $`K^\theta`$ in $`\log_N u`$ is $`2(c_s/c_t)^\theta/(1+\theta)`$. All four choices meet $`b\ge2`$ eventually on this schedule. For other schedules retain the floors and the hypotheses on growth. In particular with one deletion, exact to randomized and positive target budget, $b=1$. This comparison then supplies no lower gap. A change of format generally changes the coefficient and may remove the integer crossing entirely.
