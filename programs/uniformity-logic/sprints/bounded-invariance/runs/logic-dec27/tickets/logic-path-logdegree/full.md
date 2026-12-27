# The exact time question on full order inspection

The gap can be stated entirely in terms of unrestricted order inspection. Use its existential form, asking whether two orders give different answers on **one** common structure of some positive size through the unary bound $U$. The order is auxiliary. Negating the answer gives invariance. All the existential forms reject zero. Each condition below asks for one deterministic algorithm, paying for its entire computation including writing, without a supplied running time exponent.

The following conditions are equivalent.

1. Polynomial inspection per fixed description for [the two-variable graph problem](clocks.md) with $k$ votes of each sign and degree at most $k$, where $k$ is bit length.
2. One full bounded order inspector for least fixed-point sentences with time $`2^{O_{\varphi,\varepsilon}((U+1)^\varepsilon)}`$ for **every** $`\varepsilon\gt0`$.
3. For first-order sentences with just one input relation of arbitrary positive arity and an auxiliary linear order, one bounded order inspector with time $`2^{O_\varphi(U+1)}`$.

More generally, fix **any** function $g$ of positive integers with positive real values and

```math
 \liminf_{d\to\infty}g(d)/d=0 .
```

One can replace the time in item 3 by $`2^{O_\varphi((U+1)^{g(d)})}`$, with $d$ the input relation arity. No evaluation of $g$ is needed. In particular even a smaller power than a linear function of arity just along a subsequence, with the ratio tending to zero there, suffices. The exponent is applied to $`U+1`$ **inside** the exponential.

This comparison concerns inspector algorithms on descriptions. The permission to use unbounded arity in item 3 applies to that full-order input family only. The graph signature in item 1 remains unchanged.

## From the graph to the full problem

By [the clock equivalence](clocks.md) item 1 gives $S$. Given a full sentence $\varphi$ compile the [disagreement machine](../logic-path-cap/transfer.md#from-a-graph-inspector-to-full-bounded-inspection) at `14d127f69bd5f817337595aed91909a56c2f8d0e` before the horizon. It guesses a positive size $j$, the relation tables and two permutations, then evaluates both orders sharing every nonorder bit. For a fixed sentence this takes at most an effective polynomial $`p_\varphi(j)`$ on branches completing their guess at $j$. Each fixed point makes at most one strict increase per possible tuple before stabilizing, and an evaluation by full scans with the fixed nesting gives the polynomial, including one-sided tape conversion. Take the polynomial increasing and positive.

Ask $S$ for acceptance by $`p_\varphi(U)`$. A negative answer excludes any disagreement through $U$. On a positive answer a finite disagreement exists, so exhaustive increasing search through $U$ stops no later than the first disagreement size for this fixed sentence. This corrects possible overshoot at bounded search cost per description. Polynomial writing and the $S$ bound for a sufficiently small fixed power give item 2 for each requested $\varepsilon$ with the **same algorithm**. Item 2 immediately implies item 3 and its version for $g$ by using the guarantee at each fixed arity.

## From one relation to a blank clock

For a blank machine $P$ use [the finite tile alphabet](grid.md#successors-and-tiles) with accepting loops. Take $s$ bits sufficient to encode its tiles. For every integer $`d\ge s+4`$ put

```math
 b=\left\lfloor\frac{d-s-2}{2}\right\rfloor,\qquad w=d-2b-s-2\in\{0,1\}.
```

Construct a first-order sentence with a single $d$-ary input relation $R$. On a universe of size $m$ require distinct least and greatest points $`l,z`$ of the auxiliary order. Require that $`R(x,\ldots,x)`$ hold exactly for $`x=l`$. Use the tuples of length $b$ ordered lexicographically as the $`m^b`$ tape positions, and again as the $`m^b`$ times. Their successor is first-order definable by a disjunction over the coordinate that advances, with earlier coordinates unchanged and later ones wrapping from greatest to least.

At position $`\vec x`$ and time $`\vec y`$, read tile $\tau$ by

```math
 R(l,z,\mathrm{code}_{l,z}(\tau),\vec x,\vec y,l^w).
```

Here each code bit is one argument, zero represented by $l$ and one by $z$. The last block is zero or one argument equal to $l$. These are ordinary formula positions. The two leading arguments keep all table entries disjoint from the diagonal. Require exactly one tile per address, boundary and overlap rules, time-zero blanks and starting head, and final acceptance, using quantification over tuples and the fixed list of allowed pairs. Unused relation entries need no restrictions. This is the standard computation-table idea with an explicit arity count and diagonal order test.

For $`m\ge2`$, acceptance by $`m^b-1`$ supplies the table, hence a relation making the formula true under one order. Changing the first element makes it false on the **same relation**, irrespective of how the other order reads the data. Conversely disagreement entails a true evaluation, forcing a genuine accepting history. No order on a singleton gives a disagreement. Consequently for $`m\ge2`$ the **inclusive** query through $m$ is exactly acceptance by $`m^b-1`$. Smaller tables imply no later deadline and a history fitting earlier fits at $m$.

To decide acceptance by positive unary $t$, take $m$ least with $`m^b\ge t+1`$. Build and emit the sentence at the fixed $`P,d`$ before using $t$. Run the item 3 inspector through $m$. A negative answer rejects. A positive answer implies finite acceptance, so filter by increasing depths through $t$ as in [the change of time unit](clocks.md#changing-the-time-unit). For fixed $`P,d`$ the total including syntax setup and writing fits

```math
 2^{O_{P,d}((t+1)^{g(d)/b})}
```

using $`g(d)=1`$ in the plain version. Since $`b/d`$ tends to $`1/2`$ at fixed $P$, the ratios $`g(d)/b`$ are arbitrarily small. Use the same deterministic stage schedule as in the proof of $S$, running the first $j$ choices of $d$ for $`2^j`$ steps each at stage $j$, including all preparation within the budget. Every completed decision is correct. For any $`\varepsilon\gt0`$ one fixed choice with ratio below $\varepsilon$ gives the desired time bound after polynomial scheduling overhead. Neither a computable favorable subsequence nor an inspector exponent is required. This proves $S$, hence item 1.

## What the comparison asks for

On a fixed single-relation vocabulary, enumeration of all tables and all orders already gives time

```math
 2^{O_\varphi(U^d+U\log(U+1))}
```

for $`U\ge1`$. Allowing $`g(d)=d`$ for $`d\ge2`$ and $`g(1)=2`$ therefore costs no assumption. A sublinear subsequence as above is a substantive sufficient condition. This does not decide intermediate constant ratios.

If the full inspector is required to take polynomial time per description, the same two translations give exactly [the polynomial clock](clocks.md#full-inspection) $X$. Use $X$ on $`p_\varphi(U)`$ in the upper direction. For the lower direction take $`b=1`$ and $`m=t+1`$ in the one-relation test. This supplies a direct check of the endpoint in addition to the published proof-system comparison. The unresolved upgrade is from item 2 to polynomial time per description.

## Checks

[arity.py](arity.py) evaluated 384 orders on structures of sizes two through four. It used the stationary, returning and rejecting branches from [the graph controls](checks.md), both padding lengths and tuple lengths one and two. The 148 cases include empty and singleton inputs, deleted or duplicated tags and deleted, duplicated or displaced diagonal markers. The test directly implements the table conditions on one relation. The formula expansion, general translation and cost bounds are hand proofs.

```sh
python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/arity.py
```
