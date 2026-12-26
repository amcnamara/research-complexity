# Reversing order on pivotal inputs

**Candidate for [reuse](../../../../../../OBLIGATIONS.md).** Fix both positive cofactors. A single test on their common pivotal set works for **every** compatible guard. It holds in particular when this set is closed under coordinatewise majority. A separate incidence criterion characterizes whether the test is possible at all, even with unlimited auxiliary gates. These are statements about a specific substitution. The optimal unrestricted deletion price remains open.

## One output and one wire

Use nonuniform circuits, exact on the entire Boolean cube, with arbitrary depth and sharing. Count binary AND and OR and unary NOT once each. Inputs, constants, wires and fan-out are free. Write $`f(x)=H(x,\neg G(x))`$ for one increasing bit on $n$ inputs. Both $H$ and $G$ are positive. Let $B$ be their joint binary count, $h$ the count reachable backwards from the output treating the complemented signal as a leaf, and $g$ the count for $G$. Positive gates shared across the two cones count once in $B$. Define

```math
A(x)=H(x,0),\quad D(x)=H(x,1),\quad W=\{x:A(x)=0,\ D(x)=1\}.
```

Words are sets. Write $L$ and $U$ for the minimal and maximal elements of $W$. The set is order convex. On comparable members of $W$ the guard is constant, since $G$ and $f$ are both increasing and opposite there. This observation and the one-sided versions of the next signals occur in [the earlier deletion argument, (7)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md).

Choose a positive vector $T$ on the original inputs. Start with constants, or allow any raw wires, at zero cost. For a general choice let $t$ count all its binary gates jointly. Form

```math
\begin{aligned}
s_i(x)&=A(x\cup\{i\})\lor\big(T_i(x)\land D(x\setminus\{i\})\big),\\[0pt]
R(x)&=\{i:s_i(x)=0\},\qquad J(x)=G^*(s(x)),\qquad G^*(v)=\neg G(\neg v).
\end{aligned}
\qquad (1)
```

Only $s$ and $J$ are computed. Swap AND with OR and exchange constants throughout a copy of $G$. This computes $J$ positively. The set $R$ is a proof device. It reverses inclusion. At a pivotal word, an individually impossible insertion forces a zero in $R$ and an individually impossible deletion forces a one. In particular

```math
p\subseteq R(p)\quad(p\in L),\qquad R(q)\subseteq q\quad(q\in U).
\qquad (2)
```

Indeed deleting a present bit of $p$ keeps $A$ zero but must kill $D$, while adding an absent bit of $q$ keeps $D$ one but must activate $A$.

**Test for a given guard.** Exactly the following endpoint conditions are needed for (1) to replace the NOT everywhere in $H$.

```math
G(R(p))=0\ \ (p\in L,\ G(p)=0),\qquad
G(R(q))=1\ \ (q\in U,\ G(q)=1).
\qquad (3)
```

Necessity holds on the endpoints themselves. For $`p\subseteq x\subseteq q`$ in $W$ the guards at all three agree. If low, use $`R(x)\subseteq R(p)`$. If high, use $`R(q)\subseteq R(x)`$. Thus $`J(x)=\neg G(x)`$ throughout $W$. Elsewhere either value gives the same output.

**Test independent of the guard.** For fixed $H,T$, the same vector $s$ works with the dual of every positive guard giving an increasing output if and only if

```math
A(R(p))=0\ \ (p\in L),\qquad D(R(q))=1\ \ (q\in U).
\qquad (4)
```

These inequalities are equivalent to $`R(W)\subseteq W`$ by order reversal. By (2) each tested image is comparable with its endpoint, so (4) implies (3). For necessity try the two guards $A,D$. They give total increasing answers $D,A$ respectively, forcing both tests. The empty pivotal set needs no gates for a replacement. All these conditions can be checked on the finite supplied data without an optimum circuit. No efficient recognition claim is made.

**Charge.** When (3) holds, the minimum positive separator cost $P$ in the [sprint](../../../../SPRINT.md) satisfies

```math
P\le 2nh+2n+t+g,\qquad S_0(f)\le h+2nh+2n+t+g.
\qquad (5)
```

Keep one output circuit reading $J$ at all old consumers, at most two independent frozen copies per coordinate, two gates per combination, one shared auxiliary computation and one dual gate per physical guard gate. No signal is fed back into its own definition. A gate with many consumers in a copy is still just one gate. For **constant** $T$, on $W$ the first reply is at most the second. Select one reply per coordinate, with no combining gate, obtaining $`P\le nh+g`$. Unused guard coordinates may be skipped.

Searching arbitrary auxiliary circuits just for (3) would be circular. For example one could set every $T_i$ to a known positive implementation of $f$. On low pivots this selects all deletions, giving $`R(x)\subseteq x`$, and on high pivots all insertions, giving $`R(x)\supseteq x`$. Use a priced, specified rule or a structural condition such as the following.

## A sufficient closure property

Assume $W$ is nonempty and closed under ternary coordinatewise majority. Take any $`b\in W`$ and $`T_i=1-b_i`$. At $`x\in W`$, the set $R(x)$ is obtained by moving every individually movable coordinate toward $b$ simultaneously. For $`b_i=1`$ use the insertion test, and for $`b_i=0`$ use the deletion test. If two sets of moves give members of $W$, their union of moves does too. Take the majority of those two words and $b$. Starting with single moves proves (4).

For instance binary constraints on the pivotal words suffice if their conjunction defines $W$ exactly. Every binary projection of a majority agrees with one of its three parents on both positions. When $W$ is described by a list of nonempty positive clauses and forbidden all-one sets of length at most two, one can implement even the individual replies locally. For insertion at $i$ take the OR over forbidden sets containing $i$ of the AND of their other inputs. For deletion take the AND over positive clauses containing $i$ of the OR of their other inputs. On $W$ these give exactly the two replies since the opposite constraint type is preserved by that move. The inside operations are wires or constants. If the lists contain $c$ literal occurrences altogether, $`P\le c+g`$. This charge applies to explicit lists, even if constructing such lists from compressed cofactors would be expensive.

## An exact obstruction for arbitrary auxiliary size

Make the bipartite incidence graph of $L$ and $U$, with separate copies of a word in both sets. Join $p$ to $q$ when $`p\subseteq q`$. A positive $T$ satisfying (4) exists, **without a size bound**, exactly when each vertex can choose one neighbor, $`\sigma(p)\in U`$ or $`\tau(q)\in L`$, such that

```math
p\subseteq q\quad\Longrightarrow\quad \tau(q)\subseteq\sigma(p).
\qquad (6)
```

Given (4), choose $`\sigma(p)`$ above $R(p)$ and $`\tau(q)`$ below $R(q)$, using (2). Order reversal gives (6).

Conversely, take the following positive vector, using the empty AND and OR conventions.

```math
T_i(x)=\bigwedge_{q\in U:\ i\in\tau(q)}
                  \ \bigvee_{j\notin q} x_j .
\qquad (7)
```

The inner signals are shared. The zero positions at $x$ are the union of $`\tau(q)`$ over $`q\supseteq x`$. At $p$ this union lies inside $`\sigma(p)`$. The clamp in (1) can add a position there only if deleting it kills $D$, so that position belongs to $p$. Thus $`R(p)\subseteq\sigma(p)`$. At $q$ every bit of $`\tau(q)`$ survives, since it is present at $q$ and cannot trigger the insertion test. Hence $`R(q)\supseteq\tau(q)`$. This proves (4). Formula (7) costs at most $`2n|U|`$ gates, possibly exponential. Interchanging the two sides gives $`2n|L|`$ by taking $`T_i(x)=\bigvee_{p\in L:\ i\notin\sigma(p)}\bigwedge_{j\in p}x_j`$. For this version the zero positions at $p$ are $`\sigma(p)`$, and those at $q$ contain $`\tau(q)`$ by (6).

**Graphs with no four-cycle.** Condition (6) then holds exactly when each connected component has at most one cycle. Indeed an edge not chosen by either endpoint would complete a four-cycle with the two choices and the required fourth edge. Conversely, covering each edge by an endpoint's choice suffices for (6). Counting gives at most as many edges as vertices per component. In a tree choose toward a root and let the root choose any neighbor. With one cycle choose around it and direct the attached trees toward it. There are no isolated vertices.

Take $`D=[|x|\ge2]`$ and $`A=[|x|\ge4]`$ on five bits, with $`H=A\lor(D\land z)`$. The graph between weights two and three has 30 edges on 20 vertices. Two distinct pairs lie together in at most one triple. Thus (4) is impossible even with unrestricted positive ties. Yet the graph is connected by single exchanges of pairs through triples. Every compatible guard is constant on $W$, so each actual answer is simply $A$ or $D$. This rules out requiring the same (1) for all guards. It gives no size lower bound for an individual answer.

## Keeping an earlier prefix of NOTs

There is a direct adjacent-budget consequence. Take $k$ earlier NOTs with outputs $u$ and positive input circuits $`g_j(x,u_{\lt j})`$. Keep the prefix intact. Treat these outputs as formal inputs to $A,D,G$. For a fixed history use

```math
A'= A\lor\bigvee_{j=1}^k(g_j\land u_j),\qquad
D'= D\land\bigwedge_{j=1}^k(g_j\lor u_j).
\qquad (8)
```

The region $`A'=0,D'=1`$ consists exactly of the pivotal words realizing this history, since the factors force opposite values at every earlier gate. These separate upper and lower tests need not be ordered on unrealized words. Their positivity in $x$ and their stated values on the region suffice for the implication from (4) to (3) in each fibre. The converse for all guards was only asserted in the one-NOT model. Use the same $u$ in all modified inputs. The dual guard consumes $s$ and the already computed $`g_j=\neg u_j`$ on the original input. This combines both history checks, extending the [positive proof producer](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) without proof tables.

If each such region is majority closed, choose one anchor per nonempty history, with arbitrary defaults. Compute one flag per history by a prefix tree on the two available signs of $u$, then use an OR of flags per tie bit. For $B$ binary gates in the entire supplied circuit this gives

```math
S_k(f)\le k+B+2n(B+2k)+2n+B+(n+2)2^k .
\qquad (9)
```

Keep the original $k$ NOTs, prefix and output wiring. Each frozen evaluation costs at most $`B+2k`$ binary gates. Each tie uses two gates in (1). The dual guard costs at most $B$. The flag tree uses at most $`2(2^k-1)`$ ANDs and each OR costs at most $`2^k`$. Thus the bound is polynomial at logarithmic prefix length. A common anchor satisfying (4) on every history removes the lookup cost even for larger $k$. This conclusion requires the stated structure in the supplied realization. Redesign can change every region.
