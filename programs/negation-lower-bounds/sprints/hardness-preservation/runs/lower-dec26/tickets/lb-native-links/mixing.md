# Hardness only after mixing is the unrestricted native problem

**Reduction at constant graph-order overhead.** Start with *any* alternating laws on native HALF-CLIQUE at order $`v\ge4`$. There is one fixed positive embedding into native HALF-CLIQUE at order $`14v`$ with the following properties.

1. It preserves **exactly** each directed gap at every absolute positive gate price, including the intervening links.
2. Each forward pair becomes a mixture of components, each using a common positive projection computing degree-three bipartite perfect matching on the full flag cube. Every active yes word is a minterm. All flag names are distinct and essential.
3. All components can use the same four-cycle host. Alternatively they can all use the same growing host with exponential monotone cost under the [sparse matching premise](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md). Either way each component has a test of price zero with directed gap one.

Thus requiring a hard **function** in each component does not restore the [conditional-law argument](hall.md). The four-cycle version needs no external premise. There is no assertion here that unrestricted native lists beat the proposed ceiling.

## Quantifier order

The embedding of an individual graph is fixed before seeing the laws. For a forward link choose any coupling of its original yes graph $Y$ and no graph $Z$, for instance the independent product. A mixture index is the entire pair $`(Y,Z)`$. We will describe a common projection for that index and two deterministic active words. Their images are precisely the fixed embeddings of $Y$ and $Z$. This gives the required mixture with the same index law on both signs. A common embedding of **all** positions ensures that the native laws used by adjacent links agree, even if the decompositions use unrelated indices.

Only one pair of active bits changes on old positions. In the old graph assign label $x$ on $`Y\setminus Z`$ and $y$ on $`Z\setminus Y`$, with agreements pinned. The first set is nonempty by monotonicity. For every flag assignment the old HALF-CLIQUE bit is exactly $x$. Indeed $`x=1`$ includes $Y$ and $`x=0`$ gives a subgraph of $Z$. To make $y$ essential and to get genuine matching minterms we must provide a second route to acceptance without revealing the index.

## Host and sizes

Use the disjoint union of a four-cycle with perfect matching bit
```math
(q\land x)\lor(z\land y)
```
and a fixed bipartite host $H$ of side $`0\le h\le\lfloor v/2\rfloor`$, degree at most three, with a perfect matching $M$ and every edge in some perfect matching. Write $`e\le3h`$ for its edge count. Its flags are independent of the four displayed ones. The empty host is permitted. For the growing version take the pruned hard host at $`h=\lfloor v/2\rfloor`$. Fixing the four-cycle to pass recovers the hard bit.

Put
```math
k=\lceil v/2\rceil,\qquad b=v-k+1,\qquad B=2b+k .
```
The new order is $`14v`$, the threshold $`7v`$, and all $`N'=\binom{14v}{2}`$ edges count. We describe the component projection and then check that on its two words the new graph depends only on the old graph and fixed constants.

## Two exclusive parts of the graph

**Main part.** Use the old graph and $`2b`$ new vertices completely joined to it. In the complete graph on these new vertices assign one disjoint perfect matching of **edges** to $q$ and one to each flag in $M$, all other edges one. Such matchings are available since $`h+1\le2b-1`$. On a special point and the residues modulo $`2b-1`$, match the special point to residue $i$ and pair $`i+j`$ with $`i-j`$ for $`1\le j\le b-1`$. Distinct choices of $i$ have disjoint edges by the uniqueness of a midpoint modulo an odd number.

If $q$ or any flag of $M$ is zero, a missing perfect matching caps the new vertices at $b$, so even with all $v$ old vertices the maximum is $`b+v=B-1`$. Otherwise reaching $B$ is equivalent to $x$. The main part can **exceed** $B$ on some graphs. In that case we already know $q$, $x$ and every flag of $M$ are high. Simply adjoining a matching part to the original graph without this protection could allow a large clique to make up for a failed matching.

**Alternative part.** Use two independent shores of $`v+1`$ vertices, joined by a copy of each old edge from its smaller endpoint on the left to its larger endpoint on the right. Copy its pin or variable exactly. Use a spare pair at the two extra vertices. If $`Z\setminus Y`$ is empty give that pair label $y$, and otherwise set it to zero. Set every other unspecified cross-pair to zero. Designate one copy of an $x$ edge and one copy of a $y$ edge, using the spare if needed.

Add a clique of $`B-3`$ vertices joined to the shores, and an independent selector part with one vertex for $z$ and one per host edge outside $M$. Use these pairs.

* The $z$ selector joins all the added clique vertices. Its only possible neighbors on the shores are the two designated $y$ endpoints, each through label $z$.
* The selector for edge $`a\in H\setminus M`$ joins the added clique vertices except that one fixed such pair reads $q$. Its only possible neighbors on the shores are the two designated $x$ endpoints, each through the flag of $a$.

Each shore and the selector part contributes at most one. This part reaches $B$ exactly when $`z\land y`$ holds or $`q\land x`$ holds with some flag outside $M$ high. It cannot exceed $B$. All pairs between the main and alternative parts are zero.

## The common matching requirement

Completely join both preceding parts to a matching sector with a selector and one leaf per edge of $H$. Two leaves are adjacent exactly for disjoint host edges. Each selector-leaf pair reads that edge's flag. This sector contributes at most $`h+1`$, with equality exactly for a passing host. The empty host gives just the selector.

Add $`7v-B-h-1`$ universal fillers. The total so far is
```math
(v+2b)+(2v+B+e-h)+(e+1)+(7v-B-h-1) =7v+3v+2b+2e-2h\le14v
```
since $`2b\le v+2`$ and $`2e-2h\le4h\le2v`$. Isolate all remaining vertices. All counts are integral and nonnegative.

To reach threshold through the main part requires $`q\land x`$ and the full matching $M$. Through the alternative part one must saturate both caps and hence pass the host and the four-cycle. Conversely, if the host passes along with $`z\land y`$, use the alternative part. If it passes with $`q\land x`$, use the main part when $M$ is present. Otherwise some passing matching uses a flag outside $M$, enabling the alternative part. This proves the exact projected identity on **every** assignment, including assignments absent from the laws. All labels are essential since each is in some minimal matching.

## What the native test can see

On both words set exactly $M$ high on $H$, and set $`q=1,z=0`$. On the yes word put $`x=1,y=0`$. On the no word put $`x=0`$ and $`y=[Z\setminus Y\ne\varnothing]`$. The yes word is a matching minterm. In both images the spare is absent, all main added pairs are one, and all selector-to-shore connections are zero. Nothing reveals which endpoints were designated. Only the old graph and its fixed copy vary. Thus this is one positive projection of the old graph inputs, with the old inputs themselves still present. A positive test on the larger graph pulls back without added gates. A test on the old graph reads the retained positions. This proves equality of the directed gaps. As the conditional $x$ wire always has drop one, averaging the **maximum** gaps would give the wrong answer.

The new length satisfies $`N'=\Theta(N)`$. A universal $`O(N'/\log N')`$ bound in this mixed model at any exponents $A,J$ would bound all native lists at price $`N^{A'}`$ and gap $`N^{-J'}`$ for any fixed $`A'\gt A,J'\gt J`$ eventually. The reverse containment needs no transformation. Thus at the level of allowing a change in fixed polynomial exponents the questions coincide, even for active minterms. There is no need to compare unmatched subsequences for this implication since every old order has its specified new order.
