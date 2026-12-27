# How much did the fan-in bound buy?

Use the exact square decision problem of [the adaptive bound](adaptive.md). Here the outer circuit may query one arbitrary Boolean language, one query per bit, and the inner paid De Morgan witness model stays fixed. Compare with the [packed oracle circuit and pin accounting](https://github.com/amcnamara/research-complexity/blob/5d54a8a140d5f40e424f7547664c03a3d246dfdb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle/comparison.md). The following redesign preserves **all four asymptotic orders** of its query count, maximal arity, oracle depth and total pins. It changes the language by a constant tag, adds nesting, and need not preserve leading constants.

Write $`N=2^n`$, $`s=n^2`$, $`a=2^{\lfloor\log_2 s\rfloor}`$ and $`b=a^3`$. The packed model has raw blocks of length $b$, branching factor at most $a$, description width $`w=\Theta(s^2)`$ or $`w=\Theta(s\log s)`$ including validity, and

```math
Q=\Theta(Nw/b)\text{ one-bit queries},\qquad
\Theta(b)\text{ maximal arity},\qquad
\Theta(n/\log s)\text{ oracle depth},\qquad
\Theta(Nw)\text{ pins}.
```

Indeed the bottom has $`N/b`$ nodes and the number of nonroot nodes is of that order. Each sends $w$ answer bits, with one final root bit. Data pins at a join number at most $aw$, which is $`O(b)`$ and can exceed $b$. The header has $`O(n+\log w)`$ pins per query. Each bottom raw bit occurs in $w$ query inputs. The only ordinary gates required are the two shared constants.

For clarity, at each nonroot subcube the map reports failure or a canonical short description of a size-bounded inner circuit agreeing throughout that subcube. The description determines the whole restriction. Joins can therefore reconstruct the parent labels on success, and failure propagates because a parent witness would be valid on every child. The root asks only for validity. Consequently the bottom output vector already recovers accepted inputs using $`wN/b=o(N)`$ **fixed** observations in the original design. The following change eliminates that property.

## Redesign within those orders

Let $`t\sim n\log_2 n`$ be the integer radius in [the ordinary guard](redesign.md). Put

```math
c=\lfloor\sqrt{Q/t}\rfloor,\quad u=\lfloor b/2\rfloor,\quad
q=cu,\quad L=tq=\Theta(b\sqrt{Qt}).
```

For all sufficiently large $n$, $`c\ge2`$ and $`L=o(N/b)`$, since $`L=O(\sqrt{Nbwt})`$ and $`b^3wt=o(N)`$. Partition into $t$ balanced buckets, each with $q$ balanced nonempty groups. Partition the groups in each bucket into $c$ chunks of $u$ groups each.

* In one group, build an activity tree on its raw bits of arity at most $b$. At each internal node query OR and, separately, whether at least two child activities are 1. Collect the latter bits as collisions. A group of size one uses its raw bit as activity.
* In each bucket take all unordered pairs of **chunks**. On the list of $2u$ group activities belonging to a pair, one query asks whether at least two are 1. This detects every pair of active groups, including two in the **same** chunk since $`c\ge2`$. No chunk activity is output.
* Use a tree of OR queries of arity at most $b$ on all collision bits to form the guard $G$. Thus $`G=0`$ exactly when there is at most one 1 per bucket. Internal operations of a query are unobservable.
* Add the bit $G$ as an input to every original bottom query. On 1 use its original data, on 0 use an all-zero block in that query. No raw mask outputs are needed. Leave all joins unchanged in meaning.

A two-bit tag suffices for a single fixed language with four modes (OR, at least two, guarded bottom, original join). For each of the last two modes the original header and raw or join data follow the tag, with one extra guard bit in a fixed position in the guarded mode. Malformed strings may give zero. Constant and guard pin occurrences count at every use. All original answers now describe the evaluation on the original table if $`G=1`$, and on the zero table otherwise. Correctness follows from membership of the zero table and the entire guard-zero family in the accepted ball.

**Accounting.** For $m$ leaves, batch full sets of $b$ children in parallel, carrying leftover wires forward until the last reduction of at most $b$ children. There are $`J(m)=\lceil(m-1)/(b-1)\rceil`$ internal nodes. All but possibly the last remove $`b-1`$ wires each. The height is $`O(1+\log_b m)`$. After $j$ full rounds there are at most $`m/b^j+b`$ wires by the recurrence $`m'\le m/b+b-1`$, so at most two further rounds are needed once $`b^j\ge m`$.

Sum $`J(m)`$ over the group sizes to get $`H\le N/(b-1)+L`$. With $`P=t\binom c2`$ chunk queries, the added number of queries is exactly

```math
2H+P+J(H+P)=O(N/b+L+Q)=O(Q).
```

Every extra query has at most $`b+2`$ pins, so the added pin count is $`O(bQ)=O(Nw)`$, including at most three new pins per original query. The old raw data pins remain. The two guard trees and chunk step add $`O(1+\log_b N)=O(n/\log s)`$ oracle depth. There are still $Q$ original queries, and their path lengths are retained. This proves the four stated orders.

## Consequence for observation

On inputs with at most one 1 per bucket, all collision and guard bits are zero and **all** modified old answers are constant. Each other wire is a raw bit, a within-group subtree activity or a constant. By the same [zero path and laminar arguments](redesign.md), the union of inspected wires needs at least $N$ different names and

```math
D\ge L=\Omega(b\sqrt{Qt})=\Omega(\sqrt{Nbwt}).
```

This is an unconditional example for the oracle model. It keeps the **decision**, without requiring the same witness on accepted inputs. Each bottom query now has an input depending on other blocks. Thus the one-way local summary hypothesis was explicitly removed.

For any circuit at these oracle budgets, the graph estimate in [the upper proof](adaptive.md) gives $`W=O(N+b^2 Q)`$ and $`D=O(b\sqrt{Q n^2\log n})`$. This is within a factor $`O(\sqrt n)`$ of the construction. In contrast, all ordinary circuits of size $`S=O(N)`$ satisfy $`D=O(\sqrt{N n^2\log n})`$. The ratio of the oracle example's lower bound to this last scale grows as $`\Omega(\sqrt{bw/n})`$. Equivalently, an ordinary implementation required to preserve this large depth would need $`N+7S=\Omega(Nbw/n)`$ by the upper proof. This is a condition on the available observations, with no reason for an arbitrary implementation of the decision to preserve it.

The factor from counting pairs of incident wires matters quantitatively. A universal substitution of total pins for $W$ in the square-root bound would fail, as the same ratio using $`\Theta(Nw)`$ pins still grows as $`\Omega(\sqrt{b/n})`$. At the coarser scale of an unspecified polynomial in $n$, the square-root exponent survives on both sides. No decision lower bound at the class endpoint follows.

[packed.py](packed.py) checks both exact width formulas and the displayed parameter inequalities on $`256\le n\le2048`$. It enumerates all inputs on four small layouts, with arities 2, 4 and 5, tests guard correctness, counts the queries and data pins, and checks every raw and guard label. It omits constant headers and the original decision gates. The language specification and asymptotics are hand arguments. Replay with

```sh
python3 -B programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/packed.py
```

## Which port did this use?

The [one-bit interface of ORACLE](https://github.com/amcnamara/research-complexity/blob/d977e7202cd80dcd9e6368906aab699fa7a29d84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-selector/selector.md#interface) specifically requires a function of the **complement alone**. In the packed redesign give block $i$ its modified bottom answers together with $G$. Fixing its complement and this message determines the decision, since $G$ and that complement determine every other bottom answer. Charging even a separate occurrence of $G$ at every block gives total width $`(w+1)N/b=o(N)`$. The cone of each message stops at the one designated guard and its own data, apart from constants.

Yet **all simultaneous messages** agree on zero and every unit table. Every raw block here has $`b\gt t`$ data bits. With the complement fixed to zero, two of its coordinates are in the same bucket and setting both changes $G$. Thus this designated bit depends on the block itself. With the block zero, the complement can also change $G$. The one designated port is mixed.

Formally setting $G$ to 1 would restore the unguarded answers, identifying each live block. That setting need not occur during an inspection on the input of interest. The example separates reading actual wires from evaluating gates under a changed setting. It gives no counterexample to the complement-only theorem, no exclusion of alternative interfaces, and no violation of an ordinary size bound.
