# The checked lower bound survives the remote restriction

**REVERSE · reuse · candidate under three premises.** On the [fixed graph and charge](layout.md#fixed-choices-and-sizes), set $P=16v$, $`\ell=\log_2 P`$ and $`R=\lceil(\log_2\ell)^2\rceil`$. Let $U,V$ be the full upward and downward sets and $`X_*,Y_*`$ the [residual sets](flag.md#model-and-witnesses). Every odd component of every witness for a word of $`Y_*`$ escapes every host ball of radius $R$. Even requiring **one common path of linear order** in every such component of every tested negative leaves the checked lower bound intact. The result is for every sufficiently large order. No subsequence selection is used.

At the exact cap $`P^8`$ the main implication is

```math
K_8(P;U,V)\ \ge\ K_8(P;U,Y_*)\ \ge\space
K_8(P;X_*,Y_*)\ \ge\ \ell-\log_2\ell-O(1). \qquad (1)
```

This also holds after deleting from $`Y_*`$ all negative words caught by the previously optional one-NOT uniqueness test. For any fixed exponent $a$ replace eight by $a$ and allow the constant to depend on $a$. The result **recovers** the checked coefficient. A matching construction on the simultaneous packed tests below identifies the first loss towards improving it.

## Optimization and cost convention

Use binary AND and OR and unary NOT. Pay for each physical gate once, including input negations and shared producers. Inputs, constants, wires, depth and fan-out are free. Require zero error on the specified sets, with arbitrary other answers and full freedom to redesign. For sets $X,Y$, let $`C_k(X,Y)`$ be minimum total size with at most $k$ NOTs, and $`K_a(P;X,Y)`$ the least such $k$ giving size at most $`P^a`$, or infinity if impossible.

Let $`J_m(X,Y)`$ be the minimum size of a **single monotone DAG** outputting nested cuts $`B_j=[r\ge j]`$ for $`1\le j\lt m`$ and increasing decisions $`D_j`$ for $`0\le j\lt m`$. Only $`D_{r(x)}(x)`$ is required correct on each promised word. The rank $`r=\sum B_j`$, the decisions, auxiliary gates and all reuse are optimized together. Allow empty ranks. Set $`B_0=1,B_m=0`$.

For both $`(X,Y)=(U,Y_*)`$ and $`(X_*,Y_*)`$ we prove with an absolute $`c\gt0`$

```math
\begin{aligned}
\log_2(2C_k(X,Y)+1)&\ge c(\ell+P/2^k) &&(k\ge0),\\[0pt]
\log_2(2J_m(X,Y)+1)&\ge c(\ell+P/m) &&(m\ge1).
\end{aligned} \qquad (2)
```

The inputs to the proof are exactly the simultaneous induced packing, the fixed-alphabet full Index lifting to rational polynomial calculus, and the connected odd Tseitin degree theorem with inclusive middle third. [Layout and statements](layout.md) give the pins, constants and hypotheses. The other ingredients here are deductions.

## Transfer without a gate multiplier

Use [the projection](flag.md) in the [layout](layout.md). Denote its connected subcubic source by $H$ with $`p=\Theta(P)`$ ports. The output graph is the unchanged four-regular family. We do not require a smaller four-regular member to occur inside it. Both source closures are mapped in their entirety by **one** word map, independent of the budget, order of extraction, rank choices and tested pair. Write $`\pi`$ for the coordinate readout.

For arbitrary subsets $`A\subseteq U_H`$ and $`B\subseteq V_H`$ and for $`\mathcal C=C_k`$ or $`J_m`$,

```math
\mathcal C(\Phi(A),\Phi(B))=\mathcal C(A,B). \qquad (3)
```

To go from a host circuit to a source circuit replace each input by the corresponding bit or constant. For the reverse use $`\pi`$. In the joint model substitute once in the entire DAG including the cuts. The same ranks are reached on the images, and every decision remains increasing. Thus (3) prices optimized circuits, including arbitrary simultaneous repairs. No physical gate is replicated. Taking $`A=U_H,B=V_H`$ lower bounds both target minima even with the stronger common path requirement.

For later use define $M$ as the OR of the target ports set to constant zero by $`\Phi`$. A host positive with $M=0$ is below $`\Phi(\pi(x))`$, so $`\pi(x)\in U_H`$ by (3) of [the projection](flag.md#the-map-on-all-words). Every word below $`\Phi(B)`$ has $M=0$ and decodes below $B$. If $B$ is downward closed then for any negative test set $Z$ with $`\Phi(B)\subseteq Z\subseteq\downarrow\Phi(B)`$, the **all-positive** price satisfies

```math
\begin{aligned}
C_k(U_H,B)&\le C_k(U,Z)\le C_k(U_H,B)+P+1,\\[0pt]
J_m(U_H,B)&\le J_m(U,Z)\le J_m(U_H,B)+P+m .
\end{aligned} \qquad (4)
```

Take the OR with $M$ at the final output, or separately at each decision with the same $M$ and unchanged cuts. The same estimates hold for $`X_*`$ in place of $U$. This is an upper bound for the stated test set $Z$ only. Some words outside that set can use ports where $`\Phi`$ is always zero.

## Lower bound on the source

Each port of $H$ is essential for both source closures taken together. Choose a global address attaining the port. A column with constant tables can have just its vertex defective and all others identically satisfied, by (1) of [the projection](flag.md#model-and-witnesses). Deleting that port from the row gives a negative differing at that bit alone. Counting input wires into a connected output cone gives $`C_k\ge p-1`$ regardless of unary gates.

For $`J_m=J`$, there are at most $J+1$ distinct nonconstant cuts. Indeed at most $J$ are gate outputs, and two distinct raw bits are incomparable on the cube. Hence there are at most $J+2$ attainable ranks, since the distinct nonconstant cuts are nested. Drop all unattained decisions. There are at most $2J$ input bits feeding binary gates, at most one used directly as a nonconstant cut, and at most $J+2$ used directly as decisions. Thus $`p\le3J+3`$. This gives the $`\ell`$ term of (2) even with arbitrarily many empty ranks.

### One successful comparison

Let $`Q=2^k`$ for $`C_k`$, or $Q=m$ for $`J_m`$. Given $Q$ disjoint connected induced hard pieces from [the pruned packing](layout.md#preserve-the-simultaneous-estimate), apply the [pinned saved-row argument](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate) on $H$. It needs only connectedness and the port definition for the ambient graph. We detail the price for the two models.

At each stage allow the full address and table product on the active internal edges. Use previously saved internal addresses on earlier pieces, zero on other exterior and crossing edges, and raise all unprocessed exterior stars to full. For the column, use constant tables off the active internal edges, satisfying every exterior vertex identically. Each component of the exterior has a crossing edge into the active set. Meet its equations from the leaves of a spanning tree, ending with that crossing edge. The resulting adjusted active charge is odd by summing the exterior equations. Lower the column on earlier pieces to the saved row indicators. Every current negative is then below every previously saved positive. Current exterior stars on the two sides match, and every directed port disagreement names a defective active vertex.

In the joint model maintain a bound $j$ from above on the ranks of current negatives, initially $m-1$. If every current positive has rank at least $j$, then

```math
B_{j+1}\lor (B_j\land D_j) \qquad (5)
```

separates this entire product for at most $J+2$ binary gates. Ranks on either side of $j$ are taken care of by the cuts, and only at $j$ is a decision needed. Otherwise save a positive of lower rank and lower the bound to that rank. The nesting preserves the invariant. There can be at most $m-1$ decreases. Thus there is one successful comparison on at most $m$ pieces.

For an ordinary circuit with $`u\le k`$ unary gates use the monotone lexicographic rank given by their **input** bits in topological order. At the first changing bit on a comparable pair, all earlier NOT outputs agree. The producer therefore changes upwards. For one threshold string, substitute the complements of its proposed bits at all NOT outputs, retaining the $s-u$ binary gates of the original circuit of size $s$. Starting from the resulting output go backwards through the producers. Take OR with the producer at a proposed zero and AND at a proposed one. The first actual mismatch forces the correct comparison, and equality gives the original answer. This implements the effect of (5) for at most $s$ binary gates, for any wiring of the original producers. The same descent uses at most $`2^u`$ stages.

A successful monotone circuit of $g$ binary gates yields at most $2g+1$ rectangle nodes by the gate-to-rectangle argument in the pinned proof. One node per reachable gate or input suffices, branching on the left at OR, the right at AND. Thus with $`D_{\min}`$ the least piece search size we obtain

```math
2C_k+1\ge D_{\min}\quad(Q=2^k),\qquad
2J_m+5\ge D_{\min}\quad(Q=m). \qquad (6)
```

The constants in the two displays refer to the corresponding choices of pieces. The proof never adds separate minimum prices over ranks.

### All scales in one graph

Take $`t=\lfloor\rho n/(2Q)\rfloor`$ where $`n=\Theta(P)`$ is the fixed skeleton order in [the layout](layout.md). If $`t\ge\lceil\log_2 n\rceil`$, we have $Q$ pieces with $`\log_2 D_{\min}\gt\kappa t-2`$ and $`t\ge\rho n/(4Q)`$. Together with the port bounds this yields (2), absorbing constants including the four extra units in (6). Otherwise $`P/Q=O(\ell)`$ and the port bounds suffice alone. By (3) the source estimates apply to the tested host subsets and therefore to both residual comparisons. At cap $`P^8`$, (2) gives $`2^k\ge cP/(8\ell+2)`$ or $`m\ge cP/(8\ell+2)`$ respectively. Replace eight by any fixed positive $a$ for the corresponding cap. For $`a\lt1`$ the linear size term eventually excludes a circuit. At $a=1$ the same necessary negation estimate applies when a circuit exists.

## Where the improved coefficient is lost

Fix $a=8$ first, or any fixed $`a\gt1`$. Take $`t=\lceil C\ell\rceil`$ with $`\kappa C\gt a+3`$ and $`C\ge2`$. Use the [retained packing](layout.md#preserve-the-simultaneous-estimate) at that scale and add singleton parts outside its pieces to partition $H$ into $`\Pi`$. There are $`L=\Theta_a(P/\ell)`$ hard pieces. Let $`B_\Pi`$ consist of the source negatives having a witness whose odd component lies in some part, where one such component suffices. Set $`Z_\Pi=Y_*\cap D^{-1}(B_\Pi)`$ for the [monotone decoder](decoder.md). One may additionally require the compulsory path from [the projection](flag.md#all-witnesses-have-the-same-compulsory-path).

The lower extraction uses only $`B_\Pi`$ on the source negative side. Its tables off the active piece have slope zero and the exterior equations are identically satisfied. The active piece therefore contains an odd component even after lowering earlier words. Every projected negative is in $`Z_\Pi`$, independently of the order and all saved addresses. If $`2^k\le L`$ or $`m\le L`$, (6) forces the respective size above $`P^a`$. This holds for the residual positive side too.

For the upper bound we give the exact ranks used. On source words take for each part $S$ the increasing function $`f_S`$ asking whether the projected tuple lists on the internal edges have binary affine hulls admitting common edge addresses. An empty list fails. It accepts all source positives. A witness having an odd component inside $S$ refutes $`f_S`$ by summing the preserved equations over that component. Thus their conjunction suffices. This is the [regional calculation](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#exact-negative-scope) in degree at most three. Its proof uses only bounded degree. Each test has an ordinary circuit of size $`O((h_S+1)^3)`$ where $`h_S`$ is its number of local ports, by the same affine-equation count.

Use the [shared shift by width](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#the-shift-by-a-whole-interval). Put $`w=\lfloor c_a\ell\rfloor`$, $`r=\lfloor |x|/w\rfloor`$ on the decoded source word $x$. Supply the unary bits of

```math
|x_S|+w f_S(x_S)
```

for each part, since each cut is one clipped window of width $w$. Together they cost at most

```math
O\left(\sum_{S\in\Pi}(h_S+w+1)(h_S+1)^3
\sum_{j=0}^{\min(w,h_S)}\binom{h_S}{j}\right).
```

For $`h_S\le C'\ell`$ choose $`0\lt c_a\lt C'/2`$ so small that $`c_a\log_2(eC'/c_a)\lt a-1`$. The binomial sum bound at $`\lceil C'\ell\rceil`$ then makes the whole price $`o(P^a)`$. Sort these unary bits together once, and the source word once, in $`O(P\ell^3)`$ gates. At rank $r$ take the former list's cut at $`rw+w|\Pi|`$. All parts passing forces that cut, while one failure leaves the sum below it. The latter list supplies the rank cuts. The decoder costs at most $4P$ once. The [rank selector](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#select-one-decision) adds at most $6(m-1)$ gates with at most $`\lceil\log_2 m\rceil`$ NOTs for $`m=1+\lfloor p/w\rfloor`$. Everything fits the **same** cap.

Consequently, with $X=U$ or $`X=X_*`$, on this fixed collection of simultaneous tests,

```math
\begin{aligned}
K_a(P;X,Z_\Pi)&=\ell-\log_2\ell+O_a(1),\\[0pt]
\min\{m:J_m(X,Z_\Pi)\le P^a\}&=\Theta_a(P/\ell).
\end{aligned} \qquad (7)
```

There is room to change $C$ when choosing the tested subfamily for a different cap. The host and the projection are fixed. Equation (7) rules out any coefficient $`\beta\lt1`$ from the required answers in these tests alone. It does not settle that coefficient on all of $`Y_*`$.

The same obstruction extends to all local source placements of polylogarithmic scale at once. Use $B$ consisting of negatives with an odd component in an $H$-ball of radius $R$, and use $`Z_B`$ as in [the decoder](decoder.md). The [ball coloring estimate](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#one-test-for-all-bounded-radius-placements) applies with the same upper degree bound four and now $`p=\Theta(P)`$ bits. A ball has at most $`2\cdot3^R`$ vertices and $`2^{O(R)}`$ colors suffice for disjointness within a color. The common rank uses width $`\Theta_a(\ell/(1+R))`$ and $`O_a(P(1+R)/\ell)=o(P/\ell^\beta)`$ ranks for every fixed $`\beta\lt1`$. Its cost is $`o(P^a)`$ including the decoder and selection. The retained pieces for $`t\le\ell^B`$ at any fixed power $B$ fit these balls eventually, by the same logarithmic diameter argument for expanded pieces with constant expansion. These decoded obstructions can be local in $H$ even though every witness on their **host images** has the long compulsory path.

## Returning to the full problem

The lower transfer in (1) and (2) has **zero change of exponent**. No gate is spent going from the full requirement to a subset. Pullback to the smaller source at cap $`P^8`$ permits a constant multiple of $`p^8`$, possibly exceeding the literal $`p^8`$. The proof used $`P^8`$ throughout. If converting that allowance to a pure source power, $`p^{8+\varepsilon}`$ suffices for every fixed $`\varepsilon\gt0`$ eventually.

Conversely (7) is an upper bound only for the indicated tests. For a purported upper bound on **all** $`(X_*,Y_*)`$, the [previous composition argument](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md#consequence-for-the-requested-lower-bound) gives for $`1\lt a'\lt8`$ on the base residual sets

```math
K_8(P;U,V)
\le \max\{K_{a'}(P;X_*,Y_*),\ \ell-\log_2\ell+\log_2(1+R)\}
+O_{a'}(1).
```

Require $`a'\gt3`$ if also removing negatives caught by the optional uniqueness test. Thus (1) bounds the difference from the residual budget at that lower cap by at most $`\log_2(1+R)+O_{a'}(1)`$ in the upper direction. The general implication at $`1\lt a'\lt a`$ holds for residual NOT budgets at most $`\lceil\ell\rceil`$. At equal joint cap the available composition has additive $`o(P^a)`$ size cost with $`O_a(P(1+R)/\ell)`$ extra ranks for $m=O(P)$. These upper transfers require the stated slack. The first missing result is a stronger lower on negative words beyond the cheap decoded tests, or a growing saving covering all remaining words.
