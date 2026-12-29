# Charging all the choices on the same input

Use the [test family and fixed comparison](joint.md#model-and-quantified-test). The survival proof even allows enormous lists of tests independently of how one implements them. Here is a physical subfamily with growing joint scopes, conditionings, numbers of systems, overlaps and ranks. It has enough room for the original pair and a further residual call. The proof confers no free computation of the witnesses of [the lower test](joint.md).

## A repeated positive test

Fix a table catalogue of $n$ subsets of at most $w$ physical vertices each, including all singletons. An entry is one assignment of stars on a table. Initialize it by requiring its enabled raw bits and checking equality on every internal edge. No entry is supplied as advice. Also fix a collection of tests. Each specifies the following.

* One table $S$ to condition on. Allow the empty table.
* Overlapping scopes $Q$ covering all vertices. The table $`S\cup Q`$ must be present for every scope. A chosen assignment on $Q$ is allowed exactly when its union with the conditioning is still present there. A single star per vertex is used throughout the test, including the conditioning.
* A tree decomposition of the scope graph with at most $w$ vertices per bag, and at most $r$ binary mask sums required to vanish. The decomposition and masks are fixed circuit design, not recovered from the input. Include all variants with up to two appended edge equalities, paying for every copy.

For each assignment to $S$, require success of every designated test and variant for that conditioning table. Different tests can use different extensions. Clear failing entries simultaneously, retaining all previous requirements. Allow later tests to use these refined tables. There are at most $`n16^w`$ entries and hence at most that many rounds until stable. Use nonemptiness of every final table as the positive output $`B_{\rm joint}`$. A coherent row supplies its own projection in every table and survives every rule. Thus $`B_{\rm joint}|_U=1`$. By [the common choice proof](joint.md#one-choice-of-free-edges-against-all-systems), every $`\mathcal A(I)`$ survives at every stage on the constructed product, so $`B_{\rm joint}=1`$ also on all of its negatives. The same placement works for every variant. It may depend on the whole original test catalogue.

## One positive circuit

For a fixed conditioning and one variant, root the tree. Assign each scope to a bag containing it. A clique has such a bag because the subtrees of its vertices intersect pairwise, so the deepest root among those subtrees belongs to them all. Assign each vertex to one of its bags to pay its contribution to the $`r+2`$ mask bits **once**. This contribution is the sum of its selected incidences in each mask. All contributions at a specified bag assignment are constants.

For each bag assignment and each possible partial sum keep a bit for feasibility in the rooted subtree. Test the assigned scopes and conditioning using the given table entries or raw bits, ignoring incompatible assignments. Start the sum at the contribution of the vertices assigned to that bag. Send a child message by OR over assignments with the same intersection and same sum. Thus reading it at a parent assignment requires only its intersection. Combine children one at a time. For a chosen output sum OR over pairs with that sum, ANDing the two input bits. Agreement is exact by the connected subtrees of shared vertices. At the root take the OR at zero sum. This is simultaneous existence, with no separate assignment chosen for each parity equation.

Write $D$ for the total number of bags, scopes, scope incidences and vertex occurrences across the designs before the appended variants, including a charge of at least $v$ per test. For each scope and assignment the index of the requested table bit is predetermined. Empty conjunctions and disjunctions use constants. The total binary cost for all designs for one choice of conditioning per design, one variant each, is

```math
 O(D\,16^w\,4^{r+2}).
```

Indeed each assignment and sum is ORed into one message entry, and a binary sum update processes $`4^{r+2}`$ ordered pairs. Every child-to-parent message is shared at the parent across all compatible assignments. The raw branching count, interleaving of tests and repeated use of a table produce no additional inversion gates.

Pay up to $`16^w`$ conditionings, $`O(P^2)`$ variants per design, and $`n16^w`$ simultaneous rounds. Including the tests on all previous entries costs

```math
 O\!\left(n(w+1)16^w+n16^w\left(n16^w+P^2D\,16^{2w}4^{r+2}\right)\right).
 \qquad (3)
```

For an empty collection the first term still initializes all tables. Table survival ANDs and final nonemptiness fit this bound. In particular take

```math
 n,D\le P^2,\qquad w=\lfloor\ell/16\rfloor,\qquad r=\lfloor\ell/8\rfloor .
```

The cost is $`O(P^7)`$ with **zero** NOTs since $`16^{3w}4^r\le P`$. This permits, for instance, many distinct trees of growing bags with overlapping parent and child scopes, growing conditioning and simultaneous global parity ranks. For placements of the $`O(P)`$ sites into a chain of consecutive groups of $`\lfloor w/4\rfloor`$ vertices each, take scopes of consecutive pairs of groups, a conditioning set of that same order and any $r$ masks. The scope graph fits the indicated bags and the sizes $`n,D`$ allow at least $`\lfloor P/\ell\rfloor`$ such designs together for large $P$, with a sufficiently small multiplier if needed.

## Transfer to the actual residual

The [earlier pair](../l3-minimal-faces/components.md#shared-selector) at `45f4869a5013715a7aecdc9394ceb1c606f47e94` computes $`A^\dagger,B_*`$ on the same raw inputs using $`O(P^7)`$ gates with common rank range $`m_R=O(P/\ell)`$ and $`k_0=\lceil\log_2 m_R\rceil=\ell-L+O(1)`$ NOTs at the stated cutoff of the component count. It has $`A^\dagger|_V=0`$ and $`B_*|_U=1`$. Conjoin $`B_{\rm joint}`$ to $`B_*`$ once. The new disagreement is a subset of $`Z^\dagger`$ and still contains the entire hard product. The [receiver](../l3-minimal-faces/receiver.md) still applies since the extension is positive on the raw inputs. Alternatively use [the reviewed joint price](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1` with the actual additive positive cost. For a raw circuit $G$ with $u$ binary gates and $`k\le\lceil\ell\rceil`$ NOTs only required on the new disagreement, put $`h=\max(k,k_0)`$ and $`d=\lceil\log_2(h+1)\rceil`$. One answer

```math
 A^\dagger\lor(B_*\land B_{\rm joint}\land G)
```

costs at most $`h+3`$ NOTs and $`(2d+3)u+O(P^7)`$ total. The extra gates are built once. Thus $`u+k=o(P^8/L)`$ would transfer either upper coefficient at the literal cap. A bare $`P^8`$ bound on $G$ would suffice at every fixed larger degree. The test alone has not provided $G$.

Conversely the common product inside the new disagreement retains $`M=\Theta(P/\ell)`$ independent $`T=2T_0`$ tasks with all permissions. Under the three lower premises use the [middle boundary comparison](../l3-product/product.md#the-map-and-constants) and [conditional step argument](../l3-minimal-faces/residual.md#order-of-choices-and-the-midpoint). Every comparison input, including every tested internal column, stays on this product. The guard at the maximal column transcript is still charged on the one actual circuit. Thus $`m=\Omega(P/\ell)`$ strict decreases are available simultaneously on the same permitted faces after selecting the rows for that circuit and order. The score with $`j=0`$ and $`W=\alpha=1`$ gives $`k\ge\ell-L-O(1)`$ at $`P^8`$. There is no new prefix gain. This is survival of an entire hard product under the tests, irrespective of whether a circuit can discard the tests or solve these products by a different computation.
