# Can one bit preserve the full optimization problem?

[Brief](SPRINT.md) · [Decision model](../../CONTROL.md) · [External inputs](../../LITERATURE.md)

**Pre-launch argument for independent review.** Statements 1–3 are proposed bridges. The size lower bound is open. The only compilation premise used here is [Kolman, Koreček and Tiwary, Corollary 1.5, statements 1 and 4](https://arxiv.org/pdf/2612.21167v1#page=5) (V3). Keep its use separate from the elementary reductions.

Let $`p(x)=((x_i)_i,(x_ix_j)_{i\lt j})`$ denote all $n$ singles followed by all distinct unordered pairs of a binary word. Put $`D=n(n+1)/2`$, $`C_n=\mathrm{conv}\{p(x)\}`$ and $`h_n(w)=\max_x w^\top p(x)`$. A circuit uses the $D$ inputs and zero, binary maximum and ordinary addition, with unrestricted fan-out. Count all physical gates. Write $F$ for its real function.

## 1. The two algorithmic implications

Suppose P = NP. For integer prices in binary, the threshold question admits the word as witness. Binary search between plus and minus the sum of absolute weights gives the exact optimum with polynomially many bit operations. The family is integral and nonempty, with polynomial dimension and binary vertices. Subject to V3 we obtain a polynomial-time generator on $`1^n`$ of polynomial-size signed circuits for $h_n$. Fixed additive constants, if present, disappear upon replacing each wire $`f(w)`$ by $`\lim_{t\to+\infty} f(tw)/t`$. This uses homogeneity of the output and commutation with the three operations.

Represent each signed wire by a pair with value $A-B$. For two input pairs $`(A,B),(C,E)`$ use the following replacements.

| Wire | Output pair |
|---|---|
| Input $w_i$ or zero | $`(w_i,0)`$ or $`(0,0)`$ |
| Sum | $`(A+C,B+E)`$ |
| Difference | $`(A+E,B+C)`$ |
| Maximum | $`(\max(A+E,C+B),B+E)`$ |

Create each pair once. This uses at most four gates per original binary gate and one final addition. If the last pair is $`(A,B)`$, then $`F=A+B=h_n+2B`$ and $`F(w)\equiv h_n(w)\pmod 2`$ for every integer $w$, including negative coordinates.

Conversely, suppose a polynomial-time generator produces polynomial-size parity circuits. For a graph on $n$ vertices and $`1\le k\le n`$, use $n+1$ binary variables and the score

```math
 y-\left(\sum_{i=1}^n x_i-ky\right)^2
   -\sum_{\{i,j\}\text{ a nonedge},\ i\lt j} x_i x_j .
```

Replace squares of bits by the bits. This is an allowed integer price with $`O(\log(n+1))`$ bits per coordinate. The all-zero word scores zero. The score is at most one and attains one exactly when $y=1$ and the selected vertices form a $k$-clique. Thus its maximum is the decision bit. Evaluate **all gates exactly** before taking parity. Each addition increases maximum bit length by at most one and maximum selects an operand. This decides CLIQUE in polynomial time, hence P = NP, without V3. Nonuniform polynomial size in this direction gives only a nonuniform algorithm. A size lower bound excluding every polynomial on unbounded lengths suffices in the first direction.

## 2. What equality modulo two means geometrically

At every wire replace input $w_i$ by the lattice point $e_i$, zero by the origin, addition by Minkowski sum and maximum by the convex hull of a union. The real output is the support of a lattice polytope $P$. An acyclic circuit may encode exponentially large coordinates. No bound on their magnitude beyond the circuit description is assumed.

For this $P$ the following conditions are proposed to be equivalent.

1. $`h_P(w)\equiv h_n(w)\pmod 2`$ for every $`w\in\mathbb Z^D`$.
2. On every full-dimensional region where both optimizers are singletons, the winning vertex $v$ of $P$ satisfies $`v\equiv p(x)\pmod 2`$ coordinatewise for the winning word $x$.
3. $`P=C_n+2Q`$ for some nonempty lattice polytope $Q$, with $2Q$ denoting dilation. There is **no** size or circuit requirement on $Q$.

To pass from 1 to 2, take an integer price deep enough in the open common cone that shifting by any coordinate vector stays in that cone. Such a price exists by scaling an interior rational point. Subtract the two value congruences for each shift.

For 2 to 3, examine $`f=(h_P-h_n)/2`$. Its gradients on the common full-dimensional cones are integral. Across a common facet where the winning word does not change, the bend is convex. Where the word changes from $x$ to $y$, set $`d=p(y)-p(x)`$. Continuity along the facet makes the change in the gradient of $h_P$ a multiple $`\lambda d`$. Convexity gives $`\lambda\ge0`$. A coordinate of $d$ is $1$ or $-1$, so integrality and condition 2 give an **odd integer** $`\lambda\ge1`$. The change for $f$ is $`(\lambda-1)d/2`$, again convex. Lines crossing only facets see nondecreasing slopes. Approximate all other line segments by these and use continuity. Thus $f$ is convex and positively homogeneous. It is the support of the convex hull of its finitely many integral gradients. Support additivity proves 3. Integer support values of $Q$ give 1 immediately.

In particular, a lower bound can grant an adversary *any* such $Q$. Conversely, exhibiting $Q$ alone gives no upper bound. A construction must implement $h_P$ by the prescribed gates.

## 3. Which physical gates can contribute an odd change?

Take distinct $x,y$. The negative product of the two Hamming distances from a variable word to $x$ and $y$ exposes exactly this pair. This is a quadratic score after reducing squares and dropping the constant. It gives an edge with primitive direction $`d=p(y)-p(x)`$. Choose a generic price in the relative interior of its normal cone. Avoid all comparisons of vertices of every wire polytope whose equality fails to contain the whole cone. Such a choice is possible because there are finitely many wires and vertices. All exposed wire faces are now points or segments parallel to $d$.

The output segment has odd lattice length in units of $d$ by section 2. Follow only inputs that attain the maximum at this price and both inputs of each sum. Among reached gates with odd segment length take the earliest in topological order. It cannot be a sum, since parallel lengths add. It cannot be a strict maximum, which inherits the winning face. At this tied maximum the two child segments, possibly points, have even lengths. The two extremes of each child have the same coordinate residues. Opposite extremes of the output must come from different children and their difference modulo two is $`d\bmod 2`$.

This assigns **at least one eligible gate per pair**. The gate may change its two child faces with the price. The following observation distinguishes the requests. From $`p(x)+p(y)\pmod 2`$ choose a changed bit $j$. The pair coordinate $ij$ for $`i\ne j`$ gives bit $i$ of the word whose $j$th bit is one. The singles then recover the other word. Consequently distinct unordered pairs make distinct nonzero requests.

A circuit that meets all requests still owes the correct word in every open cone. The argument gives no upper bound on the number of requests served by a shared gate. That missing bound, or a different way of charging their simultaneous realizability, is the experiment.
