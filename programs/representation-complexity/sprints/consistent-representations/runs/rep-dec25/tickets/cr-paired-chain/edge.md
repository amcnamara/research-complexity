# Why using formal transition entries changes the question

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

The cut argument for optional switches uses a stronger outer model, with a pair per transition instead of a pair per state. In that model there is a conditional superpolynomial **output** lower bound already at two states, even under a final norm condition and arbitrary coefficient vectors. The same argument gives a conditional separation on the **same Boolean input** between amplitudes under the older layer-degree cap and unrestricted compatible amplitudes. The only external hypothesis is the Euclidean prices premise of [the prefix test](profile.md#quantitative-implication-under-euclidean-prices) at `4948551ca0b389828869b660a573cf6a57ca6baa`.

## Four entries per matrix

Take the complete two-state chain with $s$ internal state positions, fixed zero endpoints and $`s+1`$ transition layers. For each possible transition $e$ in its layer use independent real inputs $`u_e,v_e`$. Consider

```math
F=\sum_{\text{paths }p}\prod_{e\in p}(u_e^2+v_e^2) .
```

Require an exact sum of $m$ real squares of multilinear forms, each homogeneous linear in each layer. Take $`v_e=0`$. A monomial choosing one transition per layer has a unit vector coefficient if the choices join consistently, by turning on those transitions alone. For inconsistent choices the vector coefficient must vanish, by the same test and real positivity. Thus the amplitude vector has the form $`\sum_p U_p\prod_{e\in p}u_e`$.

Take two distinct paths $p,r$. In the squared vector, group pairs that use the same unordered pair of edges in every layer, with a doubled edge where the paths agree. The mixed coefficient must vanish. The only ordered path pairs in this class are obtained by **independently exchanging the paths on each maximal disagreement interval of internal states**. At any position with different states, the incoming edge fixes which of the two states the first path took. It must then take the outgoing edge with that very starting state. This forces the order through the interval. At a common state the order may be chosen anew. Thus the unordered transitions preserve the orientations within a run.

Choose $t$ disjoint intervals of $`q-1`$ internal positions, separated by at least one fixed site, whenever $`tq-1\le s`$. Use prefixes of ones of lengths zero through $`q-1`$ in each interval, zeros elsewhere. Write $`p(\alpha)`$ for these paths, indexed by the $t$ lengths. A pair of prefixes differs on one run if it differs at all. The path swaps just proved therefore give **all and only** the orders for each mixed monomial of the prefix product. With fresh variables $y$,

```math
\left\lVert\sum_{\alpha} U_{p(\alpha)}\prod_{i=1}^t y_{i,\alpha_i}\right\rVert^2
=\prod_{i=1}^t\sum_{j=0}^{q-1} y_{ij}^2 . \qquad (1)
```

This reduction is unconditional. Even one interval gives at least $`s+1`$ outputs. Under the price premise, choose $`t=\lfloor\sqrt{\log_2 s}\rfloor`$ and $`q=\lfloor\sqrt s\rfloor`$ for large $s$. Equation (5) of the pinned test, with $`B=0`$, gives

```math
m\ge 2^{\Omega((\log s)^{5/4})}.
```

No target tree or amplitude circuit assumptions enter. One can use [Sra v1, Corollary 3.3](https://hexagonmath.org/pdf/2611.01066v1#page=6) for squares directly. The proof needs no conclusion about the existence of real upper formulas from complex ones.

In the **assigned** state-input chain all words are legal and a pair of differing states at consecutive sites reveals no edge variable. The two possible matchings of their endpoints have to be combined with unequal weights. The example at the end of [profile.md](profile.md#a-valid-matrix-of-coefficients-where-the-extra-cancellation-fails) gives a correct full-rank identity for which the exchange sum on a single interval is nonzero. Thus even an unrestricted proof for the formal transition model would leave the assigned state model undecided.

## Private flags with extra degree

Keep the same paths, with $K$ private Boolean flags for each possible transition. Let $F$ count paths having every required flag. In each amplitude impose degree at most $`K+b`$ per transition layer in the unique multilinear representative, with $`b\ge0`$ integral and $`2b\lt K`$. Use [the grid argument](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md#from-boolean-inputs-to-orthogonality) at `c2bc923ad874277db32fc9a3329ed97e755e965a`, now on **every** allowed subgraph.

Every remaining monomial of the amplitude vector contains a path by Boolean inversion on supports with no complete path. It contains only one since otherwise it contains two full edges in some layer. Hence

```math
g(x)=\sum_p x_{P_p} u_p(x)
```

where $`P_p`$ comprises the required flags and the vector $`u_p`$ has degree at most $b$ per layer. Fix any allowed edge set $A$. Set all its flags to one and then turn on at most $`2b`$ further flags per layer. This activates no additional edge. The exact identity therefore gives

```math
\left\lVert\sum_{p\subseteq A}u_p(x)\right\rVert^2
=\#\{p:p\subseteq A\}
```

on that grid. With the base flags fixed, the multilinear representative on the left has degree at most $`2b`$ per layer. The grid contains every subset of each possible monomial support, so inversion determines it everywhere. In particular the equality holds with each $`u_p`$ replaced by $`U_p=u_p(\mathbf1)`$, the **same vectors for all** $A$.

Expand in indicators of edge subsets. On the left the coefficient at a set $C$ is the sum of $`\langle U_p,U_r\rangle`$ over ordered pairs with union $C$. On the right it is one for a single path and zero otherwise, by inversion on $A$. A union of two paths determines the unordered transition pair at each layer, since layers with just one edge must use it twice. Consequently the entire preceding proof of (1) applies. The earlier interval calculation tested two paths with one disagreement run. Here the disconnected comparisons are retained, allowing the reduction at fixed width two.

For $K$ polynomial in $s$, the conditional superpolynomial output lower bound for these amplitudes holds in the visible size as well. **Without the cap**, the very same Boolean counter has a polynomial compatible representation. Inside an edge group compute the conjunction by deterministic two-state gates. Within each transition layer combine its at most four edge bits into one of at most sixteen patterns. Send that pattern to a tensor implementing the indicated zero-one transition, with two binary state bonds and the pattern bond. Connect the layers in order, absorb the fixed endpoint labels and suppress or root the path as needed. The resulting Boolean tree has constant bond, linear size and zero or one entries. The [reviewed tree theorem](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9` gives the polynomial total bound including self-products. This uses all input patterns, complementing [the sparse tests](../cr-obstruct/slots.md) at `e31b68e74b68e9969b0e4e8750cfa84fbad0aaf8`. In particular a formal obstruction would not by itself exclude inexpensive Boolean redesign.

## Checks

[Python](edge.py) exhausts path pairs through seven internal positions, grouping 6,527 distinct unions. It compares all 199 prefix classes in four tests and checks the local interpolation formula on 155 monomials for $`K=3`$ and $`b=1`$. [Lean](Edge.lean) proves the local order constraint and one inversion step by proper subsets. The two axiom reports at trust zero use a subset of `propext`, `Classical.choice` and `Quot.sound`. The reduction, degree-cap extension and cost comparison are hand proofs. Independent review, the external theorem and priority are separate.

```sh
python3 -B "$T/edge.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Edge.lean")
node graph/github_math.cjs "$T/edge.md"
```
