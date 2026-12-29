# A single large direct block retains the uniform lower comparison

**PRODUCT · candidate for circuit.** Fix the [shared-negation comparison](../../../../SPRINT.md) and all Lift2 links at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the [residual promise](../../reports/2026-12-29-000129-remaining.md) of `650a92ed60cd5d5a827a8dcf55d6049786919779`, using the two outputs in [projected budget](../l3-projected-budget/budget.md) at `496ffd047fbec9d7ef5a71c5f7fc8cc7779cf20f` for one fixed logarithmic upper scale. Use the [direct permission map](../l3-product/product.md#the-map-and-constants) of `86682b0a0c758623998ecc4f32f4378a58c4789a`.

## Claim

Fix the ordered split graph, socket labels, cell trees, request order, matching, constants and singleton charge at the first core vertex. There are $`P=16v`$ raw ports and $`\ell=\log_2 P`$. The full $U$ accepts every superset of a coherent binary edge-address row. The full $V$ rejects every subset of the word allowed by any common pair of table bits per edge with the prescribed vertex parities. We use zero error, binary AND and OR, and unary NOT including input complements. Count each physical gate once. Inputs, constants, wires, fan-out and depth are free. Circuits are nonuniform.

Let $`\pi`$ be the **single** direct map taking all $`n=\lfloor v/(10A)\rfloor`$ owners, with any one fixed reserved socket marked and the original installation constant $A$. This is one fixed positive fraction, namely the whole skeleton. Write $Q$ for its image cube. For $`Z=\{F_-=0,F_+=1\}`$ consider just

```math
 (U\cap Q\cap Z,\ V\cap Q\cap Z).\qquad (1)
```

All raw physical ports are available. No labels of subproblems, membership bits or witnesses are inputs. Under the induced packing premise and the indicated [lifting and connected degree lemmas](crossed.md) at `09a90ce00ebd9c3eb3afab5e1eef6829705369d2`, **every** separator of (1) of total size $s$ with $k$ NOTs satisfies, eventually and uniformly in $k$,

```math
 \log_2(2s+1)\ \ge\ c\left(\ell+\frac P{2^k}\right) \qquad (2)
```

for some fixed $`c\gt0`$. In particular the monotone size is $`2^{\Omega(P)}`$ and at $`P^8`$ the lower bound is $`k\ge\ell-\log_2\ell-O(1)`$. The monotone conclusion alone holds on **any** one connected induced expanding piece on a fixed positive fraction of owners, with the same degree and expansion bounds. The proof of the simultaneous estimate uses the available packings within the chosen full skeleton.

These are lower bounds on decision, including arbitrary redesign. The covered logarithmic images from the earlier result are disjoint from (1). This recovers the order of the [reviewed full-host lower comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md), on fewer words. It gives no improvement to its coefficient of $`\log_2\ell`$. The existence of monotone computations on growing **narrow intervals** at one polynomial degree does not follow either way from a hardness proof on the entire range of weights.

## Direct words and the two local tests

A socket $u$ has two cycle neighbors and at most one link neighbor. Each logical edge has $`q=2^{32784}`$ labels. A permission bit $`X_{u,z}`$ is free for each incident label tuple $z$. On the direct map this bit enables one nonzero port at its particular physical tuple vertex. Every other port there and all other physical ports outside these permission positions are fixed. Thus
$`|\pi(X)|=D+|X|`$ for one constant $D$ and the map uses no gates.

The exact test on these words is feasibility of binary coefficients on permitted tuples. For each edge and each label require equality of the two endpoint marginal sums for that label. Require total one at the marked socket. Summing over the labels propagates odd total to every socket by connectivity. In the physical installation the coefficients occupy the designated incidences of their tuple vertices, cell-tree interiors impose even parity and the marked unit tree supplies the one anchor. All local lists are affine and every list except that anchor contains the zero star. In particular feasibility gives a coherent row and membership in $U$. Infeasibility gives $V$ by summing inconsistent affine equations to obtain common slopes, with offsets realizing the even difference from the original charge. These are the direct map properties at the cited pin. **Every** word in $Q$ is labelled.

Let $`\mathcal B`$ be the earlier fixed family of regional tests. For some constant $H$ every $B$ in it uses at most $`H\ell`$ physical ports. The following arguments work for every family with this size bound.

* $`F_+`$ requires simultaneous affine-hull feasibility on each $B$, leaving its boundary free. If for each $B$ some successful direct word agrees on its observed ports, then $`F_+=1`$. The successful words may differ from one $B$ to another.
* $`F_-`$ requires for each vertex one response in a containing $B$. The response is a binary edge vector supported inside $B$ with a star in the affine hull at the named vertex and a star in the direction space at all others. At the anchor of $`\pi`$ such a response, extended by zero, would solve **the entire block**, since all the remaining lists are linear. Oddness requires a nonzero coefficient at every socket and hence a nonzero star at a different tuple vertex per socket. There are more sockets than vertices in any $B$. Thus $`F_-=0`$ throughout $Q$, successful or not.

It remains to arrange local feasibility. This is not automatic for unrestricted table columns. All-zero logical tables leave the marked socket with no permitted tuple. For example a region containing its unit tree and leaves already detects failure. Those vertices lie in a bounded connected set eventually contained in one tested neighborhood.

## Hard columns that survive every test

On a connected socket graph choose any one logical charge of total one. Use coherent logical rows, meaning singleton permissions selected by a common choice of labels on its edges. On the negative side, for each edge independently take a **surjective** table from its $q$ labels to bits. Permit all tuples where the XOR of their incident entries equals the logical charge. These words fail feasibility even if the logical charge is located differently from the physical one. Multiply the parity at every tuple by its coefficient and sum. The left side cancels by matching marginals, while the right side is one by the odd totals.

For any specified socket $w$ there is an assignment of edge bits meeting every parity except at $w$. Toggle that demand, yielding even total, and solve up a spanning tree from its leaves. Choose an address producing each such bit by surjectivity. The resulting coherent row misses the permissions only at $w$. If the number of sockets exceeds $`H\ell`$, take $w$ having no tuple vertex in the current region $B$. Adding the one missing permission makes the image successful while changing no port observed there. Thus all the required columns survive. All positives, including arbitrary upward permission additions to coherent rows, already have $`F_+=1`$.

This differs from a parity example where two complementary lists are the only possible local inputs. Every permission at a socket can be turned on independently on top of a successful row that avoids it. In fact **each permission** can be decisive in (1). Fix that tuple and extend it to a coherent label assignment. Use the first bit as the table at each edge, with logical charge the induced parities toggled only at the given socket. The resulting odd column lies in (1) and lacks that permission. Adding it gives a positive in (1). This also shows that an inverse literal cannot be supplied by an increasing function of the raw ports on this promise.

For monotone size, take the gate rectangles of rows giving one times columns giving zero. At an AND one of the two children rejects the column, at an OR one accepts the row. A live input difference locates a defective socket, with the answer fixed by its tuple position. Constants give empty rectangles. The output cone of a circuit with $g$ binary gates has at most $`2g+1`$ nodes including sources by counting incoming wires. Shared producers remain shared. Therefore the [crossed-column consequence](crossed.md#consequence-used-below) applies at this size, since the surjective columns include every crossed choice. For $T$ induced expanding owners, the socket graph has middle-third edge boundary at least $`\lambda T`$, where

```math
 L=\Delta+1,\qquad
 \lambda=\frac h{3(1+(\Delta+h)/2)}
```

by [cycle rounding](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) using the fixed skeleton degree bound $`\Delta`$ and expansion $h$. The resulting inequality is

```math
 \log_2(2g+1)\gt \lambda T/768-2 .\qquad (3)
```

This proves exponential hardness at a positive fraction of the owners, using independent table choices and all the original logical rows. The surjectivity argument for local feasibility does not restrict the row input to the column's profile.

## Many tests in the one installed cube

For each $`T\ge\lceil\log_2 n\rceil`$ with $`LT\gt H\ell`$ and $`T\le n`$ the packing premise gives at least $`\rho n/T`$ disjoint expanding sets of $T$ owners. Choose any desired number up to that guarantee. On each retain its cycle coordinates and internal links as a logical graph. On every crossing link pin the label to zero by using only tuples with this coordinate zero at **both** ends. Use the single all-zero tuple at exterior sockets. The internal permissions remain independent positive wires. These are substitutions in $Q$. In contrast to reinstalling smaller blocks, they leave **all** original physical cell trees and the one unit anchor unchanged.

Each piece may use as a positive any superset of a coherent logical row and as a negative any surjective-table column with a local singleton charge. At any conjunction of positives, extend the coherent labels by the prescribed zeros across the boundary. At any combination with a negative, marginal agreement would still give odd total at every socket of that negative piece via the *global* marked socket. Its internal parity sum is impossible. This proves both required answers.

For **every** combination of these two types, and a fixed $B$, repair each negative separately by a missing permission at one socket unobserved by $B$ inside that piece. This is possible because each piece has more than $`H\ell`$ sockets. All repairs together leave every port of $B$ unchanged. The crossing coordinates still agree. Thus every such combination is in $Z$. This includes every completion used below. It need not include arbitrary further deletions of a negative.

Take $`r=2^k`$. When $`T=\lfloor\rho n/r\rfloor`$ meets these size conditions, take $r$ pieces. Apply [the shared NOT elimination](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#eliminate-one-shared-not-on-half-the-blocks) as follows. Split the pieces evenly. The first NOT input is monotone. If it can be zero on left positives with the right at top, save that left half. It stays zero for every smaller right setting and the NOT can be replaced by one. Otherwise fix the right half to top. Replace all uses of the first NOT by zero and AND the result with the original producer. It is one on the remaining positives. On negatives the result is correct either because the producer is one or because that guard rejects. Fixed pieces stay positive. Only the specified combinations are needed, including negative completions on whichever half survives. Each step replaces one unary gate by at most one binary gate without copying a producer. Iteration gives a monotone separator of size at most $s$ for one piece. Equation (3) applies.

Finally the single-permission pairs above show that linearly many distinct physical inputs in $Q$ are essential. There are at least $`Ln`$ of them. A connected output cone with $b$ binary gates and any number of unary gates has at most $`b+1`$ distinct sources. Hence $`s=\Omega(P)`$ throughout. When the floor test fails, $`P/r=O(\ell)`$ because $`n=\Theta(P)`$ with all parameters fixed. Otherwise $`T=\Omega(P/r)`$ and (3) applies. Together these prove (2), including all rounding cases.

## What the decision costs include

Restricting raw ports to a permission face costs **zero gates**. The lower comparison starts with the entire physical circuit, including any ranks, local controls and readout it actually computes. The information that a word is in $Z$ is used only for the proof of correctness on the test inputs. The readout for the full promise in the [supervisor reduction](../../reports/2026-12-29-000129-remaining.md#uniform-price-of-the-reduction) needs its own two binary gates after simultaneous replay. That reduction cannot be reversed to infer (2) by simply subtracting the cost of the other network.

For comparison suppose on this direct cube one had binary monotone continuations of size at most $S$ on successive intervals of $w$ physical weights, starting at zero and covering the full range. Only correct labels in (1) on the respective intervals are required. Write $`m=1+\lfloor P/w\rfloor`$. A raw unary weight table costs $`O(P^2)`$ binary gates. In a padded selector tree at each depth OR the conjunctions of each live flag with its upper-half cut. One NOT complements this result to route lower flags. This takes $`O(m)`$ total gates including $`\lceil\log_2 m\rceil`$ NOTs. Gate each answer by its final flag and OR them for at most $`2m`$ further binary gates. The cost bound $`mS+O(P^2+m)`$ counts separate continuations, with any shared part payable once. There is no obligation to compute the two local outputs on the restricted problem. If wanted, both cost $`O(P^{7/2})`$ gates at the earlier width. For any smaller width they can instead use the same selector by repeating the [local clipping calculation](../l3-projected-budget/budget.md#physical-circuit-cost) at that width. The shared gate count stays within the same order for those controls.

In particular an interval construction of polynomial size for growing $w$ could still coexist with (2) while $`w=O(\ell)`$. Conversely (2) forces that upper limit on $w$ at any fixed polynomial price for such a complete interval scheme. It does not force constant width. The comparison concerns these generated images inside the residual promise. A lower bound there transfers by restriction to both full closures. A decision just on these images would not cover the full residual promise.
