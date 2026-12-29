# Many independent controls in one region of large treewidth

**PRIOR · compare · candidate.** The [lower test with arbitrary NOT producers](channels.md#lower-test-with-arbitrary-not-producers) loses the length of a path per control. One can remove most of this loss. Even allowing an arbitrary fixed power of $`\ell=\log_2 P`$ in the treewidth of the ambiguity allowed within **one** alternative, a small number of persistent alternatives requires

```math
 k\ \ge\ \ell-2\log_2 L-\log_2(1+d+\log_2 J)-O(1),\qquad L=\log_2\ell .\qquad (1)
```

Here $k$ counts all physical NOT gates. Use the [fixed graph, singleton charge, costs and direct installation](regions.md#fixed-installation) and the original induced packing premise. All positive test words lie in $`U\cap Q\cap Z`$, even with the [two-edge bound on one-runs](paths.md#a-supplier-on-the-fixed-host). The result restricts how an actual receiver may work on them. There is no assumption that every correct decision admits the representation. No new unrestricted NOT lower bound follows.

## Exact restriction and scale

Fix $`T=\lceil\ell^C\rceil`$ for any fixed $`C\ge1`$. On the test below let there be at most $J$ accepting channels per NOT transcript. For comparable words with the same transcript, require acceptance of each channel and the permissions it retains to persist upwards, as in [the switch test](channels.md#what-a-named-alternative-means). It suffices to impose this on accepted lower words. The sets can be implicit. All internal bits of a physical circuit, after fixing the NOT outputs, have the required monotonicity. Every test word needs some accepting channel admitting a feasible sublist of the actual permissions on each installed block. Either row feasibility or the odd marginal model suffices.

At acceptance, within each block consider all sites with at least two retained tuple positions, with the edges of the socket graph on them. Require treewidth at most $T$ in all but at most $d$ blocks **per accepting channel**. Even a global guarantee of no more than $d$ disjoint subgraphs of larger treewidth suffices. No bounds are imposed on lists at nonaccepting channels, communication, depths, the gate fan-out or raw ports accessed by a producer. The result applies after arbitrary redesign subject to this property. We may take $`1+d+\log_2 J`$ polylogarithmic in $P$. More generally the proof needs this quantity rounded down to be no larger than the number of blocks below.

For $`1+d+\log_2 J=O(\sqrt\ell/L^2)`$, (1) reaches $`\ell-L/2-O(1)`$, **even for this growing treewidth**. For instance both $d$ and $`\log_2 J`$ can have order $`\ell^{1/3}`$. At bounded $J,d$ it leaves $`2\log_2 L+O(1)`$ to the constant-gap lower target. These exclusions hold at $P^8$ and at any fixed degree, on all sufficiently large orders. They concern arbitrary shared NOT producers under a restriction on how local choices are combined. A polynomial number of channels with no tighter bound on the exponent in $J$ is still outside this improvement. For a selector constant on raw intervals the [earlier monotone obstruction](channels.md#a-growing-width-forces-many-names) applies even with polynomially many channels.

## A sparse family of constraints

The starting point is the [simple parity example of Sipser and Spielman, p. 4 of the PDF](https://www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf#page=4). Here we need expansion of the changing variables **after** local checks are implemented on trees. The next argument supplies this fact separately.

Take even $n$ sufficiently large. Independently give each of $n$ binary variables four distinct uniformly chosen neighbors among $n/2$ check sites, each requiring even parity of all its incident variables. There is an absolute $`\alpha\gt0`$ such that one choice has more than $`5s/2`$ different neighboring checks for every set of $`1\le s\le\alpha n`$ variables. Indeed with $`b=\lfloor5s/2\rfloor`$ the union bound for size $s$ is at most

```math
 \binom ns\binom{n/2}b(2b/n)^{4s}\le (C_1\sqrt{s/n})^s
```

for a fixed constant $`C_1`$, using $`2s\le b\le5s/2`$. Choose $`\alpha`$ small enough that $`C_1\sqrt\alpha\lt1/2`$. The sum is then less than one. At least twice the neighbor count minus $4s$ checks have exactly one incident variable in the set, hence more than $s$ such checks. Repeated random choices at query time are unnecessary.

The solution subspace has dimension at least $n/2$. Select $n/2$ coordinate functionals independent on that subspace, possible because all coordinate functionals span its dual. **Every** assignment to the selected coordinates extends. Give these variables unary permissions controlling whether each value is allowed, with one or both values enabled independently at each control. Other variables can take either value. Replace occurrences by equality trees and checks by even parity trees with degrees at most three. Omit empty checks and use unary zero at a check of arity one. This costs $O(n)$ sites and wires even without a degree bound at the original checks.

## Every nonzero difference needs large treewidth

Implement by [signed subdivisions](paths.md#make-long-wires-carry-short-runs). Preinsert at least three internal sites per wire. Keep unused incidences zero. At each control the two allowable profiles differ and every other list at a used site is a fixed binary affine relation. Every completion of the controls gives a coherent solution with one-edges in paths of length at most two. Conversely, even if a retained sublist fails to be affine, an odd sum of its tuples at a site belongs to the **original affine list**. Matching the one-marginals gives a decoded solution of all the equations obeying the controls.

Take any two such solutions differing on a control. Their difference cancels all the signs. Let $D'$ be the nonempty set of changed original variables. It has more than $`\alpha n`$ elements, since a smaller set has a check touching it once. Inside each parity tree the changed wires pair up incident changes. In fact each node has difference degree zero or two and a tree has no circuit. Inside each changed variable's equality tree all its incidences change. The graph of sites where the two local solutions differ therefore has as a minor a multigraph $H$ on $D'$. Contract the changed variable trees and suppress the disjoint paths through the checks and their wires. Each changed variable has degree four in $H$, including multiplicity. For every nonempty $`S\subseteq D'`$ of size at most $`\alpha n`$, each check with exactly one neighbor in $S$ contributes an edge leaving $S$. So more than $`|S|`$ edges leave it.

This implies treewidth $`\Omega(n)`$ even though the expansion estimate only concerns small sides. If the treewidth is $b$, use a balancing bag of size at most $b+1$ on every remaining component with more than $`\alpha n`$ vertices. As in [the single-control argument](channels.md#a-variant-with-large-treewidth), each child has at most half its parent's order. At most $`\lceil1/\alpha\rceil`$ bags occur at any round and at most $`1+\lceil\log_2(1/\alpha)\rceil`$ rounds are needed. Let $R$ be the total number of removed vertices. Each remaining component sends at least its order in edges to the removed vertices. Thus $`4R\ge |D'|-R`$ and $`b+1=\Omega(n)`$. Parallel edges do not change treewidth. Contraction and deletion cannot increase it, so the differing-site graph has at least this width.

In particular, if two words force different control bits in this block and a common channel persists from both to an upper word, then the retained permissions at that upper word are ambiguous on a subgraph of treewidth $`\Omega(n)`$. Use the two compatible choices on the lower words. Different local tuples force two retained positions at the upper word. For odd choices, differing one-marginals are likewise impossible if the union of the two retained lists at that site has only one position. This implication holds regardless of how the other free controls are resolved, even if selected adversarially and jointly across all blocks.

## Pack once and test the NOT inputs

Choose even $`n=\Theta(T)`$ with multiplier large enough that the preceding width exceeds $T$. Use the original induced packing premise at

```math
 B=\left\lceil C_2 n\log_2^2 n\right\rceil
```

owners, with $`C_2`$ a sufficiently large fixed constant. This exceeds the logarithmic minimum and is sublinear. Take $`m=\Theta(P/B)`$ disjoint expanding blocks. Their socket graphs are expanding by [cycle rounding](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-band/placement.md). Route a separate copy of the pre-subdivided constraint graph in each by the [elementary lemma](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#elementary-routing-bound-used-in-1). The condition is $`O(n)\le c B/\log_2^2 B`$, which holds by the choice of multiplier. Use the original all-owner installation once. At used sockets impose zero on every unused incidence, including interblock links. At all remaining sockets permit the zero tuple. Every control setting gives a direct positive in $Z$, so only positive duty in the residual is being used. This lower test does not freeze the raw weight.

List the selected controls in cyclic block order, one per block per round for $n/2$ rounds. Split the list into batches of

```math
 h=1+d+\lfloor\log_2 J\rfloor
```

controls, ignoring a possible short final batch. If $`h\le m`$, every batch has different blocks even across a round boundary. Start with all controls open. At a batch consider all $2^h$ children fixing it and leaving previous choices intact. If their NOT input words all tie the parent's, every chosen accepting channel persists to the parent. For a given channel its accepted children must all agree on each newly fixed bit except in the parent's at most $d$ exceptional blocks. Otherwise the preceding width conclusion contradicts acceptance. Thus the channels cover at most $`J2^d\lt2^h`$ children. One child must have a strictly smaller word, by the [topological first-difference argument](channels.md#lower-test-with-arbitrary-not-producers). Continue from it. This gives

```math
 2^k\ge1+\left\lfloor\frac{mn}{2h}\right\rfloor,\qquad
 mn=\Theta(P/L^2).
```

This proves (1). With the separate [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) premise, take $`B=\lceil C_2 n\log_2 n\rceil`$ and pass to subdivisions by taking medians. No free padding capacity is needed. Then $`mn=\Theta(P/L)`$ and (1) loses only $`\log_2 L`$ instead of $`2\log_2 L`$ in the routing term. These are two versions of one exclusion.

**Equal-cost control.** Even if controls may be empty, on this installed restriction the exact decision is just the conjunction that every control is nonempty. Every assignment to the selected coordinates extends and an empty control contradicts mandatory odd total. The computation costs at most $mn$ binary gates and zero NOTs. In particular the difference bound concerns compatible thinnings through the transcript, even ones that keep very large correlated sets of candidate tuples. Simple surjectivity of a projection can remove the entire need for thinning at decision time. This control has no guarantee on arbitrary changes of the hardwired relations and supplies no unrestricted separator.

## Checks

Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/changes.py`. The [finite test](changes.py) uses sixteen sites, with four incidences per site to rows, columns and two diagonal families on a torus. It checks 128 solutions, seven independent coordinates, all 16,384 control lists including empty ones, and 13,824 small cuts after pairing. The separate schedule control checks 54,400 batches. This diagram tests the small-set count through size three and differs from the random asymptotic construction in check count. [Batches.lean](Batches.lean) proves the channel capacity from agreement off the exceptional coordinates, the strict drop given persistence on ties and the numerical chain bound. Use the [pinned toolchain](regions.md#checks) with `Batches.lean` in place of `Guard.lean`. The first two reports contain only `propext`, `Classical.choice` and `Quot.sound`. The last contains only `propext` and `Quot.sound`. The routing, probability, width, persistence hypotheses and their use for physical NOTs are hand arguments. The local signed-wire facts are checked in [Runs.lean](Runs.lean). No theorem about hard computation of general constraint systems is assumed.
