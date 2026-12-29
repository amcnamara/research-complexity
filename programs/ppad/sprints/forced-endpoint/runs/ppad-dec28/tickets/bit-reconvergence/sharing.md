# When must every output in a group be expensive to replace?

**Finding.** Suppose a promised bit needs superpolynomial circuit size. In every fixed order of the printed coordinates, one must then find many disjoint prefixes close to the same length where **each** masked output is expensive to add back to an optimal circuit for all the others. The number of outputs can be any prescribed polynomial plus one. The converse holds with a polynomial loss. Requiring large separate costs would miss the sharing test.

This gives a necessary test for a proposed invariant. It also explains why bounded collections of columns cannot always stand in for an entire circuit history. The [diamond examples](diamonds.md) give a separate obstruction to replacing a shared computation by its signed expansion.

## Gate composition on the promise

Fix locality $K$, a printed length $N\ge 1$, and any domain $D$ of legal promised descriptions at that length, with forced column $f$. For the main question use **all** promised descriptions. A column is a Boolean function on $D$. Use nonuniform, exact, deterministic circuits. Every printed coordinate and constant is available from the start. Each AND, OR and NOT costs one, fan-out is free, and all other work including preprocessing uses the same basis. The cost $C(A)$ is the least number of gates in one DAG simultaneously outputting the columns in $A$. Every completion on missing rows is allowed, and a different minimum may choose a different completion. Write $C(f)$ for the singleton price.

Consider a nondecreasing potential $R$ on sets of columns. Free columns can be inserted or removed without effect. Require $`R(\varnothing)=0`$ and for every set $A$ and every gate $g$ whose parents are available in $A$ or free,

```math
R(A\cup\{g\})\le R(A)+1. \qquad (1)
```

The gate in (1) denotes its column. Telescoping along the **physical** topological order and dropping unwanted outputs gives $`R(A)\le C(A)`$. In particular one may retain both signs, every intermediate and any overlapping uses. The optimum $C$ itself satisfies (1), since an optimal simultaneous circuit can be extended by one gate. This observation alone is circular as a method for proving lower bounds. The log mass in [the first comparison](diamonds.md) supplies a different example with a linear ceiling.

## A deletion test on one tree

Take any complete binary tree of height $d$. Each node names a column. At every parent the column can be obtained from its children in at most $a$ gates. Any group of at most $k$ leaves costs at most $B$ jointly, with $k\ge1$. Here and below a tree is a mathematical comparison object and can have exponentially many leaves.

A frontier is any set of incomparable nodes at one depth or two consecutive depths. For a frontier $T$ write $R(T)$ for the value on its columns. Different nodes may give equal columns. Put

```math
\Delta_k(R)=
\max_{\substack{T\ \text{frontier}\\[0pt]\lvert T\rvert=k+1}}
\ \min_{u\in T}\bigl(R(T)-R(T\setminus\{u\})\bigr), \qquad (2)
```

with empty maximum zero. The minimum is taken **after** the whole group is chosen. Each difference compares two separately optimized circuits when $R=C$. Duplicates allow a zero-cost deletion.

**Bound.** For root column $q$,

```math
R(\{q\})\le B+kd\bigl(a+\Delta_k(R)\bigr). \qquad (3)
```

Start with the root. At one level, replace one remaining parent by its two children, keeping all the other demands. In the reverse direction these children recover the parent, so (1) and monotonicity charge at most $a$. Only if there are now $k+1$ demands, discard a node attaining the minimum in (2). The discarded node may be another unprocessed parent. The remaining nodes still form a frontier. Each expansion consumes at least one current-level node, so there are at most $k$ expansions on each level. The last demands are at most $k$ leaves. Adding the inequalities proves (3). The factor $kd$ may be replaced by $`\sum_{i=0}^{d-1}\min(k,2^i)`$ since no level begins with more than its number of nodes.

Only the frontiers visited by this procedure need admit a cheap deletion. In particular one may further require the tested group to contain a sibling pair at its deepest level. Both children of the most recent split are still present before deletion.

## Equivalent test for printed descriptions

Choose an arbitrary fixed order of the $N$ bits. Use the full prefix tree and label a prefix $u$ by

```math
g_u(x)=f(x)\land [x\text{ begins with }u],\qquad x\in D.
```

The two children partition the parent. A leaf is zero or the indicator of one printed word on $D$, using at most $2N-1$ gates. For $`\Delta=\Delta_k(C)`$ on this tree one has

```math
C(f)\le k(2N-1)+kN(1+\Delta),
\qquad \Delta\le C(f)+2N. \qquad (4)
```

The first inequality is (3) with one OR. For the second, to supply a missing output one may always compute $f$ anew, test a prefix and AND them. This costs at most $C(f)+2N$ even if the previous optimum shares nothing with that computation.

Consequently, for **any** polynomially bounded positive choice $k=k(N)$ and any order at each length, polynomial boundedness of the optimum size is equivalent to polynomial boundedness of (2). If there is no polynomial bound, then for each exponent there are arbitrarily large lengths at which a group of $k+1$ disjoint prefixes passes that exponent in **every** deletion. This conclusion does not require hardness at every length. One can also minimize (2) over orders since (4) is uniform. At such a group, extending any circuit within $t$ gates of the optimum for the remaining outputs costs at least the deletion difference minus $t$ gates, even with all internal wires available. Indeed the extended circuit is a candidate for the full joint minimum.

No computable choice of an expensive frontier follows. The masked functions still contain $f$. A proof using (4) would need to force the price of the last output against arbitrary redesign of the others. Nothing here proves such a price for the full promise.

### A version with more freedom outside the selected blocks

Let $J(T)$ be the minimum cost of a **single** output agreeing with $f$ only on the promised rows in the union of the prefixes in $T$. All remaining rows are free, including other promised rows. Inserting a split does not change this task. At most $k$ terminal prefixes require answers on at most $k$ words. Separate them recursively by a coordinate where two surviving words disagree. A binary decision tree with at most $k-1$ internal nodes suffices, each realized by a four-gate multiplexer. Apply the same deletion argument with zero split cost to get

```math
C(f)\le 4(k-1)+kN\Delta_k(J),\qquad \Delta_k(J)\le C(f).
```

For a nonempty frontier $T$, OR-ing its joint outputs or masking a common partial separator gives, respectively,

```math
J(T)\le C(T)+\lvert T\rvert-1,\qquad
C(T)\le J(T)+2N\lvert T\rvert .
```

Thus both comparisons allow the implementation to change completely at every deletion. Neither compares the cost of physically removing gates from a supplied optimum.

## What changes for blocks of endpoint labels?

For fixed vertex length $m$, take a binary tree on the $`2^{m-1}`$ red vertices. Label a node by the indicator that **some** genuine endpoint belongs to that block. On promised rows the root is $f$, as the excluded source is blue. This remains true with multiple paths, red sources and padded cycles. Mixed rows are discarded. Sibling labels may overlap as functions even when the vertex blocks are disjoint.

In the fixed-width format of [the control](../../../../../../CONTROL.md) a leaf costs $`O_K(m^2)`$ gates. For each named input of each table, build its equality indicators for all legal coordinate numbers by sharing the binary prefix tests. The full tree of tests has $O(m)$ nodes per name. They select a coordinate of the fixed vertex, then of the computed vectors $S(v)$ and $P(v)$ in the two compositions, using linear-size multiplexing per name. Table lookup has constant cost at fixed $K$. Finish with the two vector comparisons and their exclusive OR. This charges every table and wire, including the second round of data-dependent lookups. For variable formats apply the estimate on each fixed layout with the named indices still visible.

For any fixed order of vertex labels, (3) now gives

```math
C(f)\le O_K(km^2)+k(m-1)(1+\Delta_k(C)).
```

A useful implication runs from a small deletion loss to a small separator. The reverse direction in (4) would require computing the block indicator from the colour and the description cheaply. The colour alone need not specify any block.

**Counterexample to allowing arbitrary free label groups in the reverse direction.** Use $m=n+2$ and constant maps $`S\equiv(a,1,x)`$, $P\equiv 0^m$ with one visible bit $a$ and $n$ visible bits $x$. Only the source has a mutual outgoing edge, the answer is the printed bit $a$, and every other vertex except its destination is isolated. Tables use no variable vertex inputs. One may pad by a fixed dependency to make $`N=\Theta(n\log(n+1))`$. Pick a Boolean function $h$ on $n$ bits requiring more than $`2^{n/2}`$ gates. Such functions exist for large $n$ by counting. There are at most $`2^{O((s+1)\log(n+s))}`$ circuits of size at most $s$ from the ordered list of types, two predecessor indices per gate and output index, versus $`2^{2^n}`$ truth tables.

Order the $`2^{n+1}`$ red labels so that the first half contains $`(1,1,x)`$ exactly when $h(x)=1$, filling the remaining places with unreachable $`(1,0,x)`$ labels. This child computes $`a\land h(x)`$ on the family. Restricting $a=1$ recovers $h$ by plain substitution. Apply (3) to that subtree. It forces superpolynomial deletion loss inside the tree for every polynomial $k$, while the root answer costs zero gates. The expense came from the unpriced grouping. This does not settle the converse for canonical vertex prefixes.

## Disjoint supports need not give separate costs

In the [locality-two example](diamonds.md), append $h\ge1$ vertex coordinates $y$ with $`S_{y_i}=y_i\land z_i`$, $`P_{y_i}=0`$, where the independent $`z_i`$ are printed in tables. All mutual tails have $y=0$ and all their heads also have $y=0$. The old path and source remain the only nontrivial component. The length is $`\Theta((n+h)\log(n+h+1))`$, the locality still two. Read the $h$ visible $z$ bits first in the chosen order and take all $`t=2^h`$ prefixes at depth $h$.

Each output $`f(x)\land[z=j]`$ needs at least $n+h-1$ binary gates. After substituting printed projections it depends on every underlying bit, and a connected fan-in-two ancestor graph with that many distinct inputs needs the stated number of joins. Let $`P_n`$ be the optimal parity gate count with both input polarities free if they appear in the printed format. Equivalently use the minimum on the original printed $x$ columns, which are unchanged up to constant wiring. Any remaining nonempty group costs at least $`P_n`$ by fixing $z$ to one requested address. All $t$ outputs together cost at most

```math
P_n+h+2t-2+t .
```

Compute parity once, complement the address bits, build the binary address tree with fewer than $2t$ AND gates, then mask the common answer. At $`n=t^2`$ the sum of separate minima is $`\Omega(t^3)`$, the optimum joint cost is $`\Theta(t^2)`$, and deleting **any one** saves at most $O(t)$. The conclusion applies to this frontier. It supplies no large deletion price elsewhere.

## Verification boundary

[Frontier.lean](Frontier.lean) proves the queue induction for natural-valued costs from the leaf bound, transition between levels, split inequality and one affordable deletion which does not increase the pending parent count. These hypotheses are instantiated above by hand. Run `lean +leanprover/lean4:v4.19.0 Frontier.lean` in this directory. Both printed theorems use only `propext` and `Quot.sound`. The real-valued argument, circuit interpretations and examples are hand proofs. See [the scope comparison](comparison.md) for the size of the barrier, sources and limitations.
