# One network for all compatible choices of regions

**Stronger upper test.** Use the [fixed model](price.md), [affine preprocessing](affine.md) and [family of regions](nets.md). Let $`\mathcal S`$ be that family with $`\eta=1/40`$ and fix the optional parity list of at most $`P^5`$ checks. Use $x=A(y)$ as the only word entering the ranks. There will be one common monotone DAG, with the exact answer needed only at the word's own rank. The estimates below hold for every sufficiently large $P=16v$.

For a region $S$ let $`E^+(S)`$ consist of all edges incident to it, including edges leaving it. A state $(I,a)$ consists of a set $I$ of at most $`b=\lfloor c\ell\rfloor`$ edges inside some $`E^+(S)`$ and an assignment $a$ of bits on $I$. Include the empty state. The positive constant $c$ is chosen sufficiently small below.

## What one decision enforces

For each region $S$ and each prescription $z$ on a subset $D$ of at most $3b$ edges of $`E^+(S)`$, form the local predicate $`f_{S,D,z}`$. It asks whether there is a common address on $`E^+(S)`$ agreeing with $z$ on $D$ and satisfying the affine hulls of the current lists $x$ at all vertices of $S$. It depends only on $`16|S|`$ bits. An empty hull fails. Adding ports preserves truth. The affine hulls here make the local predicate increasing on its full cube, even though the actual $x$ is already affine at each star.

Begin with every state alive. At a round, retain a previously live state $`(I_0,a_0)`$ if for **each** region $S$ and **each** ordered pair of allowed edge sets $`I_1,I_2`$ the following choice exists. Choose live assignments $`a_1,a_2`$ on those sets from the preceding round. The three assignments must agree wherever they overlap. Their union, restricted to

```math
D=E^+(S)\cap(I_0\cup I_1\cup I_2),
```

must be a prescription for which $`f_{S,D,z}`$ holds. Empty edge sets may be used, and none of the three sets needs to be entirely incident to $S$. Membership in the fixed catalogue and compatibility of bit strings are wiring choices. The round uses only AND and OR on the supplied local answers and the old state bits. Stop after the number of states in rounds. Accept exactly when the empty state is still live.

Every global affine solution keeps its own restrictions alive by induction, so acceptance includes $U$. Rejection implies $`y\in V`$. The accepted set is increasing. For rejection from the negative side the following **sufficient test** is useful.

* Take an arbitrary finite rooted binary tree with one region per node and one allowed edge set per tree edge. A node may have fewer than two children. Each region uses a local assignment to its incident edges satisfying its affine lists. A tree edge carries a single assignment on its set. At each node all assignments there, including the incoming one, must agree wherever they refer to the same edge.
* If no such assignments exist, the circuit rejects. Otherwise stated, survival of the empty state at the fixed point lets one move down any such tree, selecting children from the fixed point together with a compatible local solution. For missing children use the empty set. No bound on this particular tree's size is needed. Conversely, induction on the round number shows a deleted state has a finite failed test with its incoming assignment prescribed. To use this last assertion, take a failing choice of region and child sets, and below each child put all the failed tests for its deleted assignments, joined as described below.

Here is the detail for joining. A child subtree can have several possible incoming assignments. To require that they pass several tests simultaneously, keep its incoming edge set on the two outgoing edges of a new node. Agreement forces both copies to carry the same incoming string. Any region can be used for this new node. Its additional local constraint cannot repair a failure. Joining a finite list in this way excludes all the indicated assignments. If none was deleted, simply omit that child's further tests, using any one region as a leaf. For a deleted root state there is a first deletion round at which the two child sets have no compatible pair after the local test. Joining the earlier exclusions gives the claimed finite certificate. In particular the empty state fails exactly when one such finite tree is inconsistent.

This scope includes every single-region obstruction. More generally, let an odd witness component of $x$ have its vertices allocated to nodes of such a tree, each vertex in the region at its chosen node. Require that every slope-one edge of the component with endpoints allocated to different nodes be present in **every** interface on the path between those nodes. Any compatible assignment would then give common values on all required edges. Summing the witness equations contradicts oddness. This permits arbitrary total order of the component and completely unannounced placements. For instance regions joined in a long chain can carry successive small cut sets. Neither an allocation nor the component is required by the circuit.

## Cost before and after selecting the rank

Let $`H\ell`$ bound both $`16|S|`$ and $`|E^+(S)|`$ throughout for fixed $H$. With $c$ sufficiently small, the number of prescriptions for one region is bounded by

```math
\sum_{i=0}^{3b}\binom{\lceil H\ell\rceil}{i}2^i\le P^{1/40}.
```

Indeed choose $`3c\lt H/2`$ and $`3c\log_2(2eH/(3c))\lt1/40`$, using the binomial sum bound with slack. This also bounds the number of states charged to one region and the number of subsets of its ports of size at most $b$. Thus the total number of local tests and the number of states are each at most $`M=\lceil P^{1+1/20}\rceil`$ eventually.

Each local predicate has an ordinary circuit of size $`O((1+H\ell)^3)`$ including NOTs. Use constant tables per star for the coefficients and validity of each possible equation, and add the prescribed single-variable equations. There are linearly many equations and variables in the regional size bound. Eliminating one column by selecting the first available pivot by prefix ORs, broadcasting its row and updating the other rows takes quadratic size per column, with constants for the binary field operations. One can mark used rows and keep them out of later pivot searches, checking unused rows for a contradiction at the end. This is the [regional affine calculation](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#local-boolean-functions) with additional fixed equations.

Rank the entire preprocessed word by

```math
r=\lfloor |x|/b\rfloor,\qquad m=1+\lfloor P/b\rfloor .
```

One quadratic unary threshold table suffices for the cuts. For each local test $f$ on ports $S'$ compute unary bits of $`|x_{S'}|+b f(x_{S'})`$ by [the clipped construction with shared restrictions](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#the-shift-by-a-whole-interval). Each cut is the test on a window of width $b$ and is constant below and above it. The local cost is $`O((1+H\ell+b)^4 P^{1/40})`$ binary monotone gates, since the recursion on cleared sets uses at most the counted subsets per cut. All complemented inputs in the ordinary version are handled by that recursion. No actual NOT is spent here.

Append each outside port once to that test's unary list. A quadratic threshold table on the resulting $P+b$ wires gives **all** thresholds $jb+b$ for $`0\le j\lt m`$. At $j=r$ the threshold returns exactly $f$, since $`rb\le |x|\lt rb+b`$. This accounts for arbitrary overlap, with at most $`O(M(P+b)^2)`$ gates beyond the local construction. Multiple local tests on one region and conflicting choices of prescriptions use the same rank.

For each rank spend at most $`O(M^4)`$ gates per round. A term is indexed by one region and three states, requiring two old state bits and the indicated precomputed local bit. OR terms by the prescribed pair of child sets and the parent state, then AND the requirements for that parent with its previous value. Empty choices use constants. The term count and the number of requirements are both at most $`M^4`$. With at most $M$ rounds and $m$ ranks this is

```math
O(mM^5)=O(P^{25/4}).
```

These are monotone decisions even off their respective ranks. At the correct rank they use the true local values at every round. The entire joint price, including the single preprocessing and all cuts, is $`O(P^7)`$, hence $`o(P^8)`$. If an ordinary separator is wanted the [balanced selector](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#select-one-decision) adds at most $6(m-1)$ physical gates with $`\lceil\log_2 m\rceil`$ or fewer NOTs, including the unary gates in that count. No test of a negation setting, placement, swap, state or right side is supplied for free.

## Consequence

Write $W$ for the set rejected by this procedure. By [the projection argument](affine.md#why-a-whole-part-is-sufficient) and [the coverage estimate](nets.md#coverage-of-the-given-pieces), the set includes all original translated negatives, even with the placement and tree choices described there, and $`W\subseteq V`$. For every $`Z\subseteq Y\subseteq W`$ the [pinned lower comparison](price.md#at-the-literal-cap) and this upper give

```math
K_8(P;U,Y)=\ell-\log_2\ell+O(1),\qquad
\min\{m:J_m(U,Y)\le P^8\}=\Theta(P/\ell).
```

If $Y$ includes the two opposite tree labelings, the additive lower in (1) of [the price proof](price.md#joint-conclusion) also applies. The linear **upper** difference there concerns the translated test and its direct decoding enlargement. The region network here has the stated polynomial cost. [The missed words](limit.md) distinguish this larger test from the two full closures.
