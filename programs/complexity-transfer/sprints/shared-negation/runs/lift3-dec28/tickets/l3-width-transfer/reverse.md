# One interior pair defeats sparse reverse positions in many sources

**PRIOR · compare · conditional.** The [earlier restart construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/colors.md#statement) uses a pool of raw coordinates containing all possible reverse exits of a supplied ordinary protocol. It asks for few ones of the negative input in that pool. Even with a choice among many globally correct protocols, one pair in the narrow interval violates that sparsity condition for all of them. The same obstruction applies if each source works only over a sufficiently large constant times logarithmically many consecutive weights containing the interval.

## Which protocols and which interval?

Use exactly the [physical promise and notation](placement.md#the-promise-and-the-charge) at `86b728bfb1d5456ef87f3891cf6f8c67b5645294`. Set $`\ell=\log_2 P`$. In the one fixed all-owner installation $Q$ there are $M$ permission positions among the $P$ raw ports. All other ports are constant, including $D$ ones. Keep $q=2^{32784}$, the ordered host, singleton charge and the residual condition $Z$ with at most $H\ell$ ports in each observed region for fixed $H$. Restrict the two full closures to $`U\cap Q\cap Z`$ and $`V\cap Q\cap Z`$. No error, certificates, signs of missing inputs, or membership bits are allowed. Require the positive and negative parts of a test to work on their full product.

Choose a fixed $`\eta\gt0`$ and an interval satisfying

```math
 D+N+\eta P\le a\le a+W\le D+M-\eta P.
 \qquad (1)
```

The assertion concerns intervals with that much slack, which can require very small $`\eta`$. Write $r=W+1$ for the number of weights. We are interested in $`r\to\infty`$ with $`r=o(\ell)`$.

Use the [all-pairs DAG convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/restart.md#accounting-convention). Alice holds $x$ positive and Bob holds $y$ negative. A protocol has $K$ inner nodes and at each node a deterministic binary communication tree of depth at most $T$. Local work is free. A tree reports inconsistency or names an earlier node or a raw coordinate where the inputs differ. The source is consistent for every required pair. Every move at every node returning a successor or answer must be valid there, including moves outside the actual path. A forward answer belongs to $`x\setminus y`$. A reverse answer belongs to $`y\setminus x`$.

For each protocol let $R$ contain all its possible reverse answers on these tests, with the stated all-pairs convention. Intersect with the $M$ permission positions since pinned positions cannot differ. Allow a different protocol, ordering, positive implementation, pool and domain for each entry. Assume common fixed exponents, say $`K\le P^b`$, $`T\le b\ell`$. The conclusions also hold directly for ordinary polynomial-size De Morgan DAGs with reverse pool given by their negative raw literals. Pushing NOTs to signed leaves by keeping both signs at each binary gate costs at most twice the binary size and up to $P$ input NOTs. A single original NOT can account for many distinct negative literals.

## Statement

Assume the [Lift2 graph premise](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once), [original crossed Index comparison and connected rational degree exclusion](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/crossed.md#consequence-used-below) used at the assigned pin. The following hold for all large orders.

1. If each source works on the whole residual product across weights, each $`|R|=\Omega(P)`$. For a menu of $`\exp(o(P))`$ entries there is **one** required pair at weights $a$ and $a+W$ with $`|(y\setminus x)\cap R|=\Omega(P)`$ for every entry.
2. Suppose instead each source works on the product in some interval containing (1), inside $`[D+N,D+M]`$, of at least $`C_b\ell`$ steps. Here $C_b$ is sufficiently large depending on the source budget and fixed constants. Under the simultaneous packing premise each $`|R|=\Omega(P/\ell)`$. One such pair gives $`|(y\setminus x)\cap R|=\Omega(P/\ell)`$ for every entry of any menu of $`\exp(o(P/\ell))`$ sources.

In both cases a polynomial menu is allowed. Even an omniscient selection of the entry for this pair cannot meet the sufficient price regime of [the colored restart, equation (11)](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/colors.md#statement). With $l$ bounding the number of Bob's original ones in the chosen pool, that regime requires

```math
 r\log_2(1+l/r)=O(\ell).
 \qquad (2)
```

Our pair forces $`\Omega(r\ell)`$ on the left, even counting only the ones missing from Alice. The cited positive proof works from the pool and sparsity conditions on calls and initial negatives. Its converse for a class uses a different function. Here we only rule out those sufficient conditions together with the source guarantees above. No claim is made that each difference is reachable or that all subsets have to be visited.

## Why a wide source needs many possible reverse positions

On any restricted product where no coordinate of $R$ varies, all consistent answers must be forward. A source there gives a positive binary separator of size at most

```math
 G=(K2^T+1)\,2^{T+1}.
 \qquad (3)
```

This is [Krajíček, Definition 2.2 and Theorem 2.3](https://www.karlin.mff.cuni.cz/~krajicek/interpol.pdf#page=8), with the explicit [DAG convention](https://github.com/cslib-community/cslib-frontier/blob/a32c0e1c2628882e570307ebc4d9c00bfe7d4d1a/CslibFrontier/Computability/Communication/DagProtocol.lean#L123-L130) and [gate count](https://github.com/cslib-community/cslib-frontier/blob/a32c0e1c2628882e570307ebc4d9c00bfe7d4d1a/CslibFrontier/Computability/Circuit/DagProtocol.lean#L334-L341). Indeed, compile one local tree for each incoming leaf rectangle and one for the root. Use OR for Alice, AND for Bob and a wire for a forward exit. An inconsistent subrectangle has an empty side and admits a constant. Each naming leaf uses the compiled entry for its rectangle, with fan-out allowed. This gives (3). For a signed DAG simply substitute the constants on the fixed inputs. No reverse literal on a variable input remains.

**All weights.** By [cycle rounding](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) the full logical socket graph has fixed positive edge expansion $g$, which we may decrease to at most three. Delete the sockets touched by $R$. Suppose $`|R|\lt gN/36`$. There remains an induced connected component $B$ of more than $2N/3$ sockets. Otherwise some union of components has size between $N/3$ and $2N/3$, by using one such component or accumulating smaller components. Its boundary would be at most $`3|R|\lt gN/12`$. Also every middle-third cut inside $B$ has edge boundary greater than

```math
 2gN/9-gN/12\gt gN/9,
```

by using its smaller shore in the original graph and subtracting edges to deleted sockets.

Keep only internal edges of $B$ live, forcing label zero on both ends of every crossing edge. At exterior sockets keep just the zero tuple. At each internal socket allow tuples with the prescribed crossing coordinates. Use all coherent rows and the full surjective columns on the internal graph, with total odd logical charge there. The [original row and column proof](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/large.md#hard-columns-that-survive-every-test) needs connectivity, surjectivity on retained edges and enough sockets to put a single defect outside each region. These hold even where some of a socket's edges were removed. In particular the proof works without a packing of the remaining graph. Extend rows by zero. The global odd totals make the negative subsystem inconsistent. For each region add a missing tuple at an unseen socket using the tree repair, which witnesses regional feasibility. The fixed anchor still rules out a small response throughout $Q$. Every coordinate in $R$ is constant on this product.

The monotone gate rectangles of (3) give at most $`2G+1`$ nodes including inputs by the cone count. The [crossed-column consequence](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/crossed.md#consequence-used-below) bounds the middle-third boundary by $`768\lceil\log_2(2(2G+1))\rceil=O_b(\ell)`$, a contradiction. This proves $`|R|\ge gN/36`$.

**A wider supplied interval.** Choose $`t=\lceil c_b\ell\rceil`$ owners per piece large enough for the [single-piece gate bound](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/large.md#hard-columns-that-survive-every-test) to exceed (3), and for $`Lt\gt H\ell`$ and the packing threshold. Take $C_b$ large enough that $`Lq^3 t\le C_b\ell`$. The [placement](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/intervals.md#place-a-test-at-an-arbitrary-starting-weight) fits each of $`\Omega(n/t)`$ disjoint pieces **separately** into the supplied interval. The exterior constants may vary between these restrictions. If even one piece has no coordinate of $R$ among its variable permissions, (3) again contradicts that piece's bound. The variable sets are disjoint. This proves the second pool estimate without assuming totality or correctness at untested weights.

## Put a single pair in the narrow interval

This step needs no lifting or packing. It uses the fixed installation and the local nature of the regions. In fact suppose the raw pools have minimum size $m$ with $`m/\ell\to\infty`$ and their number is $`\exp(o(m))`$.

**Reserve a failed test with room for arbitrary additions elsewhere.** Choose a tree on $`s=\lfloor H\ell\rfloor+1`$ connected sockets, using any spanning tree of the logical graph. Give one of these sockets charge one, all others zero. These are logical demands for the parity certificate. The single physical charge remains at the first core vertex. On tree edges use the first bit of the original label as table. On every other edge use the constant zero table. Take the column permitting exactly the incident tuples of the demanded parity. It permits everything outside the tree. Every subset fails the odd marginal test, since summing the local equations with the selected coefficients would cancel both endpoint contributions to each edge but give total one.

Include all the column permissions on the tree and at least the zero tuple elsewhere. This costs at most $`N+(q^3-1)s`$ permissions. Every such subset of the column is in $Z$. Indeed for each region choose a tree socket $w$ whose permission positions are unseen. Toggle the demand there, solve the resulting even parity pattern on the tree by peeling leaves, and realize the edge bits by labels, zero off the tree. The coherent row needs just one missing tuple at $w$. Adding it leaves the whole region unchanged and gives a positive word. This argument uses surjectivity only on the tree. It does not assert hardness on these columns. The absence of a regional response is again the all-owner anchor argument.

**Mark many differences.** Independently draw a uniform label on each logical edge for a coherent row. Independently mark exterior permission positions with probability $`p=\eta/8`$, then discard any marks on that row. With probability at least $3/4$ the mark count is at most $`\eta P/2`$, by the first moment and $M\le P$.

For each pool $R$ at most $`s q^3=o(m)`$ positions lie on the tree. Choose one position per represented exterior socket and greedily retain nonadjacent sockets. At least $`|R|/(8q^3)`$ positions remain, since the maximum degree is three. At these positions mark survival is independent, as the incident edge sets are disjoint. At socket $u$ the probability is $`p(1-1/m_u)\ge p/2`$. The probability of fewer than $`p|R|/(32q^3)`$ surviving marks is at most $`\exp(-p|R|/(128q^3))`$ by the independent lower tail bound. For example, if the sum is $S$ with mean $\mu$, then $`\mathbb E[2^{-S}]\le e^{-\mu/2}`$ and $`\Pr[S\le\mu/2]\le e^{-\mu/8}`$. Sum the failure bounds over the menu. For all large orders there is one good row and mark set satisfying the count limit and every lower bound.

Pad the row arbitrarily to $a-D$ permissions while avoiding all surviving marks. For Bob start with the reserved test, include all marks and pad inside the column to $a+W-D$ permissions. Both choices exist by (1) since $`q^3s=o(P)`$ and the column omits at most $q^3s$ positions. On applying the same physical map, $x$ is positive and $y$ negative in $`Q\cap Z`$, with all marks in $`y\setminus x`$. This proves the simultaneous claims.

## What remains available

The argument still allows a protocol designed for just the narrow interval, a method processing dense reverse positions without requiring (2), or a computation using different internal predicates. A lower bound on the number of possible negative raw literals after redesign also does not count physical internal NOTs. In the global-source case the pool argument is related to [negative-support restrictions for HALF-CLIQUE](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md). The simultaneous interior pair uses a different graph, a different promise and the same physical pins throughout.

## Checks

[Reverse.lean](Reverse.lean) verifies disjoint hitting given the absence of an all-forward source on each restricted domain, finite simultaneous avoidance given the cardinality estimates, and preservation of all pool counts under padding. Each theorem prints only `propext`, `Classical.choice` and `Quot.sound`. The gate conversion, graph restrictions, external lower premises and probabilistic estimates are hand arguments.

[pool.py](pool.py) uses 32 sockets on a cycle, two labels and a five-socket path. It checks cancellation failure by odd-subset enumeration and each single-socket repair, covering every proper set of observed tree sockets. For 1,152 pools fixed before generating the pair, one pair at permission weights 64 and 67 had at least five surviving marks and at least twelve reverse differences in every pool. These pools test the simultaneous construction only. They are not asserted to arise from protocols. For the signed-call control in the comparison, the script also tests all inexact rail settings on four, eight and ten bits and 2,952 incident pairs.

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-width-transfer
python3 -B "$ticket/pool.py"
(cd lean && ~/.elan/bin/lean --trust=0 -j 2 -DwarningAsError=true "../$ticket/Reverse.lean")
```
