# Choosing a translation after seeing many masks

**SHARE · author proof.** This note tests how much information an adaptive reference point may use. [The weighted estimate](groups.md) gives an obstruction to choosing one such point even with separate masks at every position. [The numerical crossing test](../sf-common/calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986` also gives a decisive adverse case for the raw-loss step below. Neither implies the existence of a successful choice.

## 1. Independent masks and a single adaptive point

Use [the same root pricing and notation](boundary.md#1-statement-and-quantifiers). Let $`M=tm`$ be the number of positions. Choose mutually independent uniform masks $`s_e`$ of length $p$ for all $`e=(h,k)`$. One can choose any $`q\in Q^0`$ after seeing all of them. Fix $`0\lt\eta\le1`$ and $`u\ge0`$. If

```math
                  2^{27}(1+u)b/p\le\eta M/4 ,                         \qquad (13)
```

then

```math
 \Pr\left\{\exists q\in Q^0:
 \#\{e:d_{e,s_e}(q)\le1/2048\}\ge\eta M\right\}
 \ \le\ 2^{a+M}\exp(-u\eta M/4).                                     \qquad (14)
```

In particular along a sequence with $`b(a+tm)=o(p(tm)^2)`$, with probability tending to one **every** translation has only a vanishing fraction of these near contacts. At balance this includes $`a+b=o(n^{5/2})`$. Indeed for fixed $`\eta`$ take $`u=\eta pM/(2^{30}b)`$ for sufficiently large sizes, when $`u\ge1`$. The hypothesis makes $`uM/(a+M)`$ tend to infinity, so (13) holds and (14) tends to zero. The expression with $b$ in the denominator is used only at positive width, automatic for a full-dimensional bounded positive body.

**Proof.** For fixed $q$ put $`\rho_e=\Pr_s(d_{e,s}(q)\le 1/1024)`$. At every position with $`\rho_e\ge e^{-u}`$ weight the successful masks by $`1/\rho_e`$ and all other masks by zero. Use zero at the remaining positions. These weights obey [the nonuniform estimate (12)](groups.md#3-a-price-distribution-with-nonuniform-masks). With translation $q$ in all columns, the weighted negative amount in that estimate is at most $`W/1024`$. Thus

```math
           \#\{e:\rho_e\ge e^{-u}\}=W\le 2^{27}(1+u)b/p.
```

Suppose any point attains the event in (14). Write it as a mixture of vertices of $`Q^0`$. On each successful position the nonnegative gap is affine. At least half the mixture mass has gap at most $`1/1024`$ there. Thus some vertex meets that looser threshold at $`\eta M/2`$ or more positions. By (13) at least $`\eta M/4`$ of them have $`\rho_e\lt e^{-u}`$ for this vertex. For a fixed vertex, independence and a union bound over subsets give at most $`2^M\exp(-u\eta M/4)`$ probability of this event.

There are at most $`2^a`$ vertices. Indeed take the preimage face of each on the negative lift and record the inequalities tight throughout it. These sets distinguish the faces. At a point strict on every other inequality, a sufficiently short continuation from any other point obeying those equalities is feasible. The face property places that other point on the same face. Such a strict point exists by finite averaging and this argument allows unbounded fibers. This proves (14).

The number of independent masks matters. In an ordinary control history the mask at one time is repeated over payload positions. That sampling law need not satisfy (14). Even in the independent test, every individual price has an optimizer. The question is whether one point works at many of the prices.

## 2. A robust version of the supervisor's complementary test

For this test the masks at different positions may be arbitrarily dependent with uniform marginals. The supervisor supplied the two-draw argument for exact contacts. Here is the quantitative implication of [the fixed-point estimate (2)](boundary.md#1-statement-and-quantifiers).

Let $`\bar s`$ denote the complementary mask. The functional $`E_e=B_{e,s}+B_{e,\bar s}`$ is independent of $s$ by the price formula. Write $`d_{E_e}`$ for the gap on $`Q^0`$. At every point,

```math
 d_{e,s}(q)+d_{e,\bar s}(q)
  =d_{E_e}(q)+\delta_{e,s},\qquad
 \delta_{e,s}=\min_{Q^0}E_e-\min_{Q^0}B_{e,s}-\min_{Q^0}B_{e,\bar s}\ge0 .
```

For any adaptive choice of $q$, retain positions with both gaps at most $`1/2048`$, obtaining $I$. Repeat independently with its own choice $`q'`$ and retained set $`I'`$. In the overlap, the first draw gives $`\delta_{e,s_e}\le2/2048`$ and the second gives $`d_{E_e}(q')\le2/2048`$. Therefore $`d_{e,s_e}(q')\le1/512`$. Conditional on the second draw, the first masks have uniform marginals. By (2) and Cauchy–Schwarz,

```math
 \frac{(\mathbb E |I|)^2}{M}
 \le \sum_e\Pr(e\in I)^2=\mathbb E|I\cap I'|
 \le 2^{24}b/p.
```

This excludes retention of a fixed fraction in expectation for any adaptive rule at subcubic width, even with identical masks within a draw.

## 3. Why the numerical test does not pay the entire negative bill

[SYNTH, Sections 1–2](../sf-common/calibrated.md) gives a two-row separation at every point of the negative face of a changed pair. Use it at its stated scale $K$. At each column at most **one** row can have gap below $`K/2`$. With the nonuniform weights of (12) this exceptional row contributes at most $`e^u 2^{-p}`$ to the mask-weighted sum over positions. All other target zeros contribute gap at least $`K/2`$. Therefore, even for an arbitrary translation per column chosen using the weights, the raw bill satisfies

```math
                  L\ge(K/2)(3W/4-e^u2^{-p}).                          \qquad (15)
```

The factor $`3/4`$ is the zero probability at each fixed row, before dropping the exception. The bound holds simultaneously for all choices, including arbitrary replacements of both lifts for the changed bodies. It extends SYNTH's uniform-weight obstruction to densities up to $`e^u`$, including $`u=o(p)`$. For such $u$, any weights of total at least a fixed positive fraction of $M$ have $`L/W`$ bounded below by $`(3/8-o(1))K`$. The scale is arbitrary. No cost-proportional upper bound on this raw loss can justify a universal packing.

SYNTH charges the entire starting pair, optionally [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`, and $`O(D\log D)`$ additional inequalities on the same sequence. This remains subcubic if the starting sequence was. No cheap starting sequence is known. A change of bodies can also remove the common addition. This test does not refute a claim quantified over a favorable choice of new bodies.

The [group test (7)](groups.md#1-resource-and-assertion) measures actual payment differences after grouping. Equal common payments in two copies disappear there even when (15) diverges. An inference that a small cost forces those remaining transfers to be small is missing. The first two sections are hand arguments, with the local arithmetic of the complementary transfer checked by [Clipping.lean](Clipping.lean). Independent coverage and priority remain open.
