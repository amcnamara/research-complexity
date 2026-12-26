# Disjoint paths between different bundles of the same group

**Verdict.** Confirmed for the local claim in [bounded.md](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/bounded.md#induction-for-one-collection-of-disjunctions) at `4e3b175ca9bd794f9f4a49f1002688edbad9650e`. For every fixed integer $`a\ge1`$ there are $`l_a\ge2`$ and $`\eta_a\gt0`$ depending only on $a$ with the following property.

In a finite simple bipartite graph of maximum degree three, suppose the $`m\ge1`$ groups have $`l_a`$ bundles each. The bundles are edge-disjoint, each with one to $a$ edges. They may share vertices. Every perfect matching must use a marked edge of each group. Each simultaneous selection of one bundle per group has a perfect matching using only selected bundles among the marked edges. Then at least $`\eta_a m`$ distinct groups admit simultaneous pairwise vertex-disjoint simple paths, each between endpoints of edges in two different bundles of that group. Coincident endpoints need only a single vertex.

The check concerns existence alone. It covers no bound on path lengths, fixed endpoint choices, growing caps, or application to a graph sequence.

**Prior exposure.** Returning reviewer of the earlier matching, single-use restriction, placement and related claims. I knew the minimum-face argument and the warning about repeated variables. I froze the interleaving and bottleneck test before seeing this revision. I checked all seven file hashes at the pin. I used [clean.md](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/clean.md), [thinning.md](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/thinning.md), [rank.md](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/rank.md) and the local induction in the pinned claim. The alternative proofs below share the parent's induction and short list of witnesses. Later additions to the parent directory and its later result record are outside this pin.

## Adverse examples

Number the edges of a cycle from zero, so edge $j$ runs from vertex $j$ to the next vertex cyclically.

* In a cycle of length $`4m`$, give group $i$ the two singleton options $`2i`$ and $`2m+2i+1`$ for $`0\le i\lt m`$. The two perfect matchings meet all groups. Each desired path must contain vertex zero or vertex $`2m`$. Thus at most two groups can be served, however large $m$ is. This defeats using just the two extreme choices. For $`m\ge2`$ it fails the mixed-choice hypothesis.
* On the eight-cycle add the unmarked chord from zero to three. Use one group with bundles $`\{0,2,4\}`$ and $`\{1,3,5\}`$. The perfect matchings have use counts $`(3,0),(0,3),(1,1)`$. All choices have witnesses, yet the mixed witness has a deficit at cap three. Taking disjoint copies makes this happen at every group. Counting only low-use **pure** witnesses would invalidate the deficit argument.

## Singleton case via Hall obstructions

Take $`l_1=2`$, $`\eta_1=1`$. Call a witness for a specified choice pure. For each group $i$, deleting its edges destroys all perfect matchings. By Hall's theorem take a set of left vertices $`S_i`$ whose remaining neighborhood $`T_i`$ has smaller size. Label every vertex by the vector of its memberships in $`S_i\cup T_i`$ over the groups.

On a pure matching orient edges from left to right. In coordinate $i$ the number of drops from one to zero minus the number of rises is $`|S_i|-|T_i|\ge1`$. Only group $i$ can drop there, and exactly one of its edges is present. Thus that edge drops, no edge rises, and the unmarked edges preserve every coordinate. The selected edge of group $i$ changes just coordinate $i$.

Fix one pure matching. For each $i$ compare with a pure matching changing just this choice. Other marked edges agree. In the alternating cycles of their difference the two edges of $i$ lie on the same cycle, since flipping a cycle containing just the old edge would miss the group. Deleting the two edges gives paths between corresponding endpoints, allowing an isolated vertex. Each path stays in one label class. This gives a path in **either** endpoint class of the originally chosen edge.

On the labels, the original marked edges form a forest. Each changes its own distinct coordinate and a cycle would have to change every coordinate an even number of times. Root each tree and assign each group the child label of its edge. All labels assigned are different. The corresponding paths are disjoint.

## Reducing the cap or forcing near-full use

Assume the claim at $`a-1`$ with $`a\ge2`$. One set of sufficient constants for this check is

```math
k=l_{a-1},\quad Q_* =128a+2,\quad
\epsilon=\frac{1}{64a^2 Q_*},\quad \delta=\frac{1}{2k},\quad M=2^{2a}.
```

Choose an integer $`q\ge k`$ with $`\sqrt q\gt \mathrm e Mk/\epsilon`$, and put $`l_a=2q`$. Set $`u=\lceil\epsilon m\rceil`$. Fix any $u$ groups. Record each perfect matching using fewer than $a$ edges in each of them by the exact nonempty subsets of marked edges it uses there. Keep distinct words and ignore all other groups. A symbol's support is the set of options meeting its edge subset. Discard symbols with more than two options in their support, since they cannot survive a restriction to a pair.

If at least $`\delta u`$ coordinates admit a product of $k$ symbols per coordinate after projection, with the $k$ supports in each coordinate pairwise disjoint, retain those groups. In them delete all edges marked there except the specified subsets. Regard each specified subset as a new bundle. Make all edges in the other groups unmarked. Every matching in the subgraph still meets each retained group, and every product choice has its recorded witness. The cap has dropped by one. Distinct new bundles in a group necessarily lead to distinct original bundles at the selected endpoints. This gives at least $`\eta_{a-1}\delta\epsilon m`$ paths.

### Independent count by disjoint pairings

Otherwise suppose this product fails on every set of $u$ groups. Give each symbol $E$ weight $`w(E)`$ equal to the probability that its support lies in a uniform pair of options. For a fixed set of $u$ groups let $W$ be the sum over its recorded words of the products of the symbol weights. It equals the expected number of words surviving independent uniform pairs. I checked the weighted recurrence in the parent by the following reduction to an unweighted count.

Independently in each coordinate, pair up the $`2q`$ options uniformly at random. Within **each** pair select at most one symbol. Give every possible symbol contained there probability $`1/M`$, allowing a blank for the remaining probability. This fits because the pair contains at most $`2a`$ edges. A nonempty symbol is contained in at most one pair of the pairing. Its chance of selection is exactly $`q w(E)/M`$ by summing over the $q$ pair positions. The expected number of retained words is $`(q/M)^u W`$. Within a coordinate all retained symbols have disjoint supports, including when the bundles have unequal sizes.

Label these symbols by the positions of their pairs. For any outcome let $d$ be the largest number of coordinates supporting a projected product of $k$ labels apiece. A nonempty retained family has $`d\lt\delta u`$ and size at most

```math
\sum_{j=0}^{d}\binom{u}{j}(k-1)^{u-j}\binom{q}{k}^{j}
\le k^u q^{kd}\le k^u q^{u/2}.
```

Indeed, after dropping one coordinate, a prefix with $r$ extensions contributes at most $`k-1+\binom{r}{k}`$. For a fixed set of $k$ extensions the prefixes admitting them all have dimension at most $`d-1`$ or we could append this coordinate. Induction gives the sum, starting with one empty word, and the binomial theorem gives the bound. Empty families cause no problem.

Consequently $`W\le(Mk/\sqrt q)^u`$. In the actual restriction, retain one uniform pair of whole options independently per group. The probability of a matching with deficits on any $u$ groups is at most

```math
\binom{m}{u}(Mk/\sqrt q)^u
\le \left(\frac{\mathrm e Mk}{\epsilon\sqrt q}\right)^u\lt1.
```

Fix a restriction avoiding that event. Every perfect matching now has fewer than $`\epsilon m`$ groups using fewer than $a$ marked edges, since $`u-1\lt\epsilon m`$. This holds for mixed matchings too. All pure choices of the surviving pairs remain feasible.

## From near-full use to disjoint paths

Write $`x_i,y_i`$ for the remaining options. Start with pure witnesses for all first and all second choices. Keep the index set $I$ of groups using $a$ edges in both witnesses. Then $`|I|\ge(1-2\epsilon)m`$, and both options of each retained group have size $a$ with **all** their edges already present in the union.

### Checking the merger argument

Build a list of pure witnesses, starting with those two. In its union $T$ take as auxiliary all edges except those marked in $I$, and contract the auxiliary connected components, including isolated vertices. Orient all edges left to right before contraction. For each group in $I$, sum the incidence columns of its $x$ bundle to obtain $`X_i`$ and likewise $`Y_i`$. A loop has zero column. Work modulo $`p=a+1`$ in this check. A row is active if it contains any retained marked endpoint, and bad if its two row vectors differ. There are at most $`4am`$ active rows, including zero rows with endpoints.

If $`B\gt m/4`$ rows are bad, independently switch each choice in $I$ with probability one half. The ideal incidence change is the sum of $`Y_i-X_i`$ over switched groups. In a bad row, condition on every switch except one with a nonzero coefficient. At most one of its two values gives zero, also for composite $p$. Fix a word with at least $`B/2`$ nonzero rows. Keep first choices elsewhere and add a pure witness for this word.

On the old components its actual marked change differs by fewer than $`a\epsilon m`$ omitted edges. Thus more than $`B/2-2a\epsilon m`$ old rows have nonzero actual change. On each new component the old changes sum to zero because the difference of perfect matchings has zero divergence and every auxiliary edge in it is now internal. A nonzero row must merge with another nonzero row. A block with $`r\ge2`$ such rows consumes at least $`r-1\ge r/2`$ active rows, and no new marked endpoint can appear. The active count falls by more than $`B/4-a\epsilon m\gt m/32`$. Thus we stop at $`B\le m/4`$ within $`Q\le Q_*`$ witnesses including the first two.

### A bounded lift using regular bipartite multigraphs

For any residue vector $c$ on $I$ satisfying $`Xc=0`$, put $`c_i`$ on each edge of the first bundle and zero on the second. Divergences sum to zero modulo $p$ on each final component. Cancel them on a spanning tree of its auxiliary edges from the leaves inward. This uses addition and subtraction only. Every edge of $T$ now has a residue $`r_e\in\{0,\ldots,p-1\}`$ with sum a multiple of $p$ at every vertex, since physical incidence signs agree on each shore.

Here is an independent proof of the required integer lift. For each edge with positive residue substitute a three-edge path with respective parallel multiplicities $`r_e,p-r_e,r_e`$, using two private internal vertices. Ignore zero residues. Every internal vertex has degree $p$. Split each old vertex into as many copies as its new degree divided by $p$, partitioning incident copies of edges arbitrarily into sets of size $p$. Omit degree-zero vertices. The resulting bipartite multigraph is regular of degree $p$. It has a perfect matching by Hall's theorem, counting edges with multiplicity. An empty graph needs no choices.

At each pair of private vertices either they match each other or both outer links are used. Write $`f_e=1`$ in the latter case and zero otherwise, including on ignored edges. Thus $`\sum_{e\ni v} f_e=\sum_{e\ni v}r_e/p`$ at each original vertex. In particular a residue split among several copies of a vertex still gets only one rounding bit. The integers

```math
z_e=r_e-p f_e,\qquad |z_e|\le p-1,\qquad
\sum_{e\ni v} z_e=0
```

have the required residues. No dependence on the size of an auxiliary component enters this bound.

### The kernel has small support

Let $`n_e`$ count listed matchings using edge $e$ of $T$. Both integer edge multiplicities $`(p-1)n_e\pm z_e`$ are nonnegative since $`n_e\ge1`$. Each sign gives a regular bipartite multigraph of degree $`D=(p-1)Q`$. Repeatedly removing a perfect matching by Hall decomposes each into $D$ matchings of $T$.

For any matching, sum the **positive parts** of the deficits below $a$ over $I$. The result is at most $`a\epsilon m`$ by the narrowing, even when some groups are used more than $a$ times. Hence the combined deficit budget over both decompositions is at most $`2Da\epsilon m`$.

The unperturbed multiplicity of a retained group is at most $`Da`$ by purity. Its perturbation sums to $`a c_i\equiv-c_i\pmod p`$. For $`c_i\ne0`$ this is a nonzero integer sum, so one sign uses at most $`Da-1`$ edges of the group across its $D$ matchings. Its total positive deficit is at least one. It follows that

```math
|\mathop{\mathrm{supp}}\nolimits(c)|\le 2Da\epsilon m
\le 2a^2 Q_*\epsilon m=m/32 .
```

### Hall assignment in place of a rank minor

Let $U$ be the union of coordinate supports over the whole kernel. At any $`i\in U`$, adding a fixed kernel vector nonzero there injects the vectors zero there into the vectors nonzero there. Thus a uniform kernel vector has expected support size at least $`|U|/2`$, giving $`|U|\le m/16`$.

On $`I\setminus U`$ join a group to the rows where its $X$ column is nonzero. For each subset $S$ of these groups, the $`p^{|S|}`$ vectors supported on $S$ have distinct images under $X$. Otherwise their difference is a nonzero kernel vector supported outside $U$. Only neighboring rows can carry these images, so $`p^{|S|}\le p^{|\Gamma(S)|}`$. Hall assigns the groups to distinct components. [Components.lean](Components.lean) checks this deduction for any nontrivial finite abelian group under the support and locality hypotheses.

Discard groups assigned to bad rows. There remain at least

```math
(1-2\epsilon)m-m/16-m/4\gt m/2
```

distinct groups. Each assigned row has an equal nonzero entry in $X$ and $Y$, so its component contains an endpoint from each of the two required bundles. Join them by a simple path in that component, using length zero if necessary. Different components have disjoint physical vertex sets. Shared endpoints elsewhere and multiple occurrences in an entry do not change this conclusion. No extension to prescribed anchors is needed.

Together the branches permit $`\eta_a=\min\{1/2,\eta_{a-1}\delta\epsilon\}`$. All constants precede $m$ and the graph. In particular $`u=1`$ when $`0\lt\epsilon m\le1`$, and the no-deficit alternative then permits no exceptional group.

## Comparison with the pinned proof

I also checked the original estimates separately.

* In [the weighted count](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/bounded.md#a-count-when-shattering-fails), a maximal family of fewer than $k$ disjoint supports meets every candidate via at most $`2(k-1)`$ option indices. A random pair meets that set with probability at most $`4(k-1)/l`$. At most $M$ symbols can survive. For the complementary prefix case, charging the whole extension mass to a fixed disjoint tuple costs at most $M$ per prefix and there are at most $`(Ml^2)^k`$ tuples. Each tuple decreases the dimension budget by one. Thus a term with $j$ decreases in $u$ steps carries the power $`l^{-u+(2k+1)j}`$. Their choice $`j\lt u/(4k+2)`$ gives the required negative half power per step. This argument and the independent pairing argument both include symbols using parts of two bundles.
* In [the modular argument](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/rank.md#rank-despite-mixed-witnesses) with the changes in [bounded.md](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/bounded.md#why-the-rank-argument-works-for-these-bundles), taking a prime $`p\gt a`$ preserves the nonzero group sum. The stated cycle rounding works because a fractional edge cannot end at a vertex with no other fractional edge under integral divergence. A cycle adjustment preserves all divergences, stays in the interval and makes at least one more edge integral. Positive deficits are convex under matching decomposition. The same two-sign count gives support at most $`2(p-1)Qa\epsilon m`$. Over the field, prescribing ones on independent kernel coordinates bounds nullity by this support bound. Deleting at most $`m/4`$ bad rows then leaves rank greater than $`m/2`$ under the parent's strict inequality for $`\epsilon`$. A nonzero determinant term uses distinct rows and columns. I found no need for a correction to that version.
* For [the singleton base](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/clean.md#a-disjoint-path-for-every-shattered-pair), the positive average on the union of optima permits both signs of a sufficiently small circulation perturbation. The minimum cost and the requirement to meet each pair force the two entries of each pair to sum to zero on the perturbation. Differences switching one pair give equal incidence columns. A loop or cycle among single representatives would contradict that sum rule. The label proof above avoids a minimum-face premise for larger bundles.

## Verification coverage

* [Components.lean](Components.lean) verifies `moving`, `room` and `assign` with Lean 4.19.0 and [Mathlib at the tested revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). Use the integer floor of $`m/32`$ for the supplied support bound. The axiom reports contain `propext`, `Classical.choice` and `Quot.sound`. I replayed the pinned [Deficit.lean](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/Deficit.lean) for the cap-two arithmetic. Its five declarations report `propext` and `Quot.sound`. The counting, merger, graph lift, support estimate and application of component connectivity are hand arguments.
* [controls.py](controls.py) checks the two adverse examples, 3,024 single-coordinate pairing counts for all bundle widths one through three on four options, and 1,024 counts for two-coordinate ternary families. It checks integer lifts of 2,274 modular tables on the complete bipartite graph of side three at moduli two through six. It also checks all 4,096 two-by-three matrices modulo four. In 2,385 cases a coordinate is nonzero on exactly half the kernel, so the averaging argument must allow equality. These checks are finite.

Replay from the repository root with the tested Mathlib dependencies built in `../math`.

```sh
set -eo pipefail
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-bundles
python3 -B "$p/controls.py"
git show 4e3b175ca9bd794f9f4a49f1002688edbad9650e:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/Deficit.lean | (cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path; print(os.pathsep.join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$p/Components.lean")
```

## Prior results

[Charikar and Pabbaraju v2, Theorem 7](https://arxiv.org/pdf/2211.04956v2#page=13) ([published version](https://doi.org/10.1145/3564246.3585190)) is a list version of the multiclass shattering count. Their list parameter corresponds to $`k-1`$ here. I proved the needed recurrence directly, including binary shattering. The pairing step addresses the separate requirement of disjoint option supports. For the bounded integer lift compare [Tutte's flow equivalence as stated in Cranston et al. v1, Lemma 2.5](https://arxiv.org/pdf/2606.24685v1#page=5) on the nonzero support, with zero entries restored afterwards. [Finite Hall in Mathlib](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Combinatorics/Hall/Finite.lean#L248-L258) supplies the final assignment theorem. The [earlier matching face](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/pins.md) concerns injective edge variables. Multiple uses can produce different deficits even within one group.

I searched the program, public and combined indexes for alternating paths, matching and multiclass counting, and checked primary statements and citation records. Coverage was partial. The local index and some vectors were stale. The S2AG CS snapshot was dated 2026-11-10 with citations from 2020 and abstracts from 2018, Crossref to arXiv was dated 2026-07 and arXiv metadata extended through 2026-12-25. I checked both identifiers for the list paper. The flow preprint lacked a resolved S2AG entry. Publication-version differences and priority remain open.
