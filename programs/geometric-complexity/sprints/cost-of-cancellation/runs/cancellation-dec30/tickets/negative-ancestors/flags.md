# Reversing paths through disjoint restrictions of the same correlation wall

This refinement of [(7)](correlation.md) uses only the correlation target. It does **not** assume an efficient matching graph or the optional adaptive lemma. The comparison with the [tractable control](coupled.md) now has a common path requirement.

## Statement

In the exact model of (7) fix the edge $e$, its equality hyperplane $W$ and the recoding there. Fix $j$ of the $n-2$ base bits. For each of their $`2^j`$ assignments $a$, expose both endpoints and all base words extending $a$. Take a center $`w_a`$ obtained from $`w_*`$ by a small positive step in the transposed pyramid direction whose base prices score $`\sum_{i=1}^j (2a_i-1)z_i`$ and whose apex price is $`\sum_i a_i`$. The deficit is the number of mismatches. These prices are fixed **before** the graph. They can be as close to $`w_*`$ as desired. The retained base faces are pairwise disjoint. Projecting out the fixed bits and identifying the endpoints gives $`Y_{n-2-j}`$.

Let $`\ell,M`$ be as in (7), and set

```math
 N=n-2-j-H\ell,\qquad
 t=d\ell+\lceil\log_{3/2}(2G+3)\rceil,\qquad
 R_*=D_N-N-16N M(t).
```

Assume $`H\ge0`$, $`d\ge1`$ integers and $`N\ge t`$. Work separately at each $`w_a`$ in any prescribed neighborhood. Call a comparison reversing if it takes both strict signs on prices there with exactly the two endpoints winning. Different comparisons may use different price pairs. For **every** proposed subspace $V$ of formal comparison rows of dimension at most $`R_*`$, there is a probe in $W$ in the neighborhood with a **unique** winning base vertex extending $a$ such that the following holds.

**Every compatible fractional resolution** gives $H+d$ reversing proper ancestors in order on one original path to a negative terminal. All these named labels tie at $`w_a`$. Extra intervening maxima in the original wiring need not tie. The $(H+1)$-st named ancestor has row outside $V$. The same witness requirement holds throughout an open neighborhood of the probe, including **both sides** of $W$. These requirements use all structural paths, without restricting signs or activation of the intermediate edges.

Equivalently, under any selection of a compatible resolution at each such probe, the possible middle rows on these paths jointly have rank greater than $`R_*`$. The same lower bound holds for a selection on either open side alone, with the probes there required to have unique base winners extending $a$. The rank statement concerns the union over prices. The subspace may depend on $a$ and on the graph.

For example, under any polynomial budget choose $`j=\lfloor(n-2)/3\rfloor`$, $`H=\lfloor(n-2)/(3\ell)\rfloor`$ and $d=1$. Then $`R_*=\Omega(D)`$ and the path length is $`\Omega(n/\log n)`$. Thus at **one** specified edge there are exponentially many disjoint base tests in the bit parameter, each admitting a near-center price where no compatible mask can escape a long reversing path. With $j=o(n)$, $`H=o(n/\log n)`$ and $`d=o(n/\log^2 n)`$ the row bound is $D-o(D)$.

## Proof

Differentiate first at $`w_a`$ on the directions retaining only the apex price and free base coordinates. Use the transposed readout of [the edge proof](correlation.md#project-the-edge-to-one-apex) with just those free coordinates. We have a graph for the support of $`Y_{n-2-j}`$ on at most $G$ surviving labels. All those labels tie at $`w_a`$. Reversals on its open apex cone become true wall reversals by a sufficiently small positive step. Each strict base probe with a unique winner lifts to a price in $W$ selecting exactly one vertex extending $a$. The [restriction rule](core.md#a-restriction-rule-for-all-compatible-fractions) preserves compatible influences on retained labels. The corresponding raw and formal row substitutions are common to all retained comparisons.

Suppose for contradiction that at every strict base price in this pyramid with unique winner one can avoid the required path by some compatible mask. In the pyramid count as reversing just the comparisons changing strict order on the open apex cone and test row membership using the **original** labels. Avoidance extends to all strict base prices by density and compactness of the masks. Indeed the set of terminal labels preceded by such paths is fixed independently of the price, and avoidance is nonnegativity on this fixed set. The same argument allows selection from arbitrarily close actual prices on one prescribed side, since all strict signs persist.

As in [the control](coupled.md#a-path-to-an-actually-negative-label), append a redundant final maximum against the apex price to the pyramid graph, selecting the apex whenever it wins or ties. Use the avoiding masks on strict base tests. Only the old labels can have negative influence and this occurs only on strict base tests. Apply [ancestor padding](correlation.md#pad-only-ancestors-of-realized-negative-labels) now, **before** the $H$ square steps. We get a positive lift of cost at most $2(G+1)$, and a negative support computed on the ancestor closure $S$ of the old labels ever negative in this selection. No apex comparison is needed for that support.

On the closed apex cone of this pyramid replace every nonreversing comparison in $S$ by a fixed valid slot. Every remaining label reverses and still belongs to $S$. Apply the [apex square step](correlation.md#remove-shallow-labels-while-retaining-the-apex) $H$ times to this negative support graph only, carrying the global support identity along by faces and projections. Each step is valid on the closed cone by [the directional argument](correlation.md#recover-the-whole-base-from-one-slice). At order $N$ each surviving comparison has at least $H$ reversing proper ancestors on a path in the original pyramid graph. They precede the label because every step removes a layer and every new edge follows an old path. Negative influences are measured **before** this pruning. Only path existence and the scalar value of the negative support on the closed cone are used afterwards.

Consider the order ideal $A$ in the remaining comparison graph of labels that start a path of at least $d+1$ remaining maxima. All rows in $A$ have original representatives in $V$. Indeed, concatenate the $H$ preceding reversals with the first $d$ labels on such a path. The next label belongs to $S$, so it is negative at a selected strict base test or reaches such a label. This yields one ordered path ending at that negative label. A middle row outside $V$ would contradict avoidance. An avoided terminal at a nonunique test cannot evade this deduction, since the selection there also avoids the fixed terminal set.

The complement after treating $A$ as available has depth at most $d$. The raw base rows of $A$ have rank at most $`\dim V`$ by common linear substitutions on formal signals. Apply the [kernel and grouping argument](correlation.md#restrict-the-negative-support-on-the-apex-cone) to collapse $A$ to linear dependence on the nonnegative apex coordinate. This leaves order $t$ and depth at most $d$ on the cone. Another $d$ square steps and [the terminal slice](correlation.md#recover-the-whole-base-from-one-slice) give a lift of $`C_{t-d\ell}`$ with $2(G+1)$ inequalities, contrary to the cited ordinary bound. Thus some strict base price with unique winner forces such paths under every mask. Lift back. At the actual probe preserve its winning vertex and every strict comparison by sufficiently small perturbations on either side. All compatible masks there were also compatible at the probe. This proves the statement.

## A direct path bound without the grouping lemma

If only the path is required, take any positive integer $L$ with

```math
 (3/2)^{n-2-j-L\ell}\gt 2(G+1).
```

Some probe forces at least $L$ reversing proper ancestors before a negative label, with the same tie and side guarantees. Otherwise select avoiding masks as above, pad, and prune every nonreversing comparison on the apex cone. A remaining path of $L+1$ labels already gives the prohibited $L$ reversing proper ancestors by extending its last label to a selected negative one. The negative graph thus has depth at most $L$. Remove those layers by $L$ square restrictions. The terminal slice gives a lift of the surviving correlation hull contradicting the displayed ordinary bound. This part uses the ordinary extension theorem and the elementary directional, padding and slice arguments. It needs neither grouping nor the adaptive report.

## The counting gap

The proof bounds rank **within each restriction** after arbitrary sharing. It gives no upper bound on how many restrictions can keep the same original label. If $K$ tests each supplied $L$ charged labels and any one label occurred at most $`\rho`$ times, the bound would be $`KL/\rho`$. At $`L=\Theta(n/\log n)`$ the required ratio to exceed $`D\log D`$ is $`\omega(n\log^2 n)`$. To obtain $`D^{3/2}/\log^c D`$ one needs order $`n^2\log n/\log^c n`$. Alternatively, if charging $`\Theta(D)`$ labels **per family of probes** via the rank argument, one needs $`\omega(\log D)`$ for the first gain and order $`\sqrt D/\log^c D`$ for the benchmark. A rank over a family cannot be credited at each member price. The coupled example refutes automatic path separation from disjointness, reversal and negative influence. It does not establish the same high ranks in each of its restrictions. The interaction of **many** prescribed walls and the rank of repeated rows is a distinct possible next test.
