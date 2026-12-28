# Independent hard squares at one fixed charge

The [torus prediction](boundary.md) survives under the two external degree premises below. With $`\ell=\log_2 P`$, $`P=16t^2`$ and the binary two-closure promise on $`G_t=C_t\square C_t`$ charged only at $(0,0)$, for every sufficiently large $t$,

```math
 \ell-2\log_2\ell-O(1)\ \le\ K_8(G_t)\ \le\ \ell-\log_2\ell+O(1).
```

The right side is unconditional. For the left side one constant-or-wire substitution works for **every** separator at this cap. It gives $`m=\Omega(P/\ell^2)`$ independent hard tasks with the precise conjunction required by the [counting test](../../../../CONTROL.md). This scale is optimal for the local, disjoint placements defined below. The result neither upper bounds arbitrary nonlocal placements by this count nor assumes a shallow circuit.

Throughout, the prior repository evidence is read at `c060812c806717c8acbca153a2de1d39121b3dfc`. The [experiment](boundary.md#experiment-and-permissible-answers) fixes the graph, labels, charge, full Cartesian input spaces, both closures, free gap answers, zero error and physical gate costs before the circuit. Only the topology differs from the ordered comparison.

## Hard source and the direction of every answer

Use the [two-cycle count](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#two-cycles-give-sources-at-all-required-scales). For $n$ the next multiple of six at or above $`2^{22}\ell`$, there is a connected simple cubic graph of order $n$ whose inclusive middle-third shores each cut more than $n/256$ edges. Indeed, join two cycles of order $n/2$ by a uniform matching. Put $`L=\sum_{i\le n/256}\binom ni\le 2^{5n/128}`$ by binomial weighting at $1/256$. At most $4L$ subsets have few enough cyclic transitions. For a middle set to have at most $n/256$ matching crossings its two populations must differ by at most $n/256$. The first cycle then has at least $n/8$ points in each part. The matched image of its chosen part has at least $`2^{n/8}`$ equiprobable possibilities by the binomial bound from disjoint pairs. At most $L$ are close enough to the chosen part of the second cycle. Thus the failure probability is at most $`4L^2 2^{-n/8}\lt1`$. Fix a successful matching and a singleton charge $c$ on this source. No subdivision is needed here.

At each source vertex $u$ make one column per incident address tuple $z$ in alphabet $`q=2^{32784}`$. Use the [span construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-shallow-front/proof.md#a-hard-block-of-logarithmic-order)

```math
 A_{u,z}=c_u e_*+\sum_{e\ni u}e_{e,z_e},
 \qquad f(X)=[e_*\in\mathrm{span}_{\mathbb F_2}\{A_{u,z}: X_{u,z}=1\}].
```

The matrix has $`nq^3`$ columns and $1+3nq/2$ rows. Positives $R$ include the all-ones permission word and every coherent source word. Summing all chosen columns of a coherent word gives $`e_*`$. Negatives $D$ include every source table word. A functional equal to one on $`e_*`$ and to the corresponding table bit on each other basis vector annihilates its enabled columns. Take exactly these sets for the test. Alice uses $`3n\log_2 q/2`$ bits, Bob $3nq/2$ bits, independently.

Any monotone binary separator with at most $`P^8`$ gates yields a rectangle for each node of the output cone, rows giving one times tables giving zero. OR supplies a successful row child and AND a failed table child. The root covers the full product. Constants have empty rectangles. At **any** nonempty terminal $`X_{u,z}`$ the row chose that tuple and the table forbade it. Thus $u$ is a valid answer on the entire rectangle. Empty terminals can have any label. A cone of $a$ binary gates has at most $2a+1$ nodes by counting operand edges, including sinks with sharing. No unfolding is used.

I inspected the following statements in Sam McGuire's external Lean release of 26 December 2026 at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`, without rebuilding the library or certifying peer review. They enter only the lower claims.

1. [PCAll.lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) with the [explicit alphabet](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) uses a full [Index rectangle DAG](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) of size $S$ including sinks to give a polynomial-calculus derivation of one of degree at most $`d=256\lceil\log_2(2S)\rceil`$ over the rationals, for the relation permitting any defective vertex. Covers may overlap or enlarge.
2. [PCL.tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes such a derivation for a connected source of order at least four if every inclusive middle-third cut has more than $3d$ edges. The parity cut is the ordinary cut because each source edge has two ends. Odd charge makes the relation total.

Here $`S\le2P^8+1`$ gives $`3d\le768(8\ell+4)\lt n/256`$ eventually, a contradiction. No alphabet-two specialization of lifting is used. More generally a fixed larger polynomial exponent can be paid for by changing the constant in $n$, with the torus unchanged.

## A rectangular array of affine constraints

Tile the fixed host with disjoint squares of side $`a=\max(nq^3,2+3nq/2)`$. Place one matrix per square, using one site per entry and a last row of permission sites. Thus $`m=\lfloor t/a\rfloor^2=\Omega(P/\ell^2)`$. Fix both ends of all unused edges to zero, including the seams, wrap edges and the entire remainder. A site with no job permits only the all-zero tuple. These are assignments of **port bits**, specifying which address tuples are allowed, rather than constraints supplied to a circuit for free.

* A vertical bit is a column coefficient $`x_j`$. At its first site the incoming outside bit is zero and the downward bit is free. At subsequent matrix sites equate upward and downward bits. Terminate below at the permission site, which allows zero unconditionally and one by the single wire $`X_j`$, with all other incidences zero.
* Across equation row $i$ keep a partial parity. Add $`A_{ij}x_j`$ at site $j$ over the binary field. Start at zero and require the last sum to be the target bit, leaving the physical outgoing exterior edge at zero. For example at the last site with left bit $l$ and downward bit $`x_j`$ impose $`l+A_{ij}x_j=(e_*)_i`$. These fixed affine relations enable their legal tuples by constants. A crossing with zero coefficient carries the two bits independently.

Every coherent assignment on an enabled word recovers the column coefficients and the equations by summation. Conversely coefficients solving the system fill all partial parities and vertical wires. Thus **every** combination of local successes gives a coherent host word below the image, with no use of a neighboring copy.

For failure, include every disabled permission as a zero equation. The whole system on host edge variables is inconsistent when **any** copy fails, even with arbitrary words in every other copy. A linear functional separating the right side from the image selects equations with sum $0=1$. Add them locally. Each incident edge has the same resulting coefficient $`s_e`$ at its two ends since the full left side vanishes. The local right sides $`r_w`$ have odd sum. For public charge $c'$ solve for offsets $`p_e`$ with incidence sums $`r_w+c'_w`$ by taking nontree offsets zero and satisfying vertices from leaves to the root of a spanning tree. Even total supplies the root. Then

```math
 b_e(z)=p_e+s_e z
```

is **one** two-entry table per edge, common to both endpoints. Each enabled tuple satisfies the selected local sum and therefore the table test, including all unused sites. A mask can cross between squares, even through a successful square. It changes only a negative witness. No routing or prefix choice in the physical substitution depends on which system fails. This is the [affine implication](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md) on a connected host.

The image therefore always lies on a required side. Fix all but one block to successes. For any remaining raw source pair even a directed host discrepancy between a coherent subword of the positive image and a covering table of the negative image must also be a directed discrepancy between the images. Only a varying permission port can supply one. It names a defective source vertex as above. A reversed difference need not decode. The proof uses only directed outputs **after** monotone comparison and never charges a general NOT circuit as a monotone rectangle DAG.

## What the physical circuit must spend

With $k$ NOTs in topological order, write their actual input word $p$ most significant bit first. It is lexicographically nondecreasing on comparable inputs by the first differing producer. For any fixed guess $b$ cut all NOT outputs to their guessed complements at all uses. Start with the cut output and walk backwards through the guesses, ANDing with the cut producer at a one and ORing at a zero. At the first mismatch the producer is still correct and forces acceptance above $b$ or rejection below $b$. Equality gives the original output. The size is at most $(s-k)+k=s$, retaining shared producers, as in the [reviewed guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md).

Start at all ones in each copy. Vary one fresh copy over $R$ keeping previous choices and future tops. If the transcript never falls, the guard at the current transcript accepts every such choice. Every negative in $D$ has transcript at most the current one by comparison to the top, and is rejected even at equality. This contradicts the source bound. Fix a strictly lower positive and repeat. All $m+1$ words are distinct. Thus $`2^k\ge m+1`$. If the first $j$ bits are common on the retained positives, the same proof gives $`2^{k-j}\ge m+1`$. This does not require them common on negatives.

## How much can disjoint local placements certify?

Suppose each independent task has a private subgraph of $N$ sites on which positive ports (wires and constants) encode its demand. Require coherence there, with fixed boundary values, to separate its positives from its negatives. Equivalently for the following bound it suffices that this local coherence test accepts all required positives and rejects all required negatives. For example our matrix arrays have this property. Then a task monotone-hard above $`P^8`$ needs $`N=\Omega(\ell^2)`$ sites, even with holes.

It suffices to treat $`1\le N\le\ell^2`$ since larger placements already qualify. There is an empty column as $`N\lt t`$ eventually. Cut the horizontal cycle there. Put $`b=\lceil\sqrt N\rceil`$ and choose a residue class of column numbers modulo $b$ holding at most $N/b$ sites. Remove these sites and enumerate the addresses on **all** their incident edges, at most $4N/b$ bits. For each choice test the removed ports, then use the [positive sweep](boundary.md#tiling-and-the-exponent) on the remaining strips of width at most $b$. There are at most $2b+1$ edges per sweep cut including vertical wrap edges. Holes can only remove crossing edges. AND the needed tests and OR over the enumerated choices. Fixed boundary bits are respected. This gives $`O(N2^{4N/b+2b+1})`$ positive binary gates, so cost above $`P^8`$ forces the asserted area. Hence vertex-disjoint such placements give $`m=O(P/\ell^2)`$, with a factor of the multiplicity for bounded overlap.

This is a limitation on charging a single drop per locally hard placement. Arbitrary global wires with an essential exterior, additional drops, or a prefix score on selected words require a separate argument. On expanders, [earlier residual bounds](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-general/residual.md) use a different restriction on the size of connected pieces.

## Verification and scope

Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-stress/grid.py`. The [finite replay](grid.py) puts two small arrays on an eleven-by-eleven torus away from the charge. It checks all 256 permission settings with 49 coherent witnesses, 288 covering tables counting each failed copy separately and 49,632 enabled tuple checks. It includes simultaneous failure, arbitrary inactive completions and offset paths crossing other sites. These examples test the placement and the two signs, with no asymptotic hardness inference from their size.

The earlier [grid argument](../../../../../shared-computation/runs/lift-dec27/tickets/lift-component/lower.md) already gives a linear exponent in grid side for a related product search under the external release. The [partial conjunction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) and [one-sided count](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) are also earlier. The contribution tested here is the torus comparison, the direct array placement and its matching local area limitation. The deductions are hand proofs, without a new independent verdict or priority claim.
