# How many simultaneous certificates may fail?

Consider [the group tests](groups.md#two-choices-per-group) on $m$ slots. In this note we only assume $`m\le v\le V`$. Choose a graph $J$ on the slots, possibly much sparser than the complete graph. For each tested pair $`e\in J`$ fix at most two eligible links. For each subset $T$ of slots choose one pattern $`W_T`$ of physical vertices. A link is active if both its ends are in the pattern. Require that activation of a listed link for $e$ implies $`e\subseteq T`$. The opposite direction may fail. Denote by $L$ the **mean number** of internal tested pairs with no active listed link, under uniform $T$. No independence is assumed among missed pairs or witnesses.

Take any fixed $`C_0\gt0`$ and set $`\rho=c_1(\log_2 V)^{-2}`$, where $`0\lt c_1\le1`$ and $`2c_1(\ln2)^2\lt C_0`$. There are forbidden supports of at most $`C_0V^2/(\ln V)^2`$ links, one for every sufficiently large $V$, with the following property. Set

```math
r=\lceil256V/m\rceil,\qquad \pi=d/v,\qquad
(\ln v)^8\le d\le v,\qquad \rho^{r^2}\ge d^{-1/4}. \qquad (5)
```

For $`m=\Theta(v)`$, draw $J$ by testing each pair independently with probability $`\pi`$. With probability tending to one, **all** such lists and patterns satisfy

```math
L\ \ge\ 2^{-14}\pi m^2\rho^{r^2}. \qquad (6)
```

For $`d=v`$ the test is deterministic. For $`V=O(v)`$ and $`m=\Theta(v)`$, the full test needs mean loss at least $`\Omega(v^2/(\ln v)^B)`$ for some fixed $B$ depending on the ratios. In particular every $`O(v^{2-\varepsilon})`$ mean loss for fixed $`\varepsilon\gt0`$ still gives a contradiction, including the loss of a constant number of pairs per star center. The estimate is one-sided. False positive certifications are excluded.

## From average coverage to small site sets

Omit a tested pair if the probability that it is internal but uncertified exceeds $`1/8`$. This costs at most $`8L`$ pairs. For every remaining pair designate one of its two links with activation probability at least $`1/16`$, since the internal probability is $`1/4`$. If a physical link receives designations involving $j$ distinct slot endpoints, its activation implies that all $j$ were selected. Thus $`2^{-j}\ge1/16`$, so it has at most six designations.

For a physical set $Z$ let $`H(Z)`$ collect all slot endpoints of pairs whose designated links lie inside $Z$. The [earlier pattern estimate](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/support.md#the-pattern-obstruction-with-variable-multiplicity) gives

```math
|H(Z)|\le16|Z|. \qquad (7)
```

Indeed for $`P=W_T\cap Z`$ the probability of any given pattern is at most $`2^{-|H(P)|}`$ by soundness, so $`\mathbb E 2^{|H(P)|}\le2^{|Z|}`$. Each member of $`H(Z)`$ belongs to $`H(P)`$ with probability at least $`1/16`$. Apply convexity.

Let $`G_i`$ be the simple graph of designated links incident in the old test to slot $i$. Sample $Z$ by the union of two independent samples of physical vertices, with independent probability $`1/r`$ in each. By (7) the sum of the probabilities that $Z$ contains an edge of $`G_i`$ is at most $`32V/r\le m/8`$. Keep at least $`m/2`$ slots whose separate probabilities are at most $`1/4`$.

For each kept $i$ let $`C_i`$ consist of vertices of degree at least $r$ in $`G_i`$. There are fewer than $r$, since otherwise the first sample hits one and the second hits a neighbor of the first such hit with probability at least $`(1-\mathrm e^{-1})^2\gt1/4`$. There is no matching of $`r^2`$ edges since the first sample alone would hit a whole edge with probability at least $`1-\mathrm e^{-1}`$. A maximal matching outside $`C_i`$ covers all remaining edges by fewer than $`2r^2`$ endpoints, each of degree below $r$. Thus fewer than $`2r^3`$ distinct links miss $`C_i`$.

### Removing highly shared sites at low cost

Counting *all* links incident to sites in many sets would lose too many sparse tests. Instead, use (7) **a second time**. The total membership of the $`C_i`$ is at most $`mr\le257V`$. Let $A$ collect sites in more than $`D=\lceil2^{18}V/m\rceil`$ such sets. Then $`|A|\le m/512`$. Take $Z$ to be $A$ together with independent samples from its complement at rate $`p=m/(1024V)`$. Then

```math
\mathbb E|H(Z)|\le16(|A|+pV)\le3m/64 .
```

For a fixed $i$ let $`N_i`$ be the distinct outside endpoints of $`G_i`$ edges running from $A$ to its complement. If $`|N_i|\ge t=\lceil1/p\rceil`$, then $i$ is counted with probability at least $`1-\mathrm e^{-1}\gt1/2`$. Discard these slots. Also discard any with an edge entirely in $A$, which are counted with certainty. We have discarded at most $`3m/32`$ slots. There remain at least $`m/4`$.

This bounds distinct outside endpoints. Several links of a slot could still share such an endpoint. A link between slots $i,j$ meeting $A$ has its other endpoint in **both** $`N_i`$ and $`N_j`$. The $`N_i`$ have at most $`mt\le1025V`$ total memberships. Let $A'$ consist of sites belonging to more than $`D'=\lceil2^{21}V/m\rceil`$ of them. Again $`|A'|\le m/512`$. Discard all slots in $`H(A\cup A')`$, at most $`m/16`$ by (7). Still at least $`m/4`$ remain. Any link touching $A$ between remaining slots has its other endpoint outside $A'$. Intersections of the $`N_i`$ on those sites cost at most $`1025VD'`$ pairs by summing binomial coefficients of the loads taken two at a time.

Use $`B_i=C_i\setminus A`$ for the adjacency tests. Their load is at most $D$, including at sites of $A'$. Intersecting $`B_i`$ cost at most $`257VD`$ pairs. The $`N_i`$ were used only to count exceptional pairs with links meeting $A$.

Consequently among retained slots, all tested pairs have an eligible adjacency between their original $`B_i,B_j`$ except for at most

```math
8L+12mr^3+1025VD'+257VD=8L+O(V^3/m^2) . \qquad (8)
```

The second term allows six designations per link missing a high-degree set at either endpoint. The last two terms cover links touching $A$ and original sets meeting at the same endpoint. For any other designated link its two endpoints witness the required adjacency.

## Missing adjacencies survive thinning

First sample the forbidden physical pairs independently at rate $`\rho`$. The maximum forbidden degree is at most $`\lceil4V\rho\rceil`$ with probability tending to one by the binomial bound $`V(\mathrm e/4)^{\lceil4V\rho\rceil}`$. This gives the stated count of forbidden links.

For any proposed list of sets $`B_i`$ with the indicated size, load and total membership bounds on at least $`m/4`$ slots, write $Q$ for the number of pairs among those slots. Thus $`Q\ge m^2/64`$ eventually. For each pair of sets, even overlapping or empty ones, the probability of no eligible edge joining them is at least $`\rho^{r^2}`$. Each test looks at at most $`r^2`$ physical pairs and each physical pair belongs to at most $`D^2`$ tests. Greedily color tests sharing a physical pair differently. This yields at most $`1+r^2D^2`$ classes with independent tests inside each.

For uniformity take all $`m\le V`$ with $`\rho^{r^2}\ge V^{-1/4}`$. Then $`r,D=O(\sqrt{\ln V})`$, and at least half the tests are in classes of size at least $`Q/(2+2r^2D^2)`$. In such a class the count $X$ of missing adjacencies has mean $`\mu=\Omega(V^{7/4}/(\ln V)^3)`$. The estimate

```math
\Pr[X\le\mu/2]\le \exp(-(1/2-\mathrm e^{-1})\mu)
```

follows by applying Markov to $`\exp(-X)`$ and multiplying expectations. All lists together have at most $`\exp(O(V\ln V))`$ descriptions, by recording retained labels and at most $`257V`$ incidences. A union bound over lists and their large classes shows that simultaneously every such list misses at least $`Q\rho^{r^2}/4`$ pairs. This is [the earlier random support argument](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/support.md#uniformity-of-the-support-choice) with the new loads. Fix any such realization meeting the forbidden count. The conditions in (5) put us within this uniformity range.

Now sample $J$ **after** the physical support is fixed. For a fixed list every missing adjacency is selected independently at rate $`\pi`$. By the same tail estimate, with probability tending to one every list still misses at least

```math
\pi m^2\rho^{r^2}/512
```

tested pairs. Indeed the means are $`\Omega(v d^{3/4})`$ under (5) with $`m=\Theta(v)`$. They dominate $`V\ln V`$ since $`V=O(v\sqrt{\ln v})`$ in this range. The same lower bound also dominates $`V^3/m^2`$. Comparing with (8) proves (6). No list, pattern or choice of omissions needed to be fixed in advance.

### What the loss scale means

At linear enlargement with all pairs tested, $`r=O(1)`$ and the required average loss is within powers of a logarithm of quadratic. For comparison, in the abstract pattern problem take disjoint groups of $s$ physical sites per slot for any fixed integer $`s\ge1`$ with $`ms\le V`$. Use their union on the selected slots as the pattern and give each pair one eligible link across groups if available. Different pairs test disjoint physical links. In the same independent support model the number of empty group adjacencies is binomial of mean $`\binom m2\rho^{s^2}`$, concentrated to relative error tending to zero by its variance. The mean loss over words is one quarter of this count. This comparison does not determine the best log exponent or implement a native map. It shows why a fixed positive fraction of missed pairs would be too large to force the obstruction by this condition alone.
