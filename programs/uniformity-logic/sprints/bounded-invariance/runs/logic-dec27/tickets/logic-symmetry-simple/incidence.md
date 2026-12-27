# One order from undirected incidences

Suppose the same disjoint nonempty vertex classes $`A,Y`$ are available by unary tests from **each** nonisolated start, and all their members are nonisolated. The other parts of the graph play no role here. Only the edges between $A$ and $Y$ enter this lemma. On the simple graph write $`N(x)=\{y\in Y:E(x,y)\}`$ for $`x\in A`$. Use $F$ to name the unique start of the varying traversal. No count, constants or free parameters besides the displayed formula arguments are available.

## Tests at each start

Require incidence at least once for every row in $A$ and every column in $Y$. A start in either class lets us write the unary predicate

```math
 P(z)=\exists w\,(F(w)\land E(w,z)).
```

All quantifiers below are restricted by unary tests for the stated class. Letters $`z,w`$ stand for the two available names in either order. At a row start $a$ define for each row $x$

```math
\begin{aligned}
 I(x)&=\forall y\in Y\, (E(x,y)\to P(y)),\\[0pt]
 J(x)&=\forall y\in Y\, (P(y)\to E(x,y)).
\end{aligned}
```

Require $`I(x)\lor J(x)`$ and $`(I(x)\land J(x))\leftrightarrow F(x)`$ on every row. This compares $`N(x)`$ to $`N(a)`$ in both directions. At a column start require for every column $y$ with $`\neg F(y)`$ some row $x$ with $`E(x,y)\mathbin{\oplus}P(x)`$. These are ordinary two-name formulas. The copy of $P$ binds the other name inside its own scope.

## Unique cuts

Passing over all starts makes the row sets a strictly ordered chain and all columns distinct on the row side. Write the rows in increasing order of inclusion as $`a_1,\ldots,a_m`$.

Each column appears first at one row, then remains present. Each row has a new column, by nonemptiness at the first row and strict inclusion thereafter. Two columns appearing first in the same row have identical incidence and would fail the column test. Thus there are precisely $m$ columns with a unique ordering $`b_1,\ldots,b_m`$ such that

```math
 E(a_i,b_j)\ \longleftrightarrow\ j\le i.
```

Conversely these lists give exactly a passing incidence. This is the familiar half-graph, a special case of [chain graphs](https://arxiv.org/pdf/2104.04471v1#page=1). For two fixed $m$-element label sets the two lists give $`(m!)^2`$ different matrices. No extra choice of a cut survives.

The requirements have separate roles. With rows $`\{1,2\},\{1,2,3\}`$ the columns 1 and 2 are twins. Strict row comparison alone accepts. With rows $`\{1\},\{1\},\{1,2\}`$ there are no column twins but two row twins. Allowing an empty first row or an unused last column also loses the bijection. All incidences mentioned here are relative to the other side even though vertices may have neighbors elsewhere.

## Relative successor with just two names

At a row start let $`U(x)=J(x)\land\neg F(x)`$ and $`V(x)=I(x)\land\neg F(x)`$ on $A$. These are the later and earlier rows. Their first and last elements respectively can be found by intersecting all later neighborhoods and taking the union of all earlier neighborhoods.

```math
\begin{aligned}
 \mathrm{Next}(x)&=U(x)\land
   \forall y\in Y\,\big(E(x,y)\to \forall x\in A\,(U(x)\to E(x,y))\big),\\[0pt]
 \mathrm{Prev}(x)&=V(x)\land
   \forall y\in Y\,\big((\exists x\in A\,(V(x)\land E(x,y)))\to E(x,y)\big).
\end{aligned}
```

The inner $x$ deliberately shadows the outer $x$. The inner test depends on the column alone. Likewise $U$ and $V$ can shadow $y$ locally. The first condition selects exactly a later row whose set is contained in every later set. The second selects exactly an earlier row containing every earlier set. Since there are no ties, these give the immediate successor and predecessor. An empty side gives no answer because of the outer guard. Both tests fail on the start itself. The tests use no directed edge orientation or intermediate third name.

## Replay

```sh
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple
python3 -B "$t/incidence.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/Incidence.lean")
node graph/github_math.cjs "$t"/*.md
```

[incidence.py](incidence.py) checks all 74,954 binary matrices with each side between one and four. Direct generation from lists agrees exactly with the tests. The only nonzero counts are 1, 4, 36 and 576 on the diagonal. Every surviving matrix also passes the immediate-neighbor and new-column comparisons with the generating lists.

[Incidence.lean](Incidence.lean) proves existence and uniqueness of the cut incidence in both directions from finite row coverage and the stated chain conditions. It also checks the two rewrites for extrema. With Lean 4.19.0 and `Std`, `rowCut` and `colCut` report `propext`, `Classical.choice` and `Quot.sound`. The declarations `uniqueRow`, `uniqueCol`, `least` and `greatest` report no axioms. The graph interpretation of the hypotheses, the label count and the later reduction are hand arguments.
