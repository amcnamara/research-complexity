# Limits in the two parameters

Let $`s=\lfloor n/2\rfloor`$, $`p=q=s`$ and $`2b+D+2\le s`$. Let $`S(n,b,D)`$ be the minimum number of binary positive gates of a deterministic nonuniform one-output circuit correct on the entire [hidden-block promise](defects.md). A circuit may take arbitrary values off the promise. Constants and input nodes are free. Let $`M(t)`$ be the same cost for deciding bipartite perfect matching (PM) on the entire cube of side $t$, with $`M(0)=0`$.

## Direct lower bounds

The three restrictions below give

```math
S(n,b,D)\ \ge
\max\{n^2-1,\ M(b),\ M(\lfloor\sqrt D\rfloor+1)\}.
```

* For any input edge, locate the complete block away from both its ends and give the exterior a perfect matching containing that edge, with no other exterior edges. Removing the chosen edge changes the answer and keeps excess zero. Thus every input is needed. The connected output cone of $S$ binary gates and at least $`n^2`$ source nodes has at most $2S$ wires and at least $`S+n^2-1`$.
* For $`M(b)`$ use the [exposed submatrix](extension.md#a-lower-comparison-on-the-same-premise). Force $`s-b`$ vertices of each block shore to private leaves, pair off the $`n-2s+b`$ remaining exterior pairs and vary only the edges among the remaining $b$ internal rows and columns. The marked block is connected and has at most $b$ missing neighbors per vertex. The excess stays zero. Its nullity is $`(s-1)^2-b^2+|X|`$ for variable edge set $X$. It is the guarantee across actual internal nullities that makes this projection valid.
* For the last bound take a disjoint complete block and put a variable graph of side $`t=\lfloor\sqrt D\rfloor+1`$ outside. This fits since $`t\le n-s`$. Its nullity is at most $`(t-1)^2\le D`$ by comparison to the complete graph. Fill the rest with disjoint matching edges.

All substitutions use just constants and original variables. For example, applying the published dense matching lower bound of [Cavalar et al., Theorem 1, preprint v2](https://arxiv.org/pdf/2507.16105v2#page=1) to these projections gives $`2^{u^{1/3-o(1)}}`$ at growing $`u=\max(b,\lfloor\sqrt D\rfloor+1)`$. Charging the lower theorem for its input nodes too would cost at most $`u^2+2`$ extra nodes, negligible here. The projections themselves are independent of this theorem.

## Under the program's sparse-host premise

For this comparison only, assume [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107), as quantified in the [host audit](https://github.com/amcnamara/research-complexity/blob/e4cbf6daf035dc1fe02eab1f8f1c13c889b3ba4a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#one-graph-per-side-length). There exist $`\kappa>0`$ and a side threshold such that for every larger side $t$ some fixed subcubic bipartite host requires at least $`2^{\kappa t}`$ monotone nodes to decide PM on all subgraphs. Nodes include sources. Only the deterministic decision premise is needed. No construction of the host, surplus separation or randomized lower bound is needed. This is an external hypothesis here.

Then in the entire parameter range above, as $n$ grows,

```math
\log_2(S(n,b,D)+2)=\Theta\bigl(\log_2(n+1)+b+D\bigr).
```

For the lower bound choose the larger of $b$ and $`\lfloor D/3\rfloor`$ as $t$. In the first case insert the selected host into the exposed internal submatrix, fixing all its nonedges absent. It even suffices to vary the internal nullity over a span of at most $3b$ above $`(s-1)^2-b^2`$. In the second case use the exterior projection with side $t$ in place of the dense variable graph. The host has at most $`3t\le D`$ edges, so every subgraph has allowed excess. Both projections preserve the answer for every subgraph of the one chosen host. These are separate restrictions of the same promise. There is no assumption of additive cost across disjoint instances.

Represent the resulting DAG with one shared input per host edge and two constants, implementable as the empty OR and empty AND. It uses at most $`S+3t+2`$ nodes. The external premise therefore gives $`\log_2(S+2)=\Omega(t)`$ for all sufficiently large $t$. Together with input relevance this gives the stated lower order, including bounded $t$. The [positive construction](defects.md) gives the upper order without the external premise.

In particular the two parameters can simultaneously be logarithmic. Under the stated premise a polynomial bound on the **whole** moving-baseline promise requires $`b+D=O(\log n)`$. The internal projection does not give that necessity when all inputs must have a common prescribed internal nullity.
