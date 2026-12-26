# The acyclic upper bound fails on LIFT's original relation

**Claim.** Let $`S_p`$ be exactly the [LIFT relation](../ge-lift/endpoints.md) at `f7ab8a78912dbadd3921825716f27799f513d98a`. On the complete bipartite graph with $p-1$ left and $2p-1$ right vertices, take one bit per edge and one prefix bit per incidence, with arbitrary fixed local orders. At each site encode the first prefix as the first bit, every further prefix as the OR of the previous prefix and next bit, forbid both inputs to that OR from being one, and require the final prefix to be one. Use [Braulov, Filmus and Smal, v1, (P1)–(P4)](https://arxiv.org/pdf/2612.37676v1#page=7). Each bit uses full Index on $64p$ addresses. Alice has the addresses and Bob the tables. Return the name of any failed clause with no extra information.

For every sufficiently large odd prime $p$ and **every** such choice of orders,
```math
\mathrm{PLS}^{cc}(S_p)\ge p^{\Omega(1)},
\qquad \mathrm{SoML}^{cc}(S_p)\ge p^{\Omega(1)} .
```
The first bound suffices for both by [the reverse direction](intersection.md). Thus even redesigning the entire protocol cannot add the DAG requirement cheaply here. This goes beyond observing cycles in a particular PPADS protocol. The [review](../../results/ge-check-four.json) at `66a32924df7e1305117473a3d6ec8a463bdbb74e` concerns the original PPA, PPADS and PPAD bounds. It does not cover either new inequality.

## The input scale of the lifting theorem

Use [Garg, Göös, Kamath and Sokolov (GGKS), Theory of Computing 2020, §2 and Theorem 3.1](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=5). For a Boolean relation $R$ on $N$ bits, let $w(R)$ be minimum conjunction-DAG width. The root accepts everything, each internal accepting set is covered by its two children, and each leaf has a fixed answer valid throughout its accepting set. The same model with rectangles on two-party inputs charges the number of nodes. For a sufficiently large absolute integer $C$ and $`m=N^C`$, their theorem gives
```math
\mathrm{rect\text{-}DAG}(R\circ\mathrm{Ind}_m^N)=N^{\Theta(w(R))}.
```
This published lifting theorem is an external premise. See also [GKRS, Theorem 6, first line](https://doi.org/10.4230/LIPIcs.ITCS.2019.38). Applying the theorem with $N=3(p-1)(2p-1)$ would not justify the desired alphabet $64p$.

A PLS protocol on $V$ vertices with local public cost $c$ gives a rectangle-DAG with $`O(|V|2^{2c})`$ nodes. Start by running any fixed vertex's protocol. For each vertex and local leaf, its transcript rectangle fixes a candidate successor and the current level. Within that rectangle run the proposed successor's protocol. Each resulting rectangle either certifies a sink and its fixed output, or points to the successor's corresponding transcript rectangle, which contains it. Acyclicity follows from strict decrease of the recorded levels across these links. Use the individual binary protocol nodes for the covers and duplicate a child when only one is needed. This construction needs no common a priori topological order of the PLS graphs on different inputs. Consequently the lower bound we need is on the logarithm of rectangle-DAG size.

## Two small simultaneous test graphs

Take a large integer $s$. Use two bipartite graphs with left side $s$ and right sides $3s$ and $3s+1$ respectively. In each graph require maximum degree at most 32 and the following property on **both** sides. Every set of size $`j\le r=\lfloor\sqrt{s}\rfloor`$ has at least $2j$ neighbors.

Such simple graphs exist. On the left give each vertex three copies, with one additional copy of one vertex in the larger graph. Draw eight independent uniform bijections from the right to the left copies. Identify copies and erase repeated edges. For a fixed set of $j$ right vertices and $2j$ candidate left neighbors, in one bijection the probability that all images land there is at most $`(8j/s)^j`$, by sampling without replacement. In reverse, at least $3j$ copies would have to come from just $2j$ right vertices, which is impossible. Summing over both sizes and directions bounds failure for large $s$ by
```math
4\sum_{j=1}^r(4s)^{3j}(8j/s)^{8j}=o(1).
```
Indeed the base after factoring out exponent $j$ is $O(1/s)$. Fix the graphs once. This existence step uses no coins during a protocol.

Let $R$ on their $`N=\Theta(s)`$ independent edge bits ask for **one vertex of either graph** whose selected degree is different from one. Both graphs are unbalanced. We show $`w(R)\gt r/2`$.

Use only matchings as background assignments in the width argument. For a conjunction $T$ define $`\mu(T)`$ as the minimum cardinality of a vertex set that no matching satisfying $T$ can cover. This means zero if $T$ has no consistent matching. The minimum exists because a matching covering all vertices is impossible. The root measure exceeds $r$ by expansion and Hall's theorem on each side of the disjoint union. Indeed simultaneous coverage is possible whenever the desired vertices on each side can separately be saturated. To combine two such matchings, retain common edges, then on each alternating component pick a color covering the required endpoints. On an even-length path both endpoints are on the same side and one can use that side's matching. On an odd-length path the two terminal edges have the same color. Interior vertices are covered either way. This works also after deleting vertices and edges.

A leaf has measure at most one, since any matching covering its reported vertex makes that answer invalid. A parent's measure is at most the sum of the children's measures by taking the union of their witness sets. Descend to a node of measure $`r/2\lt\mu(T)\le r`$ by following a child above $r$ as long as one exists and then taking a child above $r/2$.

Fix a minimum witnessing set $S$ there. Positive literals force a matching, as otherwise the measure is zero. Remove its endpoints and the edges forbidden by negative literals. The remaining required vertices of $S$ cannot all be covered. By the combination argument and Hall's theorem, some subset $U$ of them on one side has fewer than $`|U|`$ remaining neighbors. It is a witness on its own, since all matching assignments must respect the forced edges and forbidden edges. Thus $`|U|=\mu(T)`$. Originally it had at least $`2|U|`$ neighbors. Each positive literal deletes at most one neighbor on the opposite side, and each negative literal destroys at most one. Hence $T$ has width greater than $`|U|`$. This proves the width bound directly for the coarse vertex answers.

## A local embedding for every incidence order

Set $`s=\lfloor p^{1/(64C)}\rfloor`$, where $C$ is the fixed lifting exponent. Write
```math
q=\left\lfloor\frac p{2s}\right\rfloor,\qquad b=p-2sq,\qquad a=q-b .
```
For large $p$ these are nonnegative as $`p\ge4s^2`$. Use $a$ disjoint copies of the first graph and $b$ of the second. Their combined right excess is $2sa+(2s+1)b=p$. The left count is $`sq\le p/2`$. Fill the remaining $p-1-sq$ left positions with independent fixed pairs, consuming exactly the remaining right positions. Edge variables in **every** copy of a given graph read the same smaller source assignment.

This is a reduction **from** the small relation lifted by $`m=N^C`$ **to** the given large relation lifted by $64p$. Encode copied edges as specified, pair edges as one, and every other edge as zero. For each large prefix use the actual OR of its incident initial segment in the given order. Every such bit is constant or a function of at most 32 small bits, even if the nonconstant incidences are scattered arbitrarily far apart. Alice encodes their tuple of small addresses in one large address. Bob fills the corresponding entries by applying the function to the table values at that tuple. No communication is needed, since
```math
m^{32}=N^{32C}=O(\sqrt p)\le64p
```
eventually. The maps can repeat coordinates and correlate addresses. The original protocol has to handle every resulting input.

All prefix equations hold. A failed exclusion implies at least two selected edges at the corresponding vertex. A failed final clause implies none. No filler can fail. Therefore **every** possible output maps by a fixed label change to a valid answer of $R$. Give impossible labels any default image. In particular no transcript or address has to be attached to a label.

A cheap large PLS protocol would thus give a small rectangle-DAG on the lifted $R$. GGKS instead forces cost $`\Omega(\sqrt s\log N)=p^{\Omega(1)}`$. The reduction need not find the good graphs uniformly. A protocol that works on the full large product domain restricts to each of these fixed images. The communication conclusion uses the theorem only at its stated large alphabet on the smaller relation.

## Checks

Run `python3 -B blocks.py` from this directory. [The checks](blocks.py) enumerate 7,143 matchings of a small graph with the two-sided expansion property through size three. Among 1,801 conjunctions of width through two there are 63 with positive obstruction size at most three. Every such obstruction fits inside the width bound. The script checks the decomposition arithmetic for $`1\le s\le39`$ in a range beginning at $`4s^2`$, then reuses two small graphs two and three times at $p=13$ to test both types of failures and the fixed filler pairs. It checks 4,681 combinations of addresses and tables for binary Index through four inputs. This is finite coverage. The width, existence, reduction and asymptotic bounds above are hand proofs.
