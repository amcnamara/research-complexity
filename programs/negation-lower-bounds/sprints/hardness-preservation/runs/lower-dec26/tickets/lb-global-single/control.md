# A total graph control with no useful single-orbit list

Write $`H,E,V,v,N,C`$ as in [the label projection](labels.md), with $`\ell=\lceil\log_2 V\rceil`$ and $`v=V-8\ell-2`$. Write $`F=\mathrm{HC}_v`$. The decoder $E$ is a table of $`\binom v2`$ invariant positive functions on the entire $V$-vertex edge cube, with joint price $`C=O(V^3)`$. It satisfies $`E(\pi H(x))=x`$ for any labelled $x$ and every host vertex permutation $`\pi`$. The labels of $x$ are part of the data.

## No restriction on the adversary

Use the following explicit increasing function on **all** host words.

```math
 J_V(g)=F(E(g)).
\qquad (12)
```

Every vertex permutation preserves $J_V$. Every edge variable is essential, since (12) is nonconstant by (10) and the vertex action is transitive on edges. This control has the same ordinary polynomial circuit feasibility as the smaller native family by composition and restriction. It agrees with $`\mathrm{HC}_V`$ on the full image of $H$ and all its relabellings. The outputs differ elsewhere in both directions.

* A clique of size $k+a$ with isolates is a native yes with maximum degree $`k+a-1\lt D`$. Equation (7) gives no tags, so (12) rejects.
* Partition the host as evenly as possible into $k+a-1$ parts and put in all cross edges. For large $V$ each part has at most three vertices, so every degree is at least $V-3$. Now $D=V-r-1$. Even omitting one column leaves enough neighbors for (7). All tests (8) pass at every vertex, all names (9) pass, and (12) accepts. The native clique size is one short.

If $`J_V(g)=1`$ and $`J_V(h)=0`$, some bit of $E(g)$ exceeds the corresponding bit of $E(h)$. Thus one of a **single list of polynomially many** globally invariant positive tests separates their orbits perfectly. The single-orbit game has value one at price $C$ for **every** length. The [two support bounds](labels.md#a-pure-forward-link-always-has-gap-one) apply verbatim on the entire control cube, by testing the decoded edge sets. No rare or inadmissible orbits are needed for the statement.

## The value for mixed lists

Write $`D_s(F,t)`$ for the minimum maximum directed gap of the [alternating game](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#averaging-the-alternating-game) with $t=2K-1$ links, using all positive tests. Add superscript $`\mathrm{inv}`$ for invariant functions only. One may require invariant laws without changing either value by averaging each marginal over the group. For every $s$ and $t$,

```math
 D_s(J_V,t)\ \le\ D_s(F,t)\ \le\ D^{\rm inv}_{s+C}(J_V,t)
    \ \le\ D_{s+C}(J_V,t).
\qquad (13)
```

For the first inequality push an optimal data list to uniform relabellings of $H(x)$ as in (11). For the second, given **any** control list, use its decoded words as the data list. These have exactly the required signs by (12). Every positive data test of price $s$ pulls back by $E$ to an invariant positive test at price $s+C$. Apply the same map at each position before taking maxima. Thus even the unrestricted mixed game for this control is as hard as the mixed game for the smaller native function up to polynomial price.

For ranks the same comparison is direct. A cheap data rank pulls back to a cheap invariant control rank. A control rank restricts via $H$ to a cheap data rank at the same capacity, since the inputs of $H$ are individual wires and constants. No assumption about ordinary circuit size or a selector for orbit representatives is involved.

## Concrete hard lists using just the clique promise

Here is a supply of mixed lists with polynomially growing $K$. It uses the [elementary promise lower bound](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/separator.md) with the same parameters and proof. No stronger sparse matching result is needed in this section. Use $`u=\lceil\log_2 v\rceil^{16}`$, $`p=\lfloor u^{1/4}\rfloor`$, $`l=\lfloor u^{1/16}\rfloor`$. The predicate $f$ for a $p$-clique on $u$ vertices has positive price greater than $`u^{l/8}`$, which exceeds every fixed power of $V$ eventually.

**One hard link.** For a nonconstant bit on $m$ inputs, if positive size exceeds $`Ls+2L^2`$ for $`L=\lceil8(2m+1)/\delta^2\rceil`$, there are yes and no laws $P,Q$ with $`d_s(P,Q)\lt\delta`$. Indeed, if all pairs of laws allowed a test attaining gap at least $`\delta`$, minimax on ordered yes/no word pairs versus tests gives one distribution of tests attaining this expected gap on every pair. The game depends only on the two marginals, and every pair of marginals can be coupled. Just as in [the pair amplification](support.md#from-one-bad-pair-to-a-cut-of-the-relation), $L$ samples have strictly positive total drop on every pair with positive probability. Threshold their count above its maximum on no words. This contradicts the price. This argument also applies to any two nonempty promise sets. Here take $`m=\binom u2`$ and $`s,\delta^{-1}`$ any polynomials in $N$.

**Many links.** Suppose an output has a positive projection realizing an OR of $K$ independent copies of a zero-rejecting bit with this pair. Use $K$ rounds. In round $i$ put independent draws from $Q$ in all earlier blocks, use $P$ and then $Q$ in block $i$, and leave later blocks zero. Each round gives a yes and a no. On the forward link condition on the earlier blocks. Every test becomes a test at the same price on the active input, so its gap is at most $`d_s(P,Q)`$. At the next link preserve all previously drawn no blocks and replace a zero block by a yes. This is an increasing coupling with directed gap zero. Its starting law is precisely the preceding no law. Uniform vertex relabelling of the resulting graph marginals cannot increase any maximum gap.

**An elementary projection.** Use the [selector construction](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md#one-finite-restriction) with the following compatibility graph in place of matching. Give each of the $`h=\binom p2`$ pairs of positions $`i\lt j`$ a class of $m$ leaves. A leaf prescribes two data vertices $`z\lt w`$ at those positions and reads the edge $`x_{zw}`$. Put an edge between different classes exactly for assignments that agree on shared positions and are strictly increasing in position on their combined domain. A clique of size $h$ takes one leaf per class and gives one strictly increasing assignment of all positions. Its flags are all present exactly for a $p$-clique. Conversely every such clique gives the required leaves. The panel has $e=hm$ leaves.

Use $`\lfloor v/4\rfloor`$ independent selectors, $`\lfloor v/(4e)\rfloor`$ mutually nonadjacent panels of this kind (no edges across panels), and $`k-h-1`$ fillers joined to each other, selectors and panels. Add isolates to reach $v$. These counts fit since selectors and panels occupy at most $`\lfloor v/2\rfloor`$ vertices in total. A selector-to-leaf edge reads that leaf's flag in the data block for that selector and panel. Repetition of a flag within a block costs no gates. The caps of one selector, $h$ leaves and $k-h-1$ fillers sum to $k$, so a passing clique is forced to use one entire block as claimed. There are

```math
 K_0=\lfloor v/4\rfloor\lfloor v/(4e)\rfloor
    =\Theta\!\left(\frac{N}{(\log N)^{40}}\right)
\qquad (14)
```

independent blocks. For any fixed schedule $`1\le K\le K_0`$ set excess blocks to zero. All conclusions hold for all sufficiently large $V$ at every requested polynomial price and inverse polynomial margin.

The resulting invariant lists are hard on ordinary native HC at order $v$. Pushing through (11) gives equally long invariant lists on the restricted orbits at order $V$ for **native HC itself**. The very same lists work for $J_V$ with **unrestricted** orbits. They cannot be replaced by single-orbit lists on the restricted domain or anywhere for $J_V$. This disproves a general implication even with full vertex symmetry and all edges essential. For native HC alone, alternate lists outside the domain remain possible. No larger native negation lower bound is inferred.

## Checks

From this directory run `python3 -B rounds.py`. [The checks](rounds.py) verify both off-image examples at seven orders, enumerate the 19 complete compatibility tuples across three small panels, and compare the induced predicates on 2,112 data words. The decoder is imported from [labels.py](labels.py). The lower bound and the argument on growing lists are mathematical deductions.
