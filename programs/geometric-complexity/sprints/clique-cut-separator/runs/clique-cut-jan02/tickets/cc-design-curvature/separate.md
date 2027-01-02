# Choosing a separate summary for each payment

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [replay](separate.py) · [arithmetic](Separate.lean)

The [many-cell example](recovery.md) has an easy payment when each cell gets its own count. Here the difficulty is choosing **which counts**. The observations used to select each summary matter even when the real coefficients, the payments using a summary and the exceptions for each use are completely input dependent. The [switching argument](switch.md) below will let different selectors see different bits of the same input.

## What one map can supply

Take $m$ Boolean variables and $h+2$ further Boolean controls. Fix one layout of the designated cuts, on which each physical label indicator is constant, a bit, or its complement. For each $`v\in\{-1,0,1\}^m`$ take as active literals all positive controls, the positive literals at entries $1$, and the negative literals at entries $-1$. There is one all-miss assignment with unused bits set to zero. Write $`j_v`$ for the number of true active literals. Consider a genuine input whose loss on these cuts is a positive multiple of

```math
          g(j_v)=(j_v-1)(j_v-2)/2.
```

An elementary realization at $`s\ge m+h+4`$ uses two markers, one opposite pair per bit and fills the rest of the $3s$ labels with fillers. Use the mask of active literals, two masks with respectively one and two markers and no literals, and pad each to size $s$ with fillers. Give weights $`1,s^3,s^3`$ respectively. Select both markers, the true literals and no fillers. All means are in $(7/5,8/5)$ for large $s$. The mass is fixed. [The second realization](switch.md) also fixes the singletons and hides the choice from observations.

Allow a list of maps from cuts to $K$ states each. After seeing the full input one may use each map arbitrarily often. A payment can use arbitrary real parameters fixed for that input. We impose the following requirements.

* Every payment vanishes at all one- and two-hit assignments. This follows, for instance, from a nonnegative sum dominated by the true loss there. Some payment is positive at the specified all-miss assignment. Only that payment is needed.
* Its value comes from one offered map and at most $t$ adaptive individual cut probes with arbitrary postprocessing. We even allow an initial guard reading up to $h$ other cut bits adaptively, after which the choice of map and computation can depend on the path. On each guard path the value must be quadratic in the remaining bits. A single quadratic on the whole cube uses $h=0$. No update rule for a map is assumed.

Define
```math
  V(n,b)=\sum_{i=0}^{\min(n,b)}\binom ni 2^i,\qquad
  D=V(m+h+2,h)\,3^h K^2 V(m,2t).
```

**Capacity.** One fixed map, counting all its possible uses on the all-miss path, can serve at most $D$ distinct $v$. Thus if $L$ fixed maps cover all inputs then $`LD\ge3^m`$. For polylogarithmic $`t,h,\log K`$ and $m$ a positive power of $s$, the lower bound on $L$ is $`3^{m-o(m)}`$. It also holds if the sets of maps offered on the different inputs have union of size $L$. One count of $`j_v`$ tailored to each $v$ suffices on this section.

## Two evaluations give a ternary character

Follow the positive path at the all-miss assignment. Freeze the inspected variables to their values there. There are at most $V(m+h+2,h)$ possible restrictions. Record the at most $h$ coefficients of $v$ on frozen variables as well. Each frozen active literal is false and at least two controls remain.

Fix the unused bits arbitrarily. Write the payment as a multilinear quadratic in the remaining active literals with constant $c$. One-hit readings force all its linear coefficients to be $-c$. Two-hit readings force all pair coefficients to be $c$. The pair of remaining controls has a coefficient independent of the unused bits, by total degree two. Thus $c$ is independent of those bits too and is positive by the path choice. The payment on the restriction equals $`c g(j_v)`$ everywhere. This is the [singleton and doubleton argument](../cc-design-screen/library.md#exact-obstruction-even-with-dropped-reveals) at `1e0400586ca4e2fef9ebd9362662940b068cd817`, now applied to input-dependent functions.

Set exactly two remaining controls to one. Denote the surviving ordinary bits by $x$, with $n$ coordinates, and still write $v$ for the restriction. The payment divided by $c$ reads $g(2+j)=j(j+1)/2$, with
```math
                      j=\#\{i:v_i=-1\}+v\cdot x .
```
This determines $`v\cdot x`$ exactly. The decoder may know both $c$ and $v$.

For $`z\in\{0,1,2\}^n`$ use two cuts with bits $`x_i=[z_i=1]`$ and $`y_i=[z_i=2]`$ and the controls just specified. With $`\omega=\exp(2\pi\mathrm i/3)`$ the recovered answers give
```math
            \omega^{v\cdot x+2v\cdot y}=\omega^{v\cdot z}.
```
The map on these two cuts supplies one of at most $`K^2`$ pairs of states. For a fixed pair the postprocessing is a decision tree of depth at most $2t$ on the ternary coordinates. Each leaf indicator is a function of at most $2t$ coordinates. If needed, complete inconsistent paths arbitrarily at the depth bound. Such functions span a space of dimension at most $V(n,2t)$, by taking tensor products of $`1,[z_i=1],[z_i=2]`$ with at most $2t$ nonconstant factors. Multiply each space by the indicator of its pair of states and sum. All recovered characters lie in this same space of dimension at most $`K^2V(n,2t)`$. Distinct characters are orthogonal by summing in one differing coordinate. Multiplying by the counts of restrictions and recorded coefficients proves the claim.

In particular the same summary cannot simply be described as a real number of unbounded precision and charged one state. Its distinct values on the cuts count. This is a condition on the proposed **method**. The number of states is charged explicitly when sign tests enumerate the states, as in [the lift](payment.md#one-physical-lift). It need not lower bound the number of inequalities in another lift.
## Arbitrary nonlinear payments with more strict tests

Use just the $`2^m`$ choices of positive literals, identified with subsets $A$. Set all controls to zero. Keep the zero requirement and require some positive payment at **each** $x$ disjoint from $A$. The payment may change with $x$. It may now be any function computed with the guard, one map and the extra probes. For a fixed map the number of pairs $(A,x)$ it can possibly serve is at most
```math
                  D'=2^m K V(m,t+h).
```

Indeed record the state and a restriction of at most $t+h$ bits tested along a positive path. Its column set consists of all $x$ with that state and restriction. Allow all rows $A$ for which this column set avoids single hits. Any actual positive path gives such a row because it repeats on the entire column set, even with adaptive reads. The resulting rectangle avoids intersection size one.

By [Kaibel and Weltge, proof of Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3) it contains at most $`2^m`$ disjoint pairs. To see this, sort its disjoint pairs by the two last bits into $00,10,01$. Project the first two classes to the first $m-1$ bits, keeping the union, and likewise the first and third. Each union still avoids a singleton in every cross intersection. The projections of $10$ and $01$ cannot overlap as that would create a singleton cross intersection in the original. Thus the sum of the two union sizes pays for all three classes. Induct from one pair at zero bits. Summing over records proves the bound. There are $`3^m`$ disjoint pairs to serve. This argument allows a single fixed list but uses no shared state across payments.

## Source boundary

The low-degree dimension comparison is standard. Compare [Radhakrishnan, Sen and Venkatesh, v4, pp. 8–10](https://arxiv.org/pdf/quant-ph/0007021v4#page=8) for a tensor independence argument in set membership. Here two classical cut evaluations turn the constrained quadratic into one of $`3^m`$ independent characters. The rectangle count is the earlier cited result, also used in [the comparison of order tests](../cc-check-coupling/review.md). This proof counts cut summaries available to payment functions. It does not convert the inequalities of an arbitrary lift into such summaries.

The local programs search for selectors missing bits led to [the comparison box](../cc-rational-overlap/unread.md). Parity and bit-probe searches in the programs and older local indexes gave no closer argument. The older index reported staleness. For the two external arguments the academic index matched the preprints to [Algorithmica](https://doi.org/10.1007/s00453-002-0979-0) and [Discrete & Computational Geometry](https://doi.org/10.1007/s00454-014-9655-9). In the S2AG CS snapshot of 10 November 2026, both identifiers of each gave respectively four and thirteen citing records and no references, with citing years from 2020 and abstracts from 2018. Crossref to arXiv through July 2026 returned zero and nine citing records and zero and one references. A 30 December OpenAlex update listed 68 citations for the second paper. The arXiv metadata window runs through 29 December 2026. These are partial checks of the preprints and related records, with edition differences, missing references and priority open.
