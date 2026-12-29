# Two certificates for unmarked attachments

Use the [same experiment, tasks, sign sets and costs](fall.md#experiment-and-test). This gives positive circuits at a common short index. In [the combined decision](packing.md) the index will be recovered *inside* the actual word that reverses the moving comparisons.

Allow every installation of a physical tree with one forced leaf source, linear lists elsewhere and unused incidences pinned to zero, with direct tasks attached by individual request edges. All unused exterior vertices keep the zero star with arbitrary extra ports. Use disjoint tasks within a word. Across words allow arbitrary overlaps, core trees, contacts, optional links as in the direct map, and choices of the residual sweep. All of the following choices of covered words can be combined on that one graph.

* Small attachments can be any of the expanding direct pieces up to $`C_*\ell`$ owners. Every small permission is free. Fix $`C_*`$ to include all the desired hard sizes. The general price for larger pieces is below.
* Large attachments have at least $`b=\lceil\beta P\rceil`$ sockets, for any sufficiently small fixed $`\beta\gt0`$. Allow **every** connected direct placement at this scale. Each has a menu of at most $`m=O(P/\ell)`$ total permission counts. The menu can be a fixed list or any common size-$`O(P^3)`$ circuit of the *shape* producing such a list in unary. Shape includes the identities of the sockets, the retained incidences and the marked unit. No shape or membership marks are supplied. At each listed weight all masks are allowed. An empty socket can always be recognized as preventing a demand in these installations.
* Success can also be certified **at arbitrary weights** by a positive test of the permissions, with both signs of the shape available. It must imply direct success on every valid shape on which used. For instance choose one fixed global labeling and a matching of cycle edges, and use [the matching test](../l3-active-fraction/tiles.md#a-paid-predicate-on-each-cell) restricted to the shape. Require the prescribed tuple at unmatched sockets and, for each matched edge, the endpoint tuples for some common label, all other coordinates as prescribed. This covers a carrier with independent choices on a linear matching and all extensions, including arbitrary permutations of a linear compensating prefix. Dually a positive test accepting every success can certify failure when zero. For example test for a permission outside a shape-dependent failing column. Allow total cost $`O(P^3)`$ per root for these additional tests.

There are bits $A,B$ such that at the true index $A$ rejects every $V$ and $B$ accepts every $U$. Both decide the installed sign whenever all attachments are covered as above. More generally only a sufficient set of successful branches is needed for $A$, and only a sufficient set of failed branches for $B$. In the three-control sweep, a failed $`C_R`$ at a menu weight together with a failed small task suffices for the negative certificate even with arbitrary $Q$ and $`C_L`$. In the other direction success on $`C_L`$, $Q$ and all small tasks suffices even with arbitrary $`C_R`$. The mechanism does not identify the installation from a catalogue.

## A rounded count of passing components

Use the [logical socket graph](fall.md#the-physical-word) computed from raw roles. Write $`R_v`$ for the component of socket $v$, including itself. Suppose a positive predicate on sockets defines a set $D$ that on **each input** is a union of components. Use the common count

```math
                       j_D=\lfloor |D|/b\rfloor .
```

Given its value one obtains, for **every** $v$ with $`|R_v|\ge b`$, the exact missing rail by the positive test

```math
                 [v\notin D]=[\,|D\cup R_v|\ge (j_D+1)b\,].    \qquad (5)
```

Indeed the union adds either nothing or at least $b$ sockets. This is [the Lean lemma](Census.lean). For smaller components this can miss the complement. We will never use it there to infer impossibility. Membership must be constant on a whole component even on arbitrary host inputs.

Sum these counts over $`O(m+1)`$ predicates. Each is bounded by a constant at fixed $`\beta`$. Given the sum, recover the opposite of each unary summand bit by comparing the count **omitting** that bit to the sum. Positive split flags or one complete vector of omitted-count tables suffice. This is one short integer, with no charge per possible location in its range. The circuits still pay for testing all the locations.

## Obtaining both signs of the shape

A role at a socket specifies its logical edges and whether it uses the unit. A legal nonzero star is one of the direct tuple ports for that role with all other incidences zero, including the padding convention on omitted labels. Presence of a role is an OR, with at most constantly many ports in the fixed alphabet. Call a component bad if any member admits an illegal nonzero tuple star or two distinct roles, or if two sockets there admit marked roles. Also call it bad if, for a logical edge used by an admitted role there, any of its cell trees has an enabled odd interior star on the tree incidences. Check even those claimed edges without a matching neighbor. These are positive existential tests propagated to every root by reachability. This adapts the [whole-guest normalization](../l3-hidden-slopes/whole.md#a-positive-normalization-for-the-reverse-direction) to optional links and local checks.

Start with all present roles. Delete a role if one of its required logical edges lacks a surviving opposite role using that edge. Iterate in parallel for the total number of roles, using only positive updates to the surviving flags. Let $`C_v`$ assert survival at $v$. In a component without a conflict, each socket has at most one role. Survival at one root implies survival at all members by following the defining edges of reachability. All required edges then stay in the component. In particular a direct installation with some empty socket has no survivor at its marked root. Otherwise following the installed connected edges from a survivor would force a nonempty role even at the empty socket. Exterior padding cannot supply a missing required neighbor.

On a clean surviving component one can now compute *nonreachability* positively. For every target $z$ initialize $`N_0(v,z)=[v\ne z]`$ and iterate

```math
 N_{i+1}(v,z)=N_i(v,z)\land
     \bigvee_{\alpha\text{ present at }v}
          \bigwedge_{e\text{ required by }\alpha}N_i(v_e,z).       \qquad (6)
```

Here $`v_e`$ is the opposite socket and each disjunct includes its role flag. The unique role inside the component requires exactly all its neighbors. Induction gives absence of a walk of length at most $i$ from each member to $z$. After the socket count many steps this gives both rails of the member set. For each member the absent roles are known by presence of the unique other choice, or equivalently OR of all alternatives to the tested role. Combine with nonmembership to give both signs of every entry of the shape. In this regime any ordinary shape computation has a positive circuit using both rails by duplicating gates with their De Morgan duals. This includes checking that the shape has the precise direct form, testing the unit location, and producing menus. All roots in the same clean viable component recover the same shape. No correctness of (6) is required outside this regime.

## The predicates and two rails of the permission system

Write $`W_v`$ for the number of enabled legal nonzero tuple-role ports in $`R_v`$, obtained by gating each such bit by reachability. First use $D$ for the predicate that $`|R_v|\ge b`$ and the component is bad. Then for each menu position $j$ use two sets, for $`\delta=0,1`$, defined by

```math
 [|R_v|\ge b]\land
 \left(\mathrm{bad}_v\lor
      (C_v\land[W_v\ge h_j+\delta])\right).                    \qquad (7)
```

Here $`h_j`$ is produced from the shape, with unused positions padded beyond total port count. Implement the bracket by OR over possible values gated by their computed flags. On clean viable shapes take the same menu at all members, using a fixed default on invalid shapes. Use the expression as a positive circuit even if the purported rails are wrong. On a bad component the OR is already true before the size check. On a clean nonsurviving component the conjunction vanishes. Thus **every** set really is a positive union of components. In particular conflict cannot be handled by freely assuming a negative guard.

For large clean viable components, (5) recovers the exact membership bits and their opposites for all the thresholds. At a matched position recover both signs of each gated permission by testing if the remaining bits reach $`h_j`$. One can multiplex the common matched weight first. The direct feasibility predicate now has both signs by binary elimination as in [the physical budget](../l3-projected-budget/budget.md#physical-circuit-cost). For clarity, give one binary variable per enabled column, constrain unavailable columns to zero, equate sums for each cell and label on each side and set the marked total to one. With at most $`O(P)`$ rows and columns this is an ordinary cubic circuit by row insertion. Pivot choices and all arithmetic use the two supplied rails. Use a single copy per candidate marked root and ignore the result when no match is certified.

## Soundness even with arbitrary other words

For every candidate request edge $e$ at a unit anchor, the following give *additional* answers at its boundary. In the first test one means the unit vector on $e$ is in the span of physical local differences. In the second, zero means that no coherent choice can use one there.

* For the **first**, require positive size at least $b$, the recovered clean flag, survival and a valid direct shape with its sole mark here. Require the zero star at every used tuple vertex, full even tree stars with other incidences zero at each used cell and unit interior, and both zero and the equality star for this request at the anchor. All these availability tests are positive given both shape rails. Require success at a matched weight or by the extra positive witness. Indeed take the supported coefficients. They are realized by differences from zero at tuple vertices. Fill the cell trees by the equalities of sums and fill the unit tree using the anchor equality. At each interior the needed even star is a difference from zero. Adding all these directions cancels every internal incidence in pairs, leaving just $e$. This remains sound on arbitrary surrounding lists.
* For the **second**, pass unconditionally on badness, any enabled anchor star with this request one and its unit incidence zero, an odd interior on this unit tree, or an enabled unmarked nonzero legal role here. Otherwise require survival. Given survival also pass for a small component, using the missing membership rails in (6) to test size less than $b$, or for an invalid shape or a mark elsewhere. On a large valid shape with the correct mark, pass unless a matched weight gives failure or an extra upper test rules out success. The implementation takes the OR of “no match” with “matched success”, then AND with the extra upper flag, all at the known index.

For the second test consider any coherent choice using one on the request, in the absence of the unconditional passes. The unit parity forces an odd sum of selected marked tuples. Every selected nonzero tuple here has this role. Each required logical edge now carries odd total to the other end, by summing all its even cell equations. There must be an opposite role using the edge. Uniqueness there forces all its selected nonzero tuples to use the same edges. Induct along the reachable component. Every reached role survives the pruning, and its selected tuples solve the labeled equations on any valid recovered shape. Thus this test never removes a coherent one. In particular no availability of the full parity list was assumed in proving necessity. The tests need different hypotheses in the two directions.

On any installed large attachment with an empty socket, badness and all unconditional passes at its request are absent, and survival fails. Otherwise the component is exactly the installed one by connectivity and pinning. Its shape and count are correct. The first test passes on covered successes, and the second fails on covered failures. Other detected structures, even in arbitrary exterior padding, cannot invalidate their global one-sided guarantees.

## Include the logarithmic tasks and the tree

Use the [two opposite certificates](../l3-opposite-cuts/branches.md#trees-with-small-attached-regions) at `c4c7c884caa1dfde94abc12269b81dd32fcefef0`. Here are the details needed to combine them with the new answers.

1. Use the [net sets](../l3-projected-budget/budget.md#cover-all-regions-without-determining-the-partition) of at most $`H\ell`$ ports for fixed $H$, restricted to guest vertices. There are $`O(P^{5/4})`$ sets. For each boundary edge ask whether the local difference spaces agree internally with just this edge one on the boundary, and whether the row affine hulls agree internally with this edge one and other exits free. The first gives a unit by cancellation, the second must pass for any coherent choice with this edge one. Each small installed piece lies inside such a set with its request exposed. Extra vertices offer zero. A successful solution extends by zero and failure precludes the second test since the other exits of the piece are pinned. The region omits the core source.
2. Both tests are increasing and have ordinary cubic circuits in the region size. Use $`w=\lfloor c\ell\rfloor`$ with a small fixed $c$ and the [shared shift](../l3-projected-budget/budget.md#physical-circuit-cost). The unary cuts of local weight plus $w$ times the test use at most $`P^{1/2}`$ cleared subsets per cut. To recall the recursion, below the width interval output zero and above it one. Inside, substitute for a missing sign the same test with that bit cleared and the upper end reduced by one, retaining the lower end. A true absent bit on a true input passes, and a present bit on a false input fails by downward closure. Gating by the weight extremes gives the cut, terminating at empty width. Append the other raw bits to these unary counts. At $`R=\lfloor|x|/w\rfloor`$ the threshold $`(R+1)w`$ gives each answer. This costs $`O(P^{7/2})`$ including all counts for at most $`O(P^{3/2})`$ answers.
3. Pool all certified units from both scales. Derive the unit on a new edge if a difference at a vertex uses it and all other edges of that difference are known units. Iterate for the edge count. For $A$ try every vertex as the source, requiring zero everywhere else and a source star whose ones all have derived units. The discrepancies then lie in the span of all embedded differences. Correcting them yields consistency in all row affine hulls, impossible on $V$ by cancellation of the common tables against odd charge.
4. Start with both values on every edge, deleting one wherever a necessary test failed. Retain a value only if on both sides there is a listed star using it with surviving other values. Iterate to stability within twice the edge count. For $B$ require nonempty value sets and compatible stars at every vertex. Every coherent witness survives. On an installed tree, compatible choices can be continued from the source down every branch, with a zero demand always feasible at an attachment. Any one-demand ruled impossible by our upper tests is excluded. Conversely at a successful choice every used edge is derivable towards the source from successful attached pieces, since each nonsource star used differs from zero by itself. These arguments prove the stated coverage, including the two separate sufficient conditions for the sweep. No agreement on untested gap words is needed.

## Joint price and scaling

Use the integer

```math
            J=R+\sum_D j_D,\qquad 0\le J=O(P/\ell+(m+1)/\beta).       \qquad (8)
```

All cuts are positive. From the exact sum split off $R$ by lower thresholds and use the omission test for the remaining unary bits. No NOT is needed after the exact flags. This calculation includes the full cost of guards. On the substitutions in [the reversal proof](fall.md#the-physical-word), the small component cannot contribute to **any** predicate (7) or the counted conflict. It has fewer than $b$ sockets, even at top. No exterior component sees a change, since its reach and pruning can never use a role crossing the pinned boundary, and tree tests on omitted edges are unchanged. Decreasing the carrier can only decrease each positive count. Thus $`J(y(f))\le J(x)+1`$ whenever $`\lambda\le w`$. For $`\lambda\le\ell`$ the increment is at most $`\lceil\ell/w\rceil`$, a constant for fixed scale. In (4) one may then replace $`2t'`$ in the required fall by $`(1+\lceil\ell/w\rceil)t'`$, using $`t'\le w`$ and (1)–(3).

For fixed $`\beta`$ the joint cost is $`O(P^4)`$. Indeed reach, roles, conflicts and absence recurrences take $`O(P^3)`$. Each of $`O(P)`$ roots gets at most $`O(P^3)`$ gates for shape, witnesses, matched weight, omissions and feasibility. Each root and each threshold gets at most $`O(P^2)`$ for an independent union count in (5). The total of unary summands is $`O(P)`$ so even individual omissions cost $`O(P^3)`$ jointly. Tree propagation costs $`O(P^2)`$. These are costs in the actual fixed alphabet, with large constant factors suppressed. In particular $`m=O(P/\ell)`$ gives just $`\ell-L+O(1)`$ NOTs for the covered restriction by one binary search of (8).

One may let the small size grow to $`C_*\ell X_0`$ for $`G_0=1+\log_2 X_0=o(\ell)`$, $`X_0\ge1`$. Use the [enlarged net price](../l3-row-mass/growth.md#uniform-prices) with $`w=\lfloor c\ell/G_0\rfloor`$. Its radius grows by $`O(\log X_0)`$, volume is at most $`H\ell X_0^\gamma`$ and $`w\log_2(eH\ell X_0^\gamma/w)\le\ell/2`$ for small enough fixed $c$. The same exponents work. Allow varying $`\beta`$ and $m$ with $`b`$ larger than all the small tasks and $`(m+1)/\beta=O(P)`$. Replace $`P/\ell`$ in (8) by $`P G_0/\ell`$. This extension describes certificate coverage. The original compensated tests use fixed $C$ and linear carriers.
