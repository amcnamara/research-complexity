# Which lengths already have pure native lists?

Use **all** vertex orbits of native HC on $v$ vertices with $`n=\binom v2`$ and $`k=\lceil v/2\rceil`$. Give the adversary $K$ yes-to-no links and $K-1$ no-to-yes links in alternation. The results below work against arbitrary positive DAGs in [the common model](support.md#model), hence also invariant ones.

**Single-orbit construction.** Under the exponential matching input below, every fixed schedule $`K=o(v/\log v)`$ has single-orbit lists with gaps below **every** requested inverse polynomial at **every** polynomial price eventually. The lists themselves can be fixed independently of both exponents. Even without this input, the [clique promise](#an-elementary-pure-alternative) gives $`K=\Omega(v/(\log v)^{16})`$ for a specific growing schedule and all smaller capacities.

**Mixed construction.** With the sparse form of the matching input, the [published star packing](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md#one-finite-restriction) gives mixed lists for $`K=o(n/\log n)`$. Those lists can also be placed in the [restricted domain](labels.md) at logarithmic additional vertex cost. Each individual orbit pair on their forward links then has gap one at a fixed polynomial price. A pure list at the same order and length would have to use other orbits. The two ranges above are lower bounds on achievable lengths. Their difference is **not a separation** for unrestricted native HC.

## External input and accounting

Use the December 25 Cslib Frontier revision [377e003c, LowerBound.lean, lines 81–end](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81) and [size conventions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L51). The input `degreeThree_lower_bound` asserts the existence of one sequence of simple bipartite graphs on two shores of size $h$ with maximum degree three. For some $`\kappa\gt0`$ and all sufficiently large $h$, every monotone circuit on the $`h^2`$ pairs deciding perfect matching on all subgraphs of that host has size at least $`2^{\kappa h}`$ including inputs, with unrestricted AND and OR fan-in. The complete-board consequence `matching_lower_bound` suffices for the pure construction. Here use $`2^{\gamma h}`$ with fixed $`0\lt\gamma\lt\kappa`$ as a strict lower bound on binary gates eventually. The added $`h^2+2`$ input and constant nodes fit in the difference. For a sparse flag circuit simply use the host-edge inputs of the full board and ignore the other pairs.

This is an external public Lean result. The [source audit](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [prior local build](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) cover the pin via the native transfer. I inspected the declarations and use the result as a named input. I did not rebuild that library. The projection and the following price deductions only require the stated matching bounds.

## A balanced pair of orbits from matching

On two shores of $r=2h-1$ vertices each, make both shores complete. Use the following two types of cross edges.

* On the yes side take a complete rectangle of $h$ rows and $h$ columns and no other cross edges. There is a clique of size $2h=r+1$.
* On the no side take every cross edge except a permutation matrix. A clique uses at most one endpoint from each missing pair, so has size at most $r$.

Each side is a **single orbit** even under separate permutations of the two shores. Every positive circuit separating the two sides on these cross bits costs at least the positive complexity of perfect matching on a complete $h$-by-$h$ board.

To prove this, dualize a separator by interchanging AND with OR and interchanging constants. By gate induction the result on $X$ is one minus the old output on its bitwise complement. This does not supply any complemented wires. The new circuit accepts every permutation matrix and rejects every matrix zero on some $h$-by-$h$ rectangle, by monotonicity. Pad an arbitrary $h$-by-$h$ input by a dummy diagonal of $h-1$ new rows and columns with no other ones outside the input. Every positive extends to contain a permutation. A negative has, by [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26), an empty rectangle on $j$ rows and $h+1-j$ columns. Add $h-j$ dummy rows and the remaining $j-1$ dummy columns to these two sets. No diagonal pair is in the rectangle, now exactly $h$ by $h$. This proves the reduction at identical price.

Compare the [common padding argument](https://github.com/amcnamara/research-complexity/blob/45516fa9c84f4e1cdc232f84d291285626635d17/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/consequences.md) and [the fixed small Hall test](https://github.com/amcnamara/research-complexity/blob/d1ae95be1ed52c1b2bf6e65074d02aad3f4795bc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md). Splitting the dummy indices between the two shores makes **every** failed Hall size give the same balanced rectangle type. In [the earlier completion face](https://github.com/amcnamara/research-complexity/blob/9bf7aa72ad149c7c3212bf6cc30c88fe2cf27a01/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/extreme.md#native-hc), a dual matching question occurs inside a constant-no region. Here the two types give opposite native answers.

## Preserving the whole path

Take

```math
 h=\left\lfloor\frac{v}{8K}\right\rfloor,\qquad r=2h-1 .
\qquad (15)
```

For $`h\ge2`$ take $K$ separate two-shore blocks, with no edges between blocks. Put in $k-2h$ mutually adjacent fillers joined to all blocks and add isolates. This fits since $`2rK\le v/2`$. The threshold is reached exactly when one block has a $2h$-clique. Block types are the two just described or the initial type with no cross edges.

In round $i$, take the previous $i-1$ blocks of no type, block $i$ of yes type and the remaining blocks initial. This is the yes graph. Change only block $i$ to no type for the no graph. Use the **uniform vertex orbit** of each of these graphs as a law. The no graph and the next yes graph have representatives in inclusion order by filling one empty cross board. Applying the same random vertex permutation gives the required increasing coupling. The intermediate no law is exactly the one already used in its own round.

If a forward gap were at least $`\delta`$ at price $s$, [orbit amplification](support.md#from-one-bad-pair-to-a-cut-of-the-relation) would separate all labellings at positive price $`Ls+2L^2`$, $`L=\lceil8(2n+1)/\delta^2\rceil`$. Fix the other blocks and all constants. Independent permutations within the active two shores alone give every instance of both types. Thus

```math
 Ls+2L^2\le 2^{\gamma h}
 \quad\Longrightarrow\quad
 \text{each forward gap is below }\delta .
\qquad (16)
```

This holds for sufficiently large $h$. If $`K=o(v/\log v)`$, then $`h/\log v\to\infty`$ and the displayed premise holds eventually at every fixed polynomial price and inverse polynomial gap. At a **given** price and gap exponent one can take even a sufficiently small constant times $v/\log v$ for $K$, with the constant depending on those exponents.

## Mixed lists at the edge count scale

Use instead

```math
 h=\min\left(\left\lfloor v/12\right\rfloor,
             \left\lfloor v^2/(192K)\right\rfloor\right).
\qquad (17)
```

The [star projection](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) and [independent check](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md#finite-projection) give $`\lfloor v/4\rfloor\lfloor v/(12h)\rfloor\ge v^2/(192h)\ge K`$ independent matching copies. To recall the cost, an independent selector set of size $`\lfloor v/4\rfloor`$ faces $`\lfloor v/(12h)\rfloor`$ panels with at most $3h$ leaves each. A leaf represents an allowed host edge. Leaves in a panel are adjacent exactly for disjoint host edges. There are no edges across panels. Each variable is an edge from its selector to its leaf. Add $k-h-1$ joined fillers and isolates. A clique must have one selector and $h$ leaves of one panel, giving exactly the OR of the selected matching instances.

For $`K=o(n/\log n)`$ we again have $`h/\log v\to\infty`$. Apply [the one-link minimax bound and independent rounds](control.md#concrete-hard-lists-using-just-the-clique-promise) to the sparse bit on at most $3h$ flags. This gives all mixed gaps below $`\delta`$ at price $s$ whenever $`Ls+2L^2\le2^{\gamma h}`$, now with $`L=\lceil8(6h+1)/\delta^2\rceil`$. In particular $`s=\lfloor2^{\gamma h/10}\rfloor`$ and $`\delta=2^{-\gamma h/10}`$ work eventually. A single choice of laws at those parameters handles all polynomial requests eventually. Uniform relabelling gives invariant laws. For each requested exponent pair a sufficiently small constant times $n/\log n$ also works.

For a host order $V$ take the data order $`v=V-8\lceil\log_2 V\rceil-2`$ instead. Then (17) still gives diverging $`h/\log V`$ for any $`K=o(N/\log N)`$, $`N=\binom V2`$. Equation (11) gives this entire range on the restricted native domain and (13) on the total control, with the very same capacity. For every fixed polynomial $M$ the top $M$ orbits on both sides of each forward link there have smaller mass than any inverse polynomial eventually by the [concentration obstruction](labels.md#a-pure-forward-link-always-has-gap-one). Thus the prescribed-support extraction cannot apply to these lists. The disjoint construction in (15) pays for independent permutations with fresh vertices. Sharing a panel among many selectors can correlate its new labelling with earlier rows, so using the star count in that proof would require another argument.

## An elementary pure alternative

Use $`u,p,l`$ as in [the elementary projection](control.md#concrete-hard-lists-using-just-the-clique-promise). Put $`g=p-1`$ and $`b=g\lceil2u/g\rceil`$. On $b$ vertices take a $p$-clique with isolates versus the complete balanced $g$-partite graph, using all labellings of each. Their separator cost is greater than $`u^{l/8}`$ eventually.

Indeed, restrict to $u$ vertices with the rest isolated and apply the [published elementary argument](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/separator.md). All planted positives still pass. For the independent uniform $g$-colour negative law on the $u$ vertices, with probability $1-o(1)$ each colour class fits into $b/g$. Each size has mean $u/g$ and variance at most $u/g$, so the total failure probability is at most $`g^2/u=o(1)`$ by Chebyshev. On success the input is a subgraph of a balanced negative on $b$ vertices after assigning the isolates to fill the classes. Monotonicity forces rejection. The earlier approximation argument used only acceptance on the positive law and that a circuit of the displayed size would accept the negative law with probability $1-o(1)$. This contradicts the forced rejection.

Now take $`K\le\lfloor(v-k)/b\rfloor`$ disjoint blocks with these two types, initially empty, and $k-p$ joined fillers. Use the same sequence as in (15). All forward gaps are eventually below every inverse polynomial at polynomial prices by amplification, since $`u^{l/8}`$ is superpolynomial in $v$. No external matching theorem is used for this alternative.

## Verification

[rounds.py](rounds.py) checks the dummy index allocation on 15,520 rectangles and the diagonal extension on 46,232 permutations through shore eight. It also checks 9,720 host capacities. Run `python3 -B rounds.py` here. The lower-bound deductions, orbit amplification, symmetry of independent blocks and game quantifiers are hand proofs. A hard pure path at the larger mixed scale has not been established or ruled out.
