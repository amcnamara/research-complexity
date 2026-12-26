# The tester can choose words separately in each copy

Here we use the original [family of disjoint paths](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md) without imposing separation into boxes. Under that convention (18) holds even with **one fixed local rule per copy**. Given just its local endpoint pairs, the rule returns one ordinary word. It never reads the other copies, the retained set, discarded fills, or site values. The tester fixes these rules before seeing $G$. In particular the missing dummy in [the first version](selection.md#the-missing-path-specifies-a-maximal-negative) need not convey any information.

Use the same good copies and any fixed sparse global exclusion $E$ as in [the statement of (18)](selection.md#statement). Below we enlarge $K$ by at most another constant factor. The positive tests still need arbitrary accepting discarded assignments only on one system. The negative tests use all discarded flags high.

## Many local systems avoiding the forbidden pairs

Fix one repair path in a good copy and avoid it completely. For some fixed $`\gamma\gt0`$ there are at least $`2^{\gamma n}`$ distinct **sets of endpoint pairs** of

```math
q=\left\lfloor\frac{\alpha n}{4096(L+1)}\right\rfloor
\qquad (19)
```

additional disjoint allowed paths in this copy, where $`\alpha=1/48`$ is the [unit graph expansion bound](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sections.md#find-distant-pairs-before-specifying-the-controls).

To see this, grow an ordered list. Delete the fixed path and all earlier paths. At most $`(q+1)(L+1)\le\alpha n/1024`$ vertices are gone eventually. Use the [pruning and level set estimates](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/assembly.md#finding-a-pair-even-after-earlier-regions-have-been-used) as in [the sparse exclusion test](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/avoid.md#walk-estimate) with density parameter one. Pruning can be done afresh each time. It leaves $`N\ge7n/8`$ vertices. The lazy walk for $L$ steps from a uniform start has each transition probability at most $`1/N+D_0^{-8}`$ for the same sufficiently large length constant. The chance of a coincident or forbidden endpoint pair is at most

```math
(1+2n D_0^7/N)(1/N+D_0^{-8})=o(1).
```

Each unordered pair has probability at most $`2(1/N+D_0^{-8})/N`$. Thus at least $`c_1 nD_0^8`$ distinct pairs are available, for an absolute $`c_1\gt0`$. Choose one simple path per option by erasing loops and making all ties deterministic given the earlier ordered pairs. Counting lists and forgetting order now gives at least

```math
(c_1 nD_0^8)^q/q!\ \ge\ (c_1D_0^8)^q\ \ge\ 2^{\gamma n}
```

sets, since $`q=\Theta(n/J)`$ and $`\log_2 D_0=J`$. Different lists for the same set cost at most $`q!`$ because the paths were fixed given the ordered pairs. There is no multiplication by the number of walks for a pair.

Choose $K$ so that $`3b'\le\gamma n`$. For each nondummy good copy fix an injection from the maximal negatives $Z$ to these local pair sets. Write $`U_i(z)`$ for the selected set and keep its paths. This use of long paths allows a sparse exclusion to forbid **all** adjacent endpoint pairs.

## A common lower assignment in a variable copy

The ordinary flags for different sets must all be above the **same** substitution at the appropriate $`y_i\le z`$. Merely changing the program from one pair set to another need not have this property.

Reserve the [two-site repair construction](selection.md#availability-in-individual-copies) and its own labels. At all sites other than its two endpoints, use three local labels $`R_v,A_v,B_v`$, with $`A_v\to B_v`$ the designated site. Give $`A_v,B_v`$ loops and pin $`R_v\to A_v`$ and $`B_v\to R_v`$ high. Start with the $`R_v`$ loop **absent**. Give two further private labels per point loops for later use as forward and return tracks. Apart from the two repair endpoints, every site in this component is individually compulsory. These labels are separate from the two trees and the embedded graph, even on the interior points of the repair path. There is room since $`B_*\gt 2^{300}`$ by [the original counts](flags.md#free-flags-in-a-realization).

In the common substitution all individually compulsory sites are high, the two repair sites are low, and the embedded flags read $`y_i`$. Thus this copy accepts exactly for $`F_{b'}(y_i)=1`$.

To realize the local word for $z$, set the embedded flags to $z$ and **only add** ordinary edges to the site components as follows.

1. Orient each of the $q$ paths of $`U_i(z)`$. Add loops at every $R$ except its $q$ starting labels.
2. From a starting label $`R_u`$ lead the forward track along its path to $`A_v`$ at the last site. From $`B_v`$ lead the return track to $`R_u`$. These are stays or unit moves with private indices as in [the regional construction](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups). All site edges remain free.

Either high endpoint suffices for the starting label's cycle. If both are low, neither $`A_u`$ nor $`A_v`$ can move off its loop. The two routes from $`R_u`$ terminate at these labels, so there is no cycle covering it. The original local edges at $`R_v`$ cause no escape, and $`R_v`$ can take its newly enabled loop when bypassed. Interior sites cannot enter a track. The components give exactly the $q$ pair tests and, independently, the repair pair from (13) on the full site cube. As before all split interiors and padding are high and no other colored edges are used.

## One local rule and the comparison

Give one fixed dummy $`q+1`$ paths and the remaining $`k-1`$ dummies a total of $`m-q-1`$ paths. The first choice is possible by (19) plus a fixed path. The others can even be separated by [the per-copy bound](selection.md#availability-in-individual-copies), since $`q=o(m)`$. Use only ordinary regional pins for the dummies. On any variable copy the special local words are indexed by the repair pair together with $`U_i(z)`$. These uniquely determine $z$ by construction. Complete the local rule on all other realizable pair sets by selecting ordinary regional realizations. Only the endpoint sets matter to the Boolean tests.

Use the common substitution above with dummy sites high and bad copies high. If all $`y_i`$ accept, use the positive dummy test with these accepting fills. If $`y_i`$ rejects, increase it to a maximal negative $z$, exchange the fixed dummy for $i$, and use $`U_i(z)`$ and the repair pair there. Every change to the ordinary edges of $i$ is an increase. Set all sites except the repair pair high, and all discarded inputs high. This gives the tested rejection above the substitution. There are exactly $m$ paths both times. The two comparisons prove (18) for this one local rule.

Even if completed on **all** systems of the original family, the ordinary controls within each retained set differ from the loops baseline in only $`O(mJ)`$ positions. Each special copy costs at most $`3b=O(qJ)`$ changes, and consumes $`q+1`$ paths. Other copies pay constant cost per path vertex. This still permits unrestricted changes in the accepting discarded inputs at the positive test.

The checker for [separated systems](sound.md) uses a local rule too. Its box hypothesis is unavailable in (19). There are only $`O(n/J^2)`$ boxes per copy, fewer than $q$ eventually. This calculation makes no claim about a **designer's** choice of a local rule on all systems.
