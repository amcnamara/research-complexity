# Recovering a whole product from a graph valid on promised pairs

Let $A,B$ be finite sets of size $M$ and $`P\subseteq A\times B`$. For a public relation on pairs a graph consists of a rooted acyclic list of physical rectangles. Each fork has two children. At each promised point in a fork, at least one child must contain that point. A sink has one label valid on **all promised points** in its rectangle. The root contains the promise. Rectangles can overlap, enlarge and occur as children of several parents. Count all vertices including sinks. Validity is exact. Enlarge the root rectangle to the whole product without changing a single promise obligation.

Assume that for each possible sink label, the pairs where that label is invalid form a union of at most $f$ rectangles in the original product. Take $`w=\max(4,f)`$. The result depends on this number per label and allows arbitrarily many labels.

## A finite criterion with arbitrary erasures

Take positive integers $K,b$ such that for any $`U\subseteq A`$, $`V\subseteq B`$,

```math
\min(|U|,|V|)\ge K
\quad\Longrightarrow\quad
|P\cap(U\times V)|\ge b\min(|U|,|V|). \qquad (1)
```

First keep arbitrary $`A_0\subseteq A`$, $`B_0\subseteq B`$. Also erase an arbitrary set $E$ of pairs. Suppose a graph of $D$ physical vertices is valid on

```math
(P\cap(A_0\times B_0))\setminus E .
```

Then there are $`A'\subseteq A_0`$, $`B'\subseteq B_0`$ such that the **same graph** restricted to $`A'\times B'`$ is valid on its whole product and

```math
|A_0\setminus A'|+|B_0\setminus B'|
\le DwK+|E|/b . \qquad (2)
```

Here no invalidity charge is made for an unpromised point after recovery, because the surviving product contains no local violation, promised or otherwise. If there are no pair erasures, the same conclusion without the last term needs only that every box with both sides at least $K$ meets $P$.

**Proof.** For a fork $`U\times V`$ with children $`U_1\times V_1`$, $`U_2\times V_2`$ the failure set has exactly this union representation.

```math
\begin{aligned}
&((U\setminus U_1)\setminus U_2)\times V
\quad\cup\quad (U\setminus U_1)\times(V\setminus V_2)\\[0pt]
&\quad\cup\quad (U\setminus U_2)\times(V\setminus V_1)
\quad\cup\quad U\times((V\setminus V_1)\setminus V_2).
\end{aligned}
```

Indeed a point must miss one side of each child. At a sink intersect the label's $f$ invalidity boxes with its rectangle. List all these tests once per physical node. There are at most $Dw$ boxes. One can clip the graph to $`A_0\times B_0`$ at the outset, so that every promised point in any such box belongs to $E$.

Start with live sets $`A_0,B_0`$. At each test intersect its box with the current live product. Delete its smaller side **globally**. A smaller side below $K$ costs at most $K$. Otherwise (1) supplies at least $b$ erased points per unit deleted. All these points disappear permanently from the live product. This proves (2) by adding across the list, even when the original tests overlap. All local obligations hold on the final product and the enlarged root contains it. This argument never unfolds a graph.

[Trim.lean](Trim.lean) checks the fork identity, the intersection rule for terminal lists and the full charging argument. In `PairTrim.recover` a list entry represents one physical node with its rectangles. Acyclicity and incidence of the list in a particular graph are unnecessary for the local implication. Restricting all rectangles by the same two sides preserves the existing edges. The label-specific interpretation and the root enlargement above are hand steps.

## Application to clause search

For Index, a row is an address at each of $n$ positions and a column is a table of $m$ bits there. An occurrence of a clause is a valid answer if every literal is false at $`z_i=y_i[x_i]`$. A satisfied literal on coordinate $i$ is the union over addresses $a$ of

```math
\{x:x_i=a\}\times\{y:y_i[a]\text{ makes this literal true}\}.
```

So $`f=hm`$ suffices for arity at most $h$. Repetitions can be removed within an occurrence. A tautology has invalidity the entire product and an empty clause has no invalid points. One may take $`1\le h\le n`$ after this simplification. All occurrences remain legal as originally defined. The formula need not be known at sampling time.

## Simultaneous high probability bounds

Set $`M=2^m`$. Include each pair independently with probability $`0\lt p\le1`$ and write $`\Delta=pM`$. With probability at least $`1-M^2 e^{-6m\lceil64m/p\rceil}`$ the following holds simultaneously for all boxes with both dimensions at least $`K_0=\lceil64m/p\rceil`$.

```math
|P\cap(U\times V)|\ge p|U||V|/2 . \qquad (3)
```

Indeed for sizes $`u,v`$ each failure probability is at most $`\exp(-puv/8)`$ by Chernoff, and the number of choices is at most $`M^{u+v}`$. The product of these bounds is at most $`\exp(-6m\max(u,v))`$. Sum over at most $`M^2`$ size pairs. If the threshold exceeds $M$ the statement is vacuous.

For **every** choice of $e$ erased pairs after seeing $P$ use

```math
K=\left\lceil\max\left(\frac{64m}{p},\frac{256e}{pM}\right)\right\rceil,\qquad
b=\lfloor pK/2\rfloor\ge pK/4 .
```

Condition (3) implies (1). In particular $`e/b\le M/64`$. If each original side lost at most $`M/16`$ vertices, then

```math
D\le \frac{M}{64wK}
\quad\Longrightarrow\quad
|A'|,|B'|\ge 7M/8. \qquad (4)
```

In fact each side loses at most a further $`M/32`$. With $`\rho=e/(pM^2)`$ and $`1/0=+\infty`$, the threshold in (4) is of order

```math
\frac1w\min\{\Delta/m,\ 1/\rho\}.
```

The second term uses disjoint payment by erased pairs. Bounding the area of every new empty rectangle by the whole erasure budget separately would lose a square root. A separate sufficient condition for (4) with $`K=K_0`$ and no pair term in (2) is deletion of fewer than $`pK_0/2`$ incident edges at every vertex of **one** side. A box with both dimensions at least $`K_0`$ still has an edge by summing that budget over the chosen side. The incident budget is in addition to the sample vertex removals, which are handled by using only the live box.
