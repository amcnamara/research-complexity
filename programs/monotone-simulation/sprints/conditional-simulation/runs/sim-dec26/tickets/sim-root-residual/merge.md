# Charging the surviving physical projections at successive unions

Use the fixed K3 premises and [complete joint rows](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/result.md#setting-and-quantifiers) of ROOT at `e7b7be778`. Assume ordinary size $`n^A`$ at all sufficiently large lengths, $`A\ge1`$, and the additional common polynomial positive supplier at $`r=\Theta(L)`$, $`s=r-1`$, $`L=\log_2 n`$. Write $`\ell=\log_2 L`$, $`\tau=\log_2\ell`$, $`\lambda=\log_2\log_2 m=\tau+O(1)`$. The number of blocks is $`B=O_\eta(L)`$ for fixed $`0\lt\eta\lt1/2`$. Only sets of whole blocks of the physical terminal $V$ are projected. All statements below are about nonuniform size. The positive gates receive no advice depending on the data row.

## Counting after the two numerical tests

Fix one context with all its labels. The actual positive and negative domains are $`\mathcal P,\mathcal N`$. An ordinary polynomial subclass $`\mathcal A\subseteq\mathcal P`$ may be specified, using the whole class by default. A true terminal is an inclusion-minimal true subset of the fresh terminal. A negative uses its full fresh terminal. Write $`a_j,b_j`$ for their fixed block counts, $`g_j=b_j-a_j\ge0`$, $`g=\sum_j g_j\le s`$. Fix constants $`C,D,J_0,\alpha\gt0`$ and a fixed integer $`q\ge2`$. Put

```math
 M=\lceil n^C\rceil,\quad e=\lfloor DL\rfloor,\quad K=\lceil n^{J_0}\rceil,\quad\space
 d=\lfloor\alpha L/\lambda\rfloor .
 \qquad (1)
```

For block set $S$ use all projection words $z$ with the positive counts there. The positive class at $z$ consists of all rows of $`\mathcal A`$ with $`V|_S=z`$. The negative class there consists of all actual negatives with $`z\subseteq V|_S`$. The latter has **no** further count cutoff. This is intentional since we will see a pair of exact values before bounding the number of their unions. The residuals in those two classes are the respective words $`V|_{\bar S}`$.

Call a projection large if all the following hold.

1. The gap on the remaining blocks $`g-g_S`$ exceeds $d$, where $`g_S=\sum_{j\in S}g_j`$.
2. On each side there are more than $K$ distinct residual words from the specified class at mutual Hamming distances greater than $e$.

For a fixed negative $y$ write

```math
 F_S(y)=\{z\subseteq V(y)|_S:\ z\text{ has the prescribed counts and is large}\}.
 \qquad (2)
```

The packings are taken in the full indicated domains. They need not have positive probability. We use the two complete classes just specified throughout, without choosing subclasses separately at each node. Restriction of a member of $`F_S(y)`$ to a smaller block set is still large. The observed gap decreases and the same two packings continue to work. In particular $`F_{[B]}(y)`$ is empty.

A tree has the blocks as its leaves and groups between two and $q$ disjoint children per internal node, using their union as label. For the particular negative $y$ call it affordable if **every** node label $S$ satisfies $`|F_S(y)|\le M`$. There is no requirement on the count of structural candidates before the two tests at a union.

**Claim.** There is one polynomial positive circuit accepting every row of $`\mathcal A`$ and rejecting every negative that has even **one** affordable tree. It works with all choices of tree on the different negatives, with no tree supplied as input. Thus for one pair of laws its directed advantage is at least

```math
 \Pr_+[\mathcal A]-\Pr_-[\text{no affordable tree}].
 \qquad (3)
```

For leaf initialization take $`\max_j a_j=O_\eta(\ell^{3/2})`$. This can be imposed on [the original list of partitions](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#fixing-the-joint-pattern-and-charging-the-wires) throughout the upper bound. In an independent uniform partition into $`B=\lceil c_0r\rceil`$ blocks, the mean in each block on a given true terminal is between two fixed positive multiples of $`\ell^{3/2}`$, since the total is between $`k/2`$ and $k$. A binomial deviation to twice the mean costs $`\exp(-\Omega_\eta(\ell^{3/2}))`$, and $`\log B=O(\ell)`$. Thus even requiring **all** blocks within twice their means succeeds with probability tending to one. The original three union estimates also have failure probability tending to zero. Use a polynomial list covering all positive rows, imposing the extra condition on the first admissible partition for each. This changes the assignment predicate at polynomial ordinary cost. The claim itself also works in unbalanced contexts whenever each leaf has at most polynomially many raw offers per high row, by [the earlier slot construction](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#comparing-offered-values-with-positive-wires) at that raw leaf price followed by a fresh compression. The coloring consequence below uses the balanced version.

## Exact tests on a projected word

For exact $z$ the numerical property is ordinary polynomial at fixed prices. Test for the specified separated words with one existential list of $`K+1`$ rows per side. This uses ordinary polynomial membership in the actual context, including the supplier, both replays and all comparisons. The [all-length bound](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#choosing-among-more-than-polynomially-many-contexts) charges $`O((S_0+1)^{2A+2})`$ for one quantified block on a predicate of size plus input length $`S_0`$. It uses K3 at eight times the squared padded graph order. A fixed number of nested blocks thus costs one polynomial.

Supply a test $`G_S(z,x)`$ on the two signs of $z$ and positive raw data $x$. On the actual projection of a row in $`\mathcal A`$ it accepts. On a negative offering $z$ it accepts only if $z$ is large. To see this, for large $z$ return one. Otherwise use one of the following [earlier local circuits](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#a-geometric-consequence-on-actual-rows).

* Pin $z$ on $S$. The positive word is unchanged, and a negative offering $z$ can only lose ones. Truth on both sides is unchanged. At gap at most $d$ use the [short interval](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) on this word at cost $`n^{A+5\alpha/2+o(1)}`$.
* When a packing fails take a maximal packing on that side. The balls of radius $e$ cover the side in question, after adding back the common pinned $z$. [The two ball guards](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/near.md#a-rectangle-of-missing-and-added-positions) on the resulting fixed weight classes cost a total of at most $`K2^{O(e+r+1)}(m+1)^{O(1)}(n^A+1)`$. Use OR for a positive cover and AND for a negative cover. Empty classes use constants.

For a polynomial $T$ covering these prices one may simply select a separating positive description when the numerical test fails. As in [local selection](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#circuit-and-price) test a prefix by an existential description and a universal row with the ordinary predicates above, using $`O((T+1)\log(u+T+2))`$ copies for a row length bound $u$. Supply the signs of the description by duality on the signed parameter $z$. Evaluate on the data by a positive multiplexer at $`O((u+T+1)^3)`$ cost. All comparisons and numerical decisions can exchange signs on the parameter alone. Make all gates positive on the supplied literals. This pays for the dependence of the centres and all wiring on $z$. The proof does not require arbitrary small local separators when the tests both fail to help.

## Intersections of the same slots across different splittings

Write $`N=2^B`$. For every nonempty block set choose a map from its words to a common range of size $R$ a power of two in $`[2NM^2,4NM^2)`$. Random binary linear maps suffice, since a different pair collides with probability $`1/R`$. For a given negative, the chance of a collision within **any** $`F_S(y)`$ of size at most $M$ is at most $`NM^2/(2R)`$. Use $`u+1`$ lists of maps. By union bound over at most $`2^u`$ inputs fix lists so that every negative has one list injective simultaneously on **all** its small sets (2). Each map is used at the same block set for all its decompositions. The lists need no success flag.

For a list and each block set make $R$ slots each holding an occupied flag and the two possible signs at each position of that block set. A word contributes its flag and one literal per bit. Use OR within a slot. At a leaf enumerate all $`\binom{|j|}{a_j}\le m^{a_j}=n^{o(1)}`$ candidate subsets of that block. Require their ones present, apply $`G_S`$, and send the resulting contributions to their slots.

Proceed in order of increasing number of blocks. For every decomposition into two through $q$ parts, make a table of contributions at the parent, as follows.

* Take every tuple of child slots, require all occupied flags and use the concatenated literal pairs as the signs of the union word. Apply $`G_S`$. Compute the label of that word in both signs by the ordinary linear map, dualized. These gates act only on the supplied signs. For each possible parent slot require its label, then route the flag and each literal using ANDs with all requirements. OR over tuples.
* For the same parent slot, take the **AND separately on every wire** over the tables of **all** decompositions of that parent. Use these slots in all later steps. At the root OR the occupied flags. AND the answers of the lists.

On a positive row in $`\mathcal A`$, its own projection is offered at every leaf. By induction the slot for that projection contains its flag and all its true literals at every child. In **every** decomposition this yields all the true bits of the parent projection at exactly the same parent slot, by positivity even if signs conflict. Thus the intersections preserve those bits. The root accepts.

Fix a negative with an affordable tree and its simultaneously good list. At every node in this tree prove that the actual computed flags and literals are **bounded above** by the exact slots for (2). This holds at leaves by the test. If it holds at the children, any occupied child slot is dominated by the packet of one word because the list is injective there. Complete any missing signs with the true literals of that word. This can only enlarge all outputs of the positive table. For this particular decomposition each union word lies under the negative terminal, so $`G_S`$ on those completed signs routes at most words in (2), and to their exact slots. Intersecting with all other tables cannot increase those wires. This proves the induction even when another decomposition has an enormous child set or inconsistent signs. At the root no word is possible. This proves (3).

Let $H$ cover one evaluation of $`G_S`$, label calculation, all data, and a factor polynomial in $m$ for routing one slot. A loose total cost is

```math
 O_q\left((u+1)H\left[B\,m^{\max_j a_j} R\space
 +(q+1)^B R^{q+1}\right]\right).
 \qquad (4)
```

Indeed, label each block by its child or by absence. This counts all ordered splittings across all parents with at most a factor depending on $q$. Charge all tuples and possible destinations. Child wires are shared across every use. The gate count is polynomial for each fixed $q$ even with $B$ successive stages. Only the conditional table sizes at the individual unions are charged. There is no product of all leaf capacities and no multiplication by the number of possible trees.


## A necessary family of physical cuts

On an escaping negative $y$ take the inclusion-minimal sets of blocks $S$ with $`|F_S(y)|\gt M`$ as hyperedges. They have the following properties for all sufficiently large lengths.

* **No proper coloring with $q$ colors.** Otherwise every subset of one color class has count at most $M$. Build each nonempty class by binary unions, then join the classes at the root, whose count is zero. A single nonempty class needs just its own tree. This contradicts escape. In particular some edge lies entirely inside a color class of **every** coloring. One can use colors having as equal totals of $`\log_2\binom{b_j}{a_j}`$ as possible, or choose the coloring after seeing the actual high word.
* **A narrow range of surviving counts.** For each edge,
  $`M\lt|F_S(y)|\le M\,m^{\max_j a_j}=M n^{o(1)}`$.
  Restrict to the set minus one block, using heredity and minimality. The removed block has at most the indicated number of choices. The raw high count may be far larger.
* **Both portions need gap.** In addition to $`g-g_S\gt d`$, we have $`g_S\ge(2C/3-o(1))L/\tau`$. Indeed
  $`\binom{a_j+g_j}{g_j}\le(a_j+1)^{g_j}`$
  by recording a nondecreasing sequence of length $`g_j`$ over $`a_j+1`$ symbols. Take logs, use the balanced bound and $`\log_2 M\ge CL`$. Also $`|S|=\Omega_\eta(CL/\ell^{5/2})`$ by the global count per block. A uniform independent coloring makes one edge monochromatic with probability $`q^{1-|S|}`$. The union bound thus requires at least $`q^{\min |S|-1}`$ edges.
* **Actual independent omissions.** The family of missing sets $`V(y)|_S\setminus z`$ for $`z\in F_S(y)`$ shatters at least $`(2C/3-o(1))L/\tau`$ positions. This means that every pattern of omissions there occurs for some large projected word. For **each** such word there are more than $K$ true residuals at separation greater than $e$, and equally large separated negative offers. The witnesses belong to the full classes, without an assertion that they all have mass.

For the last assertion use the [Sauer bound](https://www.sciencedirect.com/science/article/pii/0097316572900192). Briefly, the number of shattered subsets is at least the size of a finite set family. Split according to one last coordinate and delete that coordinate. The union of the two parts supplies shattered sets without the coordinate, their intersection supplies shattered sets to which it can be added. Induction from the empty universe proves the count. Here the universe has size at most $`k+s=O(L\ell^{3/2})`$. For fixed $`0\lt\beta\lt 2C/3`$ and $`t=\lfloor\beta L/\tau\rfloor`$,

```math
 \log_2\sum_{j=0}^t\binom{k+s}{j}\space
 \le t\log_2(\mathrm e(k+s)/t)\space
 \le (3\beta/2+o(1))L .
```

This is below $`\log_2 M`$. Since $`\beta`$ was arbitrary the assertion follows. The shattered positions are actual ones of the high row. No particular labeling of a minimal image by its polynomial is used.

These implications concern a single negative and the **same** positive class at every node. Having the hyperedges is necessary for the failure of this construction. It does not imply failure of every tree since a tree may skip some costly subsets, or hardness for arbitrary positive separators.

## Comparison and checks

[Ganian, Ordyniak and Szeider, pp. 4–5](https://arxiv.org/pdf/1907.12335#page=5) price a tree of joins by the sizes of intermediate relations after projection and pruning. The common principle is a bound on intermediate relation sizes. Here leaves are fixed terminal blocks, all numerical restrictions concern genuine extensions, and the data are one-sided positive inputs. A different tree may certify each negative without being supplied to the gates. The new composition beyond [the earlier fixed bag comparisons](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#one-shared-circuit-for-all-comparisons) is repeated compression after each test and intersection at common labels across every splitting.

[Merge.lean](Merge.lean) checks single-slot domination, the two directions of intersection, induction over available joining trees under the local transfer hypotheses, root rejection and the coloring implication. [merge.py](merge.py) inspects the actual literal sets on four blocks in a finite variant screening by true extension alone. One case uses 24 good lists in 5,760 checks. The other has six simultaneously good lists among 24, with 415 mixed slots in 23,760 checks. The latter case has no affordable tree at capacity two but still rejects the high input. The test thereby checks the one-sided nature of the guarantee. Asymptotic prices and the implementation of the numerical guards are hand calculations.
