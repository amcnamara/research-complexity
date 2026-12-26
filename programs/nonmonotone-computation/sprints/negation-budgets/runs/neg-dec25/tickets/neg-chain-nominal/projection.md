# A nominal block can pay for any starting nullity

**Decision for middle.** With at most one missing neighbor per block vertex, the **nominal** interval question already contains every shifted graphic-nullity interval, preserving its span. This holds for perfect matching (PM) and separately for even order of every component (EVEN). It also contains every shifted edge-count interval for PM. For the first equivalence the reverse map is just restriction of the promise. The edge-count converse has a [different cost](reverse.md).

## Model

A graph of side $n$ is simple bipartite on two labelled shores of size $n$, with independent edge inputs. Let $w$ be edge count, $c$ component count including isolates, and $`d=w-2n+c`$ graphic nullity. Use nonuniform single-output circuits of binary AND and OR, constants and arbitrary depth, sharing and fan-out, with no NOT gates. Correctness is required on the specified promise. The circuit defines a total monotone extension. A span $D$ means $`D+1`$ integer levels.

Write $`N_P(n,D)`$ for minimum gate count for predicate $P$ on graphs with some unnamed induced block of side $`m=\lfloor n/2\rfloor`$ with at most one missing neighbor at each vertex on both shores, and with

```math
A=(m-1)^2,\qquad A\le d\le A+D .
```

Take $`m\ge3`$. Write $`G_P(s,a,D)`$ and $`W_P(s,a,D)`$ for minimum costs on side $s$ at levels $`[a,a+D]`$ of nullity and edge count respectively, with no block promise. Assume nonnegative integers and legal source intervals, up to $`(s-1)^2`$ and $`s^2`$ respectively. A positive projection here replaces each target input by a constant or one uncomplemented source input. Repeated occurrences are allowed. Every promised source input must reach a promised target input with the same answer. Sizes count gates rather than unused input positions.

## Exact projection

Take any $n$ with $`m\ge\max(3,a)`$ and $`n-m\ge s`$. Use a fixed $m$ by $m$ block consisting of all edges except the first $a$ diagonal positions. The block is connected since every pair of rows has a common neighbor and every column is incident. The cyclic shift by one gives a perfect matching. Thus it also satisfies EVEN. Its nullity is $`m^2-a-2m+1=A-a`$.

Put the original graph outside, with no cross edges. Pad any remaining $`n-m-s`$ pairs by disjoint edges. Additivity on disjoint unions gives, for **all** source graphs $X$,

```math
d(F(X))=A-a+d(X),\qquad P(F(X))=P(X).
```

The location and defects can be identical for all inputs of this projection. Both positive and negative answers are preserved. The block even supplies the same internal matching every time. The least side satisfying these placement conditions is $`m_0+\max(m_0,s)`$ for $`m_0=\max(3,a,s-1)`$. A convenient even choice is $`2\max(3,s,a)`$. In particular

```math
G_P(s,a,D)\le N_P(n,D),\qquad
N_P(n,D)\le G_P(n,A,D).
```

The second inequality uses only that nominal inputs form a subpromise of the specified nullity interval. In the first inequality one may replace $D$ on the right by any larger legal span. No overhead in gates occurs in either direction.

## Starting from edge count for PM

Use the [two-pair construction from the hour-one report](https://github.com/amcnamara/research-complexity/blob/bc4fd78957ffbffc9c9334210a157a9be69849d2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-052058-hour-01.md#why-the-shifted-case-remains-central). Add rows $`U,V`$ and columns $`Y,Z`$. Join $U$ to all original columns and $Y$ to all original rows, and add $`UZ,UY,VY`$. These $`2s+3`$ edges form a spanning tree on $`2s+4`$ vertices. Hence every original edge adds one unit of nullity regardless of which others are present. Leaves $`Z,V`$ force $`UZ,VY`$ respectively, leaving exactly the old matching decision.

Apply the preceding projection with $`s+2`$ in place of $s$. Whenever $`m\ge\max(3,a)`$ and $`n-m\ge s+2`$,

```math
W_{\rm PM}(s,a,D)\le G_{\rm PM}(s+2,a,D)\le N_{\rm PM}(n,D).
```

This still uses only wires and constants and does not shift either endpoint relative to $A$. It cannot be used for EVEN. The added tree makes every input connected of even order. No weight-to-EVEN transfer is assumed.

## Quantifiers and scale

For every $`s\ge2`$ one may take **the same target side** $`n=2s^2`$ for every legal start of either statistic. Each start just changes the substitution into a common target circuit. Thus a bound $`n^k`$ at that target side gives at most $`2^k s^{2k}`$ gates per projected problem. A bound at span $`D(n)`$ gives all spans at most $`D(2s^2)`$ that fit on the source. In particular, any guaranteed diverging span transfers to a diverging span, and a logarithmic guarantee transfers without a loss of levels. This statement needs no regularity in the growth of $`D(n)`$. For a nondecreasing span the forward transfer covers $`D(s)`$ wherever legal.

Conversely, an all-start nullity bound on the original side, with one polynomial exponent independent of the chosen start, includes the nominal promise at that side. Consequently polynomial solvability for **some** diverging span is equivalent for the two nullity problems. This also holds at any specified nondecreasing span that fits, in particular at logarithmic span. Positive projections preserve the same pointwise success for input-independent distributions of circuits by applying the substitution to each draw. A per-draw gate bound also transfers. They do not produce a joint multioutput decision at the cost of one circuit.

The [actual-baseline theorem](https://github.com/amcnamara/research-complexity/blob/b368e0c9477535043dd36b7af22c98afecfd171f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-defects/defects.md) charges $`d(G)-d(C)`$ above the **actual** internal nullity of the marked block $C$. Here that charge is $`d(X)`$ on the direct projection and $`w(X)`$ in the PM weight construction. It can be as large as $`a+D`$. When $`a=O(\log s)`$ and $`D=O(\log s)`$ the cap can pay this, but on central starts the omitted diagonal positions have already paid for much larger exterior nullity. No conclusion about the difficulty of computing PM or EVEN at a first growing span follows solely from equivalence.
