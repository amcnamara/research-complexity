# An escape with a single paid receiver

**GUARD · reuse · candidate.** Use the fixed family and [joint law](laws.md#a-concrete-hard-pair-with-a-changing-route). Here is one bank that achieves the order in (11), on **all** the indicated layouts and with zero individual hits on the **entire** negative closure. There is also a dual bank covering every positive and rejecting every negative in the indicated installation. Neither requires the random path list, hidden packing, order, state sequence or column index as input.

## Exterior with no common row

Use the designated physical paths and fixed exceptional set of [the restoration construction](restore.md). Collect in $I$ only the fixed-one ports of the installation away from the variable exterior and away from the logical permissions, requiring in particular the zero stars at tuple vertices and the exact constants on the stem. Include in $J$ all forbidden raw ports outside that exterior and the permission positions. For the carrier path use only tuples with zeros on all other incidences, including any chords, and use zero on edges meeting it in noncarrier tuples. Include all permissions violating these conditions in $J$. The settings of every other tuple permission are unrestricted. At the endpoints of the carrier, permit arbitrary labels on its single path incidence.

Consider only undamaged designated paths outside the stem. At each exterior junction (a vertex of $W$ outside the stem) require the list on its incident path bits with all off-path bits zero to contain the full cube, or at least one whole coordinate face of codimension one. If there are no path bits require the zero star. These are constant-size positive tests. They pass on every draw because at most one of its incident paths has been fixed. On an arbitrary passing input the affine hull of that restricted list is Cartesian. It is either the face, or contains that face and a point outside and hence is full. Each coordinate projection equals that of the restricted list since a nonempty subset of one binary coordinate is already affine.

For each path require at least one assignment along it permitted by the star lists at its interior (zero on unused incidences) and by the two endpoint projections. Enumerate at most $`2^K`$ choices per path. Do this even on paths of length one. At an exterior vertex outside all such paths require the prescribed zero star, handling the stem separately through $I$. Include all these tests and the fixed ones of $I$ in $E$. This is a positive $`O(P)`$ computation since $K$ is fixed and paths have disjoint interiors. A success allows a simultaneous exterior assignment in the affine hulls by choosing independently along the paths. A covering column on the original word obeys its local parity on every such affine hull since each binary edge table is affine. A full assignment in these hulls would contradict the odd charge when summed over vertices. Thus this test can certify soundness even for extensions or adversarial masks that have never appeared in the law. It does not choose a common row.

## The carrier and the unidentified components

On the fixed socket carrier, forward propagation of a directed route costs $`O(q^2P)`$ positive gates. Such a route certifies success on the draws. It can miss odd subsets on arbitrary transition systems because even marginal counts allow cancellation at an intermediate label. For exactness use the **undirected** layered graph with a start, a finish and one vertex per intermediate edge label. Every enabled tuple is an undirected edge of the appropriate two consecutive layers. A selection with matching marginals has even degree at all intermediate vertices and odd degree at start and finish, so these lie in the same component. Conversely a simple path between them gives the odd matching selection, with odd total across each cut between consecutive layers. Compute this by keeping the connectivity partition on the current label frontier plus the start, initially just the start. Add the edges of a layer and take transitive closure of the old frontier relation and these edges before forgetting the old layer. A walk with excursions through earlier layers contracts precisely to such a walk using the relation. Use the positive recurrence adding one possible intermediate vertex at a time,

```math
                  R'_{ij}=R_{ij}\lor(R_{ik}\land R_{kj}).
```

Its invariant is connectivity with interior vertices among those already considered. The frontier has size at most $`2q+2`$, so the exact test $R$ costs $`O(q^3P)=O(P)`$ even on arbitrary permissions. Forward propagation suffices for certifying a directed witness in the first bank alone. We use the exact $R$ for both.

On the other sockets restrict to the eligible tuples. An edge is active if some permitted tuple uses a nonzero label at either endpoint. All other edges automatically have the unit marginal at label zero in any odd selection. Form a fixed list of regions on these sockets as follows. Include singletons and all sockets of each owner in the ambient neighborhoods of [the covering construction](../l3-review-projections/review.md#how-many-regions-are-needed), excluding carrier sockets. There are at most $`P^{5/4}`$ regions and each uses at most $`H\ell`$ distinct permission bits for a fixed $H$. Every possible expanding piece is contained in a region. In detail, take a maximal set of centers at mutual induced distance greater than $`2r`$ in a piece. Except possibly one, their disjoint radius $r$ balls have at least $`(1+h/\Delta_*)^r`$ vertices by expansion $h$ and degree bound $`\Delta_*`$. The centers cover at radius $`2r`$. Join them using a spanning tree of the quotient by nearest center, with paths of length at most $`4r+1`$. The resulting connected set has size at most $`1+(4r+1)C_a\ell/(1+h/\Delta_*)^r`$ up to rounding. Fix $r$ large enough that listing all connected sets to that size by doubled spanning walks and taking their ambient radius $`2r`$ neighborhoods fits the count. Bounded degree gives the stated region size. The constant depends on the fixed price, never on the desired gain.

At each listed region ask for odd subsets of enabled tuples with matching marginals on its inside edges, leaving boundary edges free. Denote the AND of the answers by $D$. Each local predicate is increasing and has a signed circuit of size $`O((H\ell+1)^3)`$ using the binary equations, with one column per tuple zeroed when absent, as in [the reviewed span computation](../l3-review-projections/review.md). Separately form the positive veto $`B_*`$ that some active component is contained in **no** region. Compute active reachability on the remaining sockets by the same positive transitive closure. For each starting socket AND over regions the OR of reachable sockets outside that region, and OR over starts. This costs $`O(P^3+P^{13/4})`$ gates. If $`B_*=0`$, $D$ is exact on the remaining sockets. Restrict the solution in a containing region to each component, then glue along inactive edges. Conversely any global selection passes every region. All indicated layouts have $`B_*=0`$.

## Bank and literal price

Use the whole **raw** weight $`Z_0`$ and $`w=\lfloor c\ell\rfloor`$ for small fixed $`c\gt0`$. At each $`j=0,\ldots,\lfloor P/w\rfloor`$ set $`l=jw`$, and compute every regional answer at this bin positively. For a local predicate $f$ write $`S(x,y)`$ for its two-rail signed simulation, positive in the original and substitute negative inputs. At width zero use the guard $`[Z_0\ge l]`$. At width $r$ use

```math
   [Z_0\ge l+r]\lor
   \left([Z_0\ge l]\land
   S\left(x,\big(J_{r-1}(x\setminus\{i\})\big)_i\right)\right)
       = J_r(x).
```

Each child clears only that local bit, and $`Z_0`$ at a state counts the current word with all prior clearings respected. Bits already cleared may use constant one for their negative literal. Inside the width, true $f$ gets every needed negative wire from an absent bit by induction. For false $f$ clearing a present bit preserves falsity and drops the weight below the child's upper guard. Thus this computes $`[Z_0\ge l+r]\lor([Z_0\ge l]\land f)`$, including repeated deletions. Write $`D_j`$ for the AND of the results at width $w$.

Take the first and second banks respectively as follows, with acceptance the OR of the veto and the indicated extra term.

```math
\begin{aligned}
 B_j^+&=[Z_0\ge l+w]\lor B_*,
 & A_j^+&=B_j^+\lor([Z_0\ge l]\land E\land R\land D_j),\\[0pt]
 B_j^-&=[Z_0\ge l+w],
 & A_j^-&=B_j^-\lor([Z_0\ge l]\land ((\bigvee_{i\in J} x_i)\lor(R\land D_j))).
\end{aligned}
```

* Every hit of the first gives a successful logical assignment, the necessary fixed ports and a compatible exterior in affine hulls. It is sound against **all** $V$. It hits all indicated positives and their upward extensions whenever the active-component veto stays off. For unrestricted upward extensions of the indicated positives the veto can turn on. The guarantee here is on the actual law and more generally on $`E=R=D=1`$ with $`B_*=0`$.
* Every $U$ hits the second. With no forbidden port a coherent row forces logical feasibility by the tree equations and stem, hence $R$ and all regions. It rejects every indicated negative. This rejection persists under all downward changes by positivity of the underlying unbinned predicates. On other negatives the exposure is at most one hit per word, by disjoint bins. In particular replacing mass $\delta$ by arbitrary negatives costs at most $\delta$ in individual penalty. Without any support restriction, a forbidden port by itself can trigger a hit on a negative. For example, to an indicated negative add a nonzero star at an isolated filler with only requests. Its incident slopes can all be zero in the logical contradiction. The same covering column works. Local free tests still pass and the stem still prevents a unit representation, so this can happen even on the residual.
* In either case the law pair has $`\alpha=1`$, $`\eta=0`$, and $`b=1+\lfloor P/w\rfloor`$ by selecting the possible hit levels. At a hit the number of true vetoes is exactly its bin. Some single pair thus has relative margin $`\Omega_a(\ell/P)`$. With arbitrary positive contamination of mass $\delta$ the first bank retains at least $`1-\delta`$ coverage and no exposure anywhere on the negative side. The statements are separate. In particular a single choice between the two banks for every possible pair of signs has not been justified.

For each bin share the cleared-set states of each predicate. Choose $c$ small enough for both the reviewed tests and these tests that $`\sum_{i\le w}\binom{\lceil H\ell\rceil}{i}\le P^{1/8}`$ after enlarging $H$ for both. This follows from the bound $`(e\lceil H\ell\rceil/w)^w`$ with strict exponent slack. Including remaining widths costs at most another $`w+1`$ per state. Pay $`O(P^2)`$ per state for thresholds and the two rails. Thus $`O(P^{7/2})`$ per bin suffices with the reviewed catalogue count of $`P^{5/4}`$. All bins, reachability, guards, vetoes, count tables and one selection together cost $`O_a(P^{9/2})\lt P^6`$. This includes all gates consuming answers. No complements are needed in the bank.

For the signed decision use the same bin number in **one** padded binary tree. At each depth OR the active right tests, use one NOT of that result for all left choices, and mask children by parents. Supply each true regional answer from its positive bin via the leaf flags. Include both reviewed outputs with precisely the same raw count and width. For the first residual gate test $`E\land R\land D`$ with veto $`B_*`$. Pay one additional NOT to complement that veto. The second uses the displayed extra term with the true answers. For either residual gate $`G_*`$ finish with $`F_-\lor(F_+\land G_*)`$. Both choices give

```math
              k\le\ell-L+O_a(1),\qquad
              \text{physical size }O_a(P^{9/2})\lt P^8 . \qquad (12)
```

Thus one may require the entire opposite closure, plus both signs off the disagreement, with the indicated restriction on one residual sign. This works at every fixed degree above $`9/2`$ for the construction. The matching lower estimate is $`\ell-L-O_a(1)`$ even for decisions separating the law supports alone at fixed degree at most $a$ by (11) applied to actual comparisons. The two restricted decisions leave uniform conversion open.
