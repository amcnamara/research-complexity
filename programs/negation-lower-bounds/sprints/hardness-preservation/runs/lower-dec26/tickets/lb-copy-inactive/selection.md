# One tester-selected word can already force the product

This strengthens [the exchange (12)](repair.md). On the **same separated family** for which [the checker](sound.md) succeeds with its own programs, there is another choice of one ordinary word per system that forces a full product on smaller sides. The choice can be fixed before seeing the tested function. The only freedom needed on the positive side is in the discarded inputs for **one** system. On the negative side all discarded inputs can be high.

## Statement

Use the [same parameters and separated paths](separation.md), $`k=\lfloor\delta h/(2b)\rfloor`$, and choose any fixed graph $E$ of $`O_\delta(hD_0^6)`$ forbidden pairs on all sites, including the empty graph. For a system in any $k$ copies, each path's own endpoints must avoid $E$. Give the tester the choice of just **one** realization of the logical product of endpoint disjunctions per system, valid on the whole retained site cube. There exists such a choice for which the following tests suffice on an increasing Boolean answer $G$.

* On one system, accept with a fixed choice of one high endpoint per path, all other retained sites low, and **arbitrary accepting assignments** on the other copies.
* On each of a prescribed list of other systems, reject with one specified pair low, every other retained site high and all discarded inputs high.

There is one wire and constant restriction, independent of the input values, giving

```math
G\big|_{\mathrm{pins}}=\bigwedge_{i=1}^{T} F_{b'}(y_i),
\qquad
T=t-k-o(t),\qquad
b'=C\lfloor r/K\rfloor^2=\Theta(b).
\qquad (18)
```

For empty $E$ take $`T=t-k`$. The number of **different systems needed is polynomial** in $h$. The positive system can have exponentially many discarded assignments. Each negative system exchanges just **one path and one copy** from the positive system. Every copy retained in any of these systems can be required to contain a path. The word of a retained copy can depend on which other copies are present. [A local choice](local.md) removes this dependence using the original disjoint paths without the extra box condition.

## Availability in individual copies

Call a copy good if it has at most $`nD_0^7`$ internally forbidden pairs. At most $`O_\delta(h/(nD_0))=o(t)`$ copies are lost. In any good copy, for any fixed $A$, we can choose up to $`\lceil A n J^3/D_0\rceil`$ separated allowed paths for all large $h$. Indeed [the selection proof](separation.md#selecting-the-systems-after-the-restriction) works within this copy with every site free. Coincidence or a forbidden pair costs at most $`(1+2D_0^7)(1/n+D_0^{-8})=o(1)`$. Visiting boxes already in use costs $`O_A(J^7/D_0)`$, and (11) and the dilation work unchanged. One can avoid even a further fixed number of boxes by the same estimate.

Use the [repair embedding](repair.md#embedding-with-two-sites-available) with the two endpoints of **any** one such allowed path. For nonadjacent endpoints $v,w$, the first root at $v$ has its direct bridge through the site labels at $v$. To reach $w$, add a forward and a reverse track along the path with two private indices per point, loops allowed. Travel out to the first site label at $w$ and back from its second label to the second root at $v$. No other track entrances or exits are present. Ignoring loops, the tracks have only their indicated directions. Thus any traversal from root to root uses one of the two sites. The rest of the argument for (13) is unchanged. Even with both trees, both site labels and the tracks this takes at most $`14+2+2+2`$ indices per point.

## The missing path specifies a maximal negative

Increase the fixed $K$ if necessary so that $`3b'\le b/4`$. The set $Z$ of maximal rejecting words of the smaller matching graph has size

```math
|Z|\le 2^{3b'}\le h^{1/4}=o(k).
```

Select $k$ good dummy copies. Assign a distinct dummy $`d(z)`$ to each $`z\in Z`$. Give these dummies just one path each. Fill out exactly $m$ paths on the other dummies as evenly as possible. This is feasible by the preceding availability bound since $`m/k\to\infty`$ and $`m/k=O_\delta(n J^3/D_0)`$. Choose the [ordinary regional pins](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups) throughout these dummies. This is the positive system.

In every remaining good copy $i$ fix an allowed repair path and the embedding. For each pair $`(i,z)`$ remove $`d(z)`$ with its unique path and insert $i$ with its repair path. The **set of endpoint pairs alone** specifies $i$ and $z$. Give the common dummies exactly the same ordinary words as before. In $i$ take the ordinary flags of the embedding at the particular smaller word $z$. By (13) they give the required disjunction on the full site cube. This rule never gives two words to one system. It can be completed on all remaining systems by the ordinary regional construction.

Take a single substitution. Put every dummy at its prescribed word with all sites high. Put every other good copy at the embedding of its independent variable $`y_i`$, with both repair sites low and all others high. Pin the nongood copies high.

* When all $`y_i`$ accept, the nondummies accept. Use these very fills on the positive system, lowering only the dummy sites to their designated positive setting. This gives an accepted input below the substitution.
* If $`y_i`$ rejects, choose $`z\in Z`$ above it and use system $`(i,z)`$. Increase the embedded word to $z$, set the removed dummy and all other discarded copies high, and leave the common dummies where they were. This is the specified rejected input above the substitution. In particular **only** $i$ has a pair low.

Monotonicity proves (18). The words in the test and the substitution can all be fixed as described before $G$ is supplied. The selection of a comparison input may depend on $y$. The physical graph and the map $P$ do not. The charge in [the accepting trace lemma](traces.md#consequence-of-testing-every-realization) and the [earlier sparse cut tests](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/avoid.md#choice-of-tests) now also apply to this recovered full product, the latter at the corresponding smaller scale. The density is still constant, with $`Tb'=\Theta_\delta(h)`$.

Only the retained **ordinary** words need be compared to the [sparse baseline](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md). Relative to the loops baseline on those copies, each realization changes at most $`O(mL+b)=O(mJ)`$ flags. A single inserted embedding can cost $`3b`$ changes. There is no analogous sparsity requirement on the positive discarded fills.
