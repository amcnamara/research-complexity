# Two parents can need different repairs

**Result for the reuse obligation.** At one physical NOT in a correct separator, two repairs together can cost at most $4v+30$ rectangle vertices. Requiring a single rectangular entry for those same two uses can cost **exactly the full closed forward complexity** $D$. This holds even if the entry need only contain pairs forced to reach the NOT. On the [matched four-regular expanders](ports.md#hard-pullback-and-its-premises) this gives an exponential ratio under the stated linear-exponent premises and a superpolynomial one by the separate grid route.

The [general version](#the-same-phenomenon-for-every-increasing-producer) applies to any increasing producer with a nonempty reverse product on any finite order-separated promise. The result concerns local replacement. The original circuit pays for a full increasing separator $f$. There is no lower bound here on *additional* gates when an existing subcircuit such as $f$ can be reused for free.

## Model

Use the [two-address vertex ports](../../../../CONTROL.md#the-promise-matters) on a connected simple four-regular graph of even order $v$ with its single charge at $w$. There are $P=16v$ ports. Write $U$ for the upward closure of the Alice words and $V$ for the downward closure of the Bob words. In the binary rectangle DAG each parent is covered by its two children. Count every physical vertex including sinks once. Require a forward port valid on the entire sink, regardless of history. Take $D$ to be the minimum on $U\times V$.

In the traversal of a fixed circuit start at its output on a pair in $U\times V$. At any AND or OR with positive value one and negative value zero take **any** child with this disagreement. Stop at an input or the output of the NOT. A pair is forced to the NOT if every such path ends there. At a single entry the repair root must be one rectangle covering the required pairs. With two entries each parent gets its own rectangular child, and descendants can still be shared.

Let $h$ be the OR over pairs of distinct ports at one star of their AND, using all stars. Set $`z=\neg h`$. On the two sides of the gate rectangle

```math
X=\{x\in U:h(x)=0\},\qquad Y=\{y\in V:h(y)=1\}
```

the set $X$ is exactly the raw rows and $Y$ contains every raw column. Indeed a positive with no collision has one tuple at each vertex. On a column some star passes on the all-zero tuple by even order and odd total charge, then passes on at least half its tuples by affinity. Consequently the forward complexity of $X\times Y$ equals $D$. Choose a raw row below each positive and a raw column above each negative locally to get the full game from this restriction. Every forward coordinate stays forward. The reverse comparison is restriction.

## A circuit forcing a cross of pairs

Take distinct raw rows $`x_0,x_1`$ from all-zero and all-one addresses. Let $`y_*`$ have all ports present outside $w$ and none at $w$. It is a raw column by zero tables and belongs to $Y$. Write $`Y_0`$ for the columns in $Y$ empty at $w$. Define four increasing bits on port words.

| Bit | Definition |
|---|---|
| $l$ | OR of the ports at $w$ |
| $g$ | AND of all ports outside $w$ |
| $p$ | OR of the two conjunctions supported by $`x_0,x_1`$ |
| $q$ | OR of the ports outside the support of $`x_0`$ |

On $U$, $l=1$ and $`p\lor q=1`$. Only $`x_0`$ has $q=0$ there. On $X$, $p$ picks just the two rows. On $V$, $p=0$ and $`g\land l=0`$. In fact a word with all off-star ports and any tuple at $w$ contains a raw row by extending that tuple. Thus only $`y_*`$ has $g=1$ on $V$.

For any increasing separator $f$, for example the OR of all raw-row conjunctions, use

```math
\begin{aligned}
s&=h\land l, & r&=h\lor p, & m&=(f\land q)\lor(h\land g),\\[0pt]
A&=z\lor s, & B&=z\land r, & T&=(A\land m)\lor B.
\end{aligned}
```

There are exactly two parents $A,B$ of the same NOT. Use independent gates for $f$ if needed. Besides $f$ the five signals $h,l,g,p,q$ cost respectively $`240v-1,15,16v-17,2v-1,15v-1`$ binary gates by direct expansion. Nine more binary gates and the NOT give at most $`273v+5`$ additional gates. Wires, fan-out, inputs and constants are free.

On $X$ one has $s=0,r=p,m=q$, so the output equals the supplied value of $z$. On $Y$ one has $s=l,r=1,m=g$, again giving the supplied value of $z$. On the remaining positives $s=m=1$. On the remaining negatives $r=m=0$. The circuit therefore separates both closures. This also proves that any **single** replacement signal for both uses must be one on $X$ and zero on $Y$.

For a pair in $X\times Y$ the exact possible visits are as follows.

* Through $A$, one needs $q(x)=1$ to reach the first term and $l(y)=0$ to enter $A$. Then $s(x)=0$ and only $z$ disagrees at $A$. This gives $`(X\setminus\{x_0\})\times Y_0`$.
* Through $B$, one needs $p(x)=1$, and $r(y)=1$ forces the move to $z$. This gives $`\{x_0,x_1\}\times Y`$.

Conversely these conditions allow the specified traversal even if other children are available. There are no other routes to $z$. The overlap contains $`\{x_1\}\times Y_0`$. In particular both routes are possible at $`(x_1,y_*)`$.

At $`(x,y_*)`$ for **every** $x\in X$, choosing the first term when available forces $A$, since $`m(y_*)=1`$. Choosing $B$ when available also forces $z$. At $`(x_0,y)`$ for **every** $y\in Y$, the first term is unavailable since $`m(x_0)=0`$, so $B$ forces $z$. Any one rectangle containing these forced pairs includes their entire product $X\times Y$. In particular no tie-breaking convention can reduce the one-entry cost below $D$. This includes pairs with $`x\notin\{x_0,x_1\}`$ and $l(y)=1$ that cannot visit $z$ at all. Such a $y$ can be obtained by moving the sole defect by a constant edge value to a neighbor of $w$.

## Two entries and their prices

The following entries cover the obligations of the **complete parent gate rectangles**, not just selected paths.

1. At $A$, the negative must be in $`Y_0`$. A positive with $h=1$ is handled by the other child $s$. On $`X\times Y_0`$ split the raw row by its tuple at $w$ and report that port. This uses at most 31 vertices.
2. At $B$, the positive must be one of the two rows. All negatives with $h=0$ are handled by $r$. On $`\{x_0,x_1\}\times Y`$ split once by row. Bob then splits on the first missing selected port. One exists by disjointness of the closures. Each of the at most $v$ leaves for a row names its exact port. The cost is at most $`1+2(2v-1)=4v-1`$.

The sum is at most $4v+30$, including both roots, and no incoming arc is charged as a vertex. Each entry may be reused across the histories of its own parent. The example rules out forcing the **same root** at the two parents. It says nothing against sharing a subgraph below distinct roots.

At the circuit level substitute $l$ at $A$ and $p$ at $B$ in place of $z$. On positives $A=1$ and either $m=1$ or $p=1$, with $p=1$ implying $B=1$. On negatives $B=0$, and $A=l$ cannot meet $m=h\land g$. These two increasing signals cost at most $2v+14$ binary gates separately and are already available in this construction. Conversely one increasing signal feeding both parents must separate $X,Y$, hence all of $U,V$ by monotonicity. Its entire cone needs at least $`(D-1)/2`$ binary gates by taking the gate disagreement rectangles. This comparison allows arbitrary redesign of the common signal with the surrounding circuit fixed.

## The same phenomenon for every increasing producer

Only the size of the full reversal and the sharper constants above use this graph. More generally take **any** $U,V$ in the $P$-bit cube with $`x\not\le y`$ for $`x\in U,y\in V`$. Fix an increasing producer $h$ with nonempty reverse sides $X,Y$ as above. Let $R(h)$ be the minimum physical forward DAG size for $X\times Y$. There is a correct circuit containing $`z=\neg h`$ with two parents such that

* the best single rectangular entry costs exactly $R(h)$, even after choosing how to break every traversal tie,
* **two** entries together cost at most $6P-2$, and
* a common substitute signal works in the fixed circuit exactly when it accepts $X$ and rejects $Y$.

No closure hypothesis on $U,V$ is required. The circuit pays for the supplied increasing $f,h$ plus at most $4P+10$ gates. Such an $f$ always exists by taking the OR of the positive conjunctions. These are existence statements about contexts for the given producer, with no claim about an optimal context.

Choose $`x_0`$ minimal in $X$ and $`y_*`$ maximal in $Y$ in coordinatewise order. They are minimal in $U$ and maximal in $V$ respectively, since $h$ is increasing. Take any $`x_1\in X`$, using a distinct row when possible. Write $`B_i`$ for the support of $`x_i`$, and $C$ for the support of $`y_*`$. On a port word $u$ set

```math
\begin{aligned}
l(u)&=\bigvee_{j\notin C}u_j, & g(u)&=\bigwedge_{j\in C}u_j,\\[0pt]
p(u)&=\left(\bigwedge_{j\in B_0}u_j\right)\lor\left(\bigwedge_{j\in B_1}u_j\right),
& q(u)&=\bigvee_{j\notin B_0}u_j .
\end{aligned}
```

Order separation gives $l=1$ on $U$ and $p=0$ on $V$. By extremality, $q$ vanishes just at $`x_0`$ on $U$ and $g$ holds just at $`y_*`$ on $V$. Hence all the signal identities above hold, including the independence of the output from the substitute on the other two sides. Reuse the same circuit. On $X\times Y$ the two possible visits are now characterized by $`q(x)\land\neg l(y)`$ and $p(x)$. A path into the monotone parts avoiding $z$ is possible **exactly** when $`q(x)\land\neg g(y)`$. Indeed it must go from the first term into $m$, since $s(x)=0$ and $r(y)=1$. When this condition holds, $m$ has a forward disagreement and can be followed to an input. Thus the forced set is precisely

```math
(X\times\{y_*\})\ \cup\ (\{x_0\}\times Y).
```

Its smallest rectangle is $X\times Y$. This proves the one-entry claim. For separate repairs at $A$, Alice picks a set bit outside $C$ against a column with $l=0$. For $B$, Alice chooses a contained $`B_i`$ and Bob a zero there. These choices can be made by two binary trees with at most $`2(P-\lvert C\rvert)-1`$ and $`2(\lvert B_0\rvert+\lvert B_1\rvert)-1`$ vertices respectively. Here the absolute-value signs denote cardinality. Each leaf is the same fixed port throughout its rectangle. The two local signal substitutes $l,p$ still work. All counts include the selection of the row test. Thus a proof based on one root at each physical NOT can incur the full reverse cost even where the local obligations are cheap.

## Exactly what one shared entry must cover

Consider any fixed binary rectangle cover with a cut leaf for $z$ labeled by $X\times Y$. Keep the other rectangles and arcs unchanged. For each immediate parent $j$ with rectangle $M_j$ discard **all** arcs to the cut leaf and let

```math
E_j=M_j\setminus\bigcup_{\text{remaining children }c\text{ of }j} M_c,
\qquad E=\bigcup_j E_j,\qquad K=\pi_U(E)\times\pi_V(E).
```

Here $E_j$ is the exact set of pairs that still need a child at $j$. It lies in $X\times Y$ by the original cover condition. If $E$ is empty the cut leaf can be dropped, bypassing unary nodes. Otherwise the minimum size of a fresh repair with one entry is **exactly** the forward DAG cost on $K$. Indeed every admissible entry contains $E$, hence contains $K$. Intersect its entire subgraph with $K$ and prune as needed. Conversely attach the root of a forward DAG for $K$ at each deficient parent. This preserves every parent cover even with arbitrary overlap. With $b$ original vertices including the cut leaf this construction uses $b-1$ plus the repair cost before pruning old nodes. This equality prices the repair subgraph by itself. Allowing reuse of old nodes can reduce the number of newly allocated vertices.

For separate entries form the same product for each $E_j$. The maximum of their costs is a lower bound on the union of the repair subgraphs and the sum is an upper bound. In the canonical gate cover an AND with second input $d$ needs exactly those pairs in $X\times Y$ with $d(x)=d(y)=1$. An OR requires $d(x)=d(y)=0$. This follows by subtracting the forward disagreement of $d$ from that of the parent. If both inputs are $z$, the entire cut rectangle is required. In the example the two uncovered products are $`X\times Y_0`$ and $`\{x_0,x_1\}\times Y`$.

There is a related semantic condition when only the **output** of the circuit must remain correct. Write $F(u,t)$ for the fixed circuit with every use of $z$ set to $t$. By monotonicity in $t$ and the original correctness, a substitute must and need only accept $`U_*=\{x\in U:F(x,0)=0\}`$ and reject $`V_*=\{y\in V:F(y,1)=1\}`$. These are subsets of $X,Y$ respectively. See the [two continuations](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#the-reverse-region-and-the-restriction). Any forced visit must lie in $`U_*\times V_*`$. Otherwise set the cut to zero on both inputs if $`x\notin U_*`$, or one on both if $`y\notin V_*`$. A forward disagreement still starts at the output and has a path avoiding the constant cut. Every disagreement on that path persists under restoration of the original values, since on a forced pair this can only raise the positive and lower the negative. The converse fails in the four-regular example, where the semantic product is full and many pairs cannot reach the cut.

## Decision and checks

The [product projection](comparison.md) controls a complete reverse rectangle on the occurrence encoding. The [two-address examples](ports.md) price full rectangles with matching local observations. This example isolates the extra constraint incurred by a common entry even when all labels in both incoming repairs are fixed and valid. The next useful conversion would bound the total cost of parent-specific repairs **in terms of the complete original circuit**, under arbitrary redesign or a specified preserved context. Charging the cost of the producer, counting NOTs or allowing a common cut entry is insufficient as a local argument. The [disjoint-block extraction](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md) operates by changing the images. This example places no limit on that method.

[Parents.lean](Parents.lean) checks the signal on both sides, correctness with two separate substitutions, all three possible kinds of traversal exit, forced visits on the two arms, and the rectangular hull implication. Lean 4.19.0 reports no axioms for these seven declarations. The interpretation of the primitive gates, resolution of a monotone disagreement below an exit and asymptotic prices are hand deductions.

[parents.py](parents.py) uses the degree-two four-cycle as a finite adverse test. It checks all 65,536 port words, with 32,377 positives and 30,487 negatives. The reverse rectangle contains 16 rows and 29,878 columns. Of its 478,048 pairs, 362,698 have **no possible path** to the NOT. Exhausting all choices in the cut circuit nevertheless forces visits projecting onto every row and every column. The program also checks both substitutions and the forward exits. Only the four-regular calculation above uses a 16-port star. The same replay checks all 4,800 triples of order-separated sides and increasing producers with nonempty reverse product on three bits. It chooses the numerically first reverse row and last reverse column as the two extrema and tries every second reverse row, including repetition. The resulting 5,904 contexts give 9,696 pair checks.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse
python3 -B -Werror "$d/parents.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Parents.lean")
node graph/github_math.cjs "$d/parents.md"
```

The one-rectangle crossing property is elementary. Compare the [prior cost of refining one clause across all rectangles](https://github.com/amcnamara/research-complexity/blob/48e10e69c4d76324ce8df612a673965f0fc398f5/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/refinement.md). That question fixes a collection of clause coordinates. Here the quantity is the price of an entry needed by two actual parents in a traversal. The circuit and its two repairs are deductions here. [Search coverage and mathematical dependencies](ports.md#evidence-and-attribution) apply. Independent verification and priority remain open.
