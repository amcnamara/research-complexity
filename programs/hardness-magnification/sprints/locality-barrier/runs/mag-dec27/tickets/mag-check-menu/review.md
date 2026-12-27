# One input set for many vertex cuts

**Confirmed for the assigned graph statement.** At the single pin `89bc583724c239a3d419a27472a7f41df7eb98eb` I checked the cut in [switch.md](https://github.com/amcnamara/research-complexity/blob/89bc583724c239a3d419a27472a7f41df7eb98eb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-switch/switch.md#a-common-face-suffices) and its dependency [walks.md](https://github.com/amcnamara/research-complexity/blob/89bc583724c239a3d419a27472a7f41df7eb98eb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-switch/walks.md). The order is circuit and menu, then one input set, then an individual cut for each list. The proof uses auxiliary terminals during the count and discards them from every cut. This verdict concerns the **cost** obligation only. It makes no inference about a decoder, identification, a decision problem or priority.

## Statement and exposure

Fix $`0\lt\gamma\le1`$. Let $`N=2^n=BL`$, $`B=\Theta(n^4\log n)`$ and $`t=\lfloor n^2/32\rfloor`$, with binary logs. The $N$ raw inputs are sources partitioned into $L$ blocks of size $B$. The acyclic circuit has $`S\le(3-\gamma)N`$ additional vertices, each of fan-in at most two. Constants count as gates. Wires, fan-out and choosing outputs are free. For $`d=o(N)`$, there are positive constants depending only on $`\gamma`$ giving

```math
 J=c_\gamma\frac{tL}{\log n}\, n^{-A_\gamma d/N}.
```

For sufficiently large $n$, fix any family of at most $`2^J`$ ordered lists of at most $d$ vertices, raw ones allowed. There is a set $I$ of raw inputs with at most $t$ per block such that for each list some set of at most $`|I|-2J`$ vertices meets every directed path from $I$ to that list. Both endpoints count, including in paths of length zero. For an empty family the assertion is vacuous. Repetition and ordering do not change the path set.

I froze the test and prior exposure at 08:14:56 UTC on 2026-12-27. I had reviewed affine images, adaptive depth, one-sided error, randomized De Morgan circuits, the capped face and vertex-cut inequality, and balanced affine observations. This included the program background, sparse row counts and cuts bounding Boolean images. I did not recall seeing this simultaneous proof. My adverse test was to find a menu routing almost all of each admissible set to one of its lists along disjoint paths. I tested degree-three sources, repeated wires, shared successors, raw observations and the range $`d\gg tL`$. The proof checks and finite controls below were made after the pin.

The quantifier issue is real. Take four two-element blocks with cap one. Pair the blocks in twos. Between each pair use either of the two perfect matchings, with a separate gate observing each edge. A list consists of four gates from one matching per pair. Give every input a third exit to an unused gate. For any choice of free inputs the minimum cut size is the number of reached taps, since those taps have disjoint source pairs. On 81 faces the largest common saving is two for one list, one for the list and its opposite, and zero for all four lists. This small example lies outside the asymptotic claim. It rules out simply exchanging the choices of face and list.

## From physical paths to edge deletions

Use $`h=\lceil1000/\gamma\rceil`$, $`\lambda=\gamma/40`$ and $`R=6h+3`$. I count parallel arcs separately at pins and exits.

**Pruning and tap enlargement.** Grow the predecessor-closed set $P$ in the pin, adding all ancestors of a vertex, including itself, when at least $h$ of them are new. Attach a formal sink to that vertex. There are at most $`(N+S)/h`$ such sinks. For an outside tap, stop tracing backwards on entering $P$ or reaching a raw source. Put these entry vertices and sources into the enlarged list. The trace has fewer than $h$ outside vertices, hence fewer than $`2h`$ entering arcs. Keep inside taps unchanged. The enlarged list has size at most $`(3h+1)d`$. On every path from a raw source to an outside tap, the final outside segment starts at an outside source or just after a recorded entry vertex. Inside taps have all their ancestors in $P$. This proves the path assertion even for unused raw inputs tapped directly.

**Congestion.** In $P$ keep internal arcs and sink arcs. Every vertex has an exit. A fork has at least two. In topological order, at a vertex with one exit, count the nonfork ancestors reachable without crossing a fork, including the vertex. At count at least $h$, attach a second exit to a new sink. The triggering sets are disjoint. From any member, the unique exits to the trigger leave no way to reach a later trigger without crossing the new fork. Thus the total sink count $D$ is at most $`2(N+S)/h\le8N/h`$.

Follow unique exits to the first fork or sink from a raw source, or just after a fork exit. Call the endpoint of the initial stretch the owner. At a kept vertex each incoming pin has fewer than $h$ upstream nonfork vertices before a fork. This bounds raw starts by $`2h`$ plus a possible raw owner and incoming fork arcs by $`4h+2`$. Hence at most $R$ stretches end there. All stretches through a given nonfork end at the same kept vertex. Large outdegree at a fork does not multiply the number of stretches arriving there.

**Direct cases.** If at least $`\lambda N`$ inputs lie outside $P$, use singleton batches there. Otherwise, if the sum of owner group sizes minus the number of groups is at least $`\lambda N`$, pairing within groups gives at least $`\lambda N/2`$ disjoint pairs. An outside singleton absent from the enlarged list saves one. A pair saves at least one by cutting its owner unless an initial stretch has an earlier tap. A formal sink owner can simply be omitted, since no path to a real tap can traverse it. Per list only $`O_\gamma(d)`$ batches are spoiled, so at least $`\lambda N/4`$ remain good eventually.

Select each batch independently with probability $`t/(8B)`$. Each block meets at most $B$ batches, with at most two positions from each. The chance of more than $`t/2`$ selected incident batches is $`\exp(-\Omega(t))`$. For each list the mean number of good selected batches is at least $`\lambda tL/32`$. Except with probability $`\exp(-\Omega_\gamma(tL))`$ it is at least half this. Both union bounds hold since $`\log L\le n=o(t)`$ and $`J=o(tL)`$. Cut spoiled inputs at source. These savings exceed $`2J`$ eventually.

**Compressed graph.** Otherwise choose one representative per occupied owner. Write $`A\ge(1-2\lambda)N`$ for their count, $b_0$ for the number with fork owners, $r$ for other forks, $E$ for exits beyond two at all forks and $`S'`$ for gates in $P$. Counting exits against pins, with unchosen raw inputs omitted on the left, gives

```math
 A+S'+b_0+r+E\le 2S'+D,\qquad b_0\ge A-D.
```

Each representative with a two-exit fork owner gives one undirected edge between the next kept vertices on those exits. Collapse owner-fork endpoints to one dummy, leaving the other forks and sinks explicit. The edge count $e$ and vertex count $v$ satisfy

```math
 e-v\ge b_0-E-r-D-1\ge3A-S-4D-1\ge\gamma N/2 .
```

Indeed the two fractional losses from $`3N-S`$ are bounded by $`6\lambda N`$ and $`32N/h`$. Splitting incident darts into groups of at most $h$ introduces at most $`2N/h`$ vertices, since $`e\le N`$. Peeling degree zero or one cannot reduce edges minus vertices. The remaining multigraph has minimum degree at least two, maximum degree at most $`\Delta=h`$ and $`m\le N`$ edges with excess at least $`gN`$ for $`g=\gamma/4`$. Loops count twice in degrees. Excess for a subset counts only incident vertices.

Record with each edge its representative and those of its actual owner-fork successors before collapse. Each record has at most three positions. Each representative occurs in at most $`C=R+1`$ records by the incoming bound. Thus the block labels have multiplicity at most $`CB`$ per block, counting distinct positions in one block separately.

Delete an edge for a list if an enlarged tap meets any recorded initial stretch including its owner, or meets an outgoing stretch of the departing owner before the next kept vertex. Each tap meets at most $R$ initial stretches with at most $C$ records per representative. A tap strictly inside outgoing stretches affects at most $R$ of them. Departures are covered by the initial test. So we may take the following uniform deletion budget.

```math
 D_\gamma=(3h+1)(RC+R),\qquad b=D_\gamma d=o(N).
```

## Checking the common edge set in walks.md

Here is an explicit choice of margins. Write $Z$ for any one prescribed deletion. Use the original stationary nonbacktracking walk with a uniform central dart and conditionally independent left and right extensions, each of length $H$. Each edge has two inverse darts even for a loop. At degree $q$ there are $`q-1`$ permitted predecessors, each contributing transition weight $`1/(q-1)`$. Thus each step is uniform on darts, also in reverse. Set

```math
 \begin{aligned}
 k&=\lceil12\log n\rceil,\qquad H=\lceil32k/g\rceil\le K\log n,\qquad K=417/g,\\[0pt]
 C_0&=32\Delta/g^2,\qquad A_0=C_0K\log\Delta,\qquad
 c_0=g^2/32,\qquad \rho=c_0 n^{-A_0 b/N}.
 \end{aligned}
```

**Survival under deletion.** In the core left after deleting $Z$ and peeling, the excess and edge count $`m'`$ are both at least $`gN/2`$ eventually. The degree drop summed over its surviving vertices is at most $`2b`$. To see this, subtract the two sums of degree minus two. Their difference is at most $`2b`$ and every removed vertex contributed a nonnegative summand in the original graph.

For a stationary walk in the core, a vertex position is marked when its degree is at least three. Its mark probability is at least $`g/2`$ by the excess estimate and $`m'\le N`$. In any window of $H$ positions, at most its first $k$ marks can have fewer than $k$ marks in the preceding $`H-1`$ positions of the full process. The probability that a specified position is marked and has this exception is at most $`k/H`$ by stationarity. The forward exception obeys the same bound. Apply both at the tail of the central dart. The preceding and following $`H-1`$ positions lie among the left and right choice points respectively. With probability at least $`g/2-2k/H`$ each extension has at least $k$ marked choices.

The mean number of visits to changed degrees among the $`2H`$ choices is at most $`4\Delta Hb/(gN)`$ by the degree drop. Discarding sequences with more than $`C_0 Hb/N`$ such visits costs at most $`g/8`$ in probability, including zero cost if $`b=0`$. At least $`g/4`$ remains. Writing $`\deg'`$ for degree in the core, the ratio of the original and core probabilities on a retained sequence is

```math
 \frac{m'}{m}\prod_{\text{choices at }v}
 \frac{\deg'(v)-1}{\deg(v)-1}
 \ \ge\ (g/2)\Delta^{-C_0Hb/N}.
```

This counts repeated visits. Thus in the original law with probability at least $`4\rho`$, both extensions and the center avoid $Z$ and each extension has individual conditional mass at most $`2^{-k}\le n^{-12}`$ given the center. Call such a side good, including center avoidance.

**Simultaneous tails.** Use

```math
 \eta=\frac{g}{64C},\quad M=\left\lfloor\frac{\eta tL}{H}\right\rfloor,\quad
 p=\frac{M\rho^3}{1000N},\quad c_1=g/(10^6\Delta) .
```

For now take $`J\le c_1 M\rho^4`$. Since $`b/N\to0`$, eventually $`\rho\ge c_0 n^{-1/20}`$. In particular $`pB`$, $`pn^6`$, $`pN`$ and $`t/H`$ all dominate $n$, and $`MH^2/m=O_\gamma(tH/B)=o(\rho^3)`$. For example, $`pB=\Omega_\gamma(t n^{-3/20}/H)`$. These estimates allow arbitrarily slow convergence. For independent summands in $`[0,D_*]`$ with total mean at least $`\mu`$, the lower tail below $`\mu/2`$ is at most $`\exp(-\mu/(8D_*))`$. For total mean at most $`\mu`$, the same bound holds above $`2\mu`$. Scale to the unit interval, use the chord bounds $`2^{-x}\le1-x/2`$ and $`2^x\le1+x`$, multiply expectations and apply Markov. The lower bound on success counts also works with a conditional success probability at each step by iterating conditional expectations.

**Heavy endpoints.** For each center and side, group extensions by endpoint before testing $Z$. Mass above $`n^{-6}`$ defines a heavy group. Run $M$ independent trials on each side, sampling the center and endpoint in their original law and three conditionally independent extensions given them. If a side has good heavy mass at least $`\rho`$ for $Z$, the chance of three good heavy extensions is at least $`\rho^3`$ by convexity, setting the good fraction to zero on light groups. Each good extension within a heavy group has conditional mass at most $`n^{-6}`$. Removing equal pairs costs at most $`3n^{-6}`$, leaving at least $`\rho^3/2`$.

Their edge union has positive excess. A tree permits only the simple path. In a unicyclic multigraph a walk using the cycle has forced tree segments to and from it. Its remaining length and one of two orientations determine the cycle segment, even for coincident endpoints, loops and parallel edges. A walk avoiding the cycle, if available, is strictly shorter. Thus three distinct nonbacktracking dart sequences of the same length between the same vertices cannot have excess at most zero.

**Light endpoints.** For every remaining deletion the joint good light mass is at least $`2\rho`$. For each central dart $u$ and side $s$, write $`w_s(u,v)`$ for the conditional mass of light extensions to $v$, and $`w_s^Z`$ for the good part. Summing over all central darts bounds each column by $`\deg(v)\le\Delta`$ by stationarity. Draw independent vertex subsets $`R_-,R_+`$ with inclusion rate $p$.

* On each side the size is at most $`2pN`$ and every selected row sum is at most $`2p`$ except with vanishing probability. Use the upper tails with summand caps one and $`n^{-6}`$ respectively.
* For a block, weight each light extension by its number of occurrences of that label. The unnormalized sum over darts and endpoints is at most $`2CBH`$ by stationarity and each endpoint column is at most $`\Delta CH`$. Thus every selected weighted total is at most $`4pCBH`$ except with failure probability $`\exp(-\Omega_\gamma(pB))`$ per block and side. This includes repeated traversals.
* Before selecting endpoints, the sum over centers of products of the two good light row sums is at least $`(2m)2\rho`$ by conditional independence. The left selection has coefficient cap $`\Delta`$, so its sum stays at least $`(2m)p\rho`$ except with probability at most $`\exp(-pm\rho/(2\Delta))`$. Fix a left set satisfying all requirements. For the right selection the coefficient cap is now $`2p\Delta`$ by the left row bound. Its sum stays at least $`(2m)\rho p^2/2`$ except with probability at most $`\exp(-pm\rho/(8\Delta))`$.

The last two tails must pay for the whole menu. This is where the left row cap matters. We have $`pm\rho\ge gM\rho^4/1000`$. Thus $`J\ln 2\le c_1 M\rho^4\ln 2`$ is below both exponents by a fixed factor. The other tails only have to cover $`O(N)`$ rows, sizes and labels. Thus a single pair of endpoint sets satisfies all requirements.

With them fixed, run $M$ independent trials. At a uniform center draw independently on each side a light extension to the selected vertices with its original mass divided by $`2p`$, leaving unused probability for failure. The side laws are valid by the row caps. Keep the whole walk including its center when both sides succeed. Dividing the selected good product sum by $`(2m)4p^2`$ gives success probability at least $`\rho/8`$ for each remaining deletion.

**Fresh edges.** For each deletion use one qualifying series. Condition on the full earlier trials in that series. For triples, charge interference if any edge of the three extensions was previously used. Each step of each extension is marginally uniform on darts, even after the common endpoint sampling is averaged out. At most $`3MH`$ edges were used, giving interference probability at most $`9MH^2/m`$. In the third series only the center must be fresh, costing at most $`M(2H+1)/m`$. Subtract the two interference bounds before conditioning on a successful draw. Both are $`o(\rho^3)`$, so the conditional probability of a fresh success is at least $`\rho^3/4`$. The probability of fewer than $`M\rho^3/8`$ successes is at most $`\exp(-M\rho^3/32)`$ per deletion. This again pays for the menu.

Triples counted in their own series are edge-disjoint. Any repeated vertices only improve their combined excess. For the third series, start with the selected vertices on both sides, then add only walks counted as fresh successes for this deletion. Each joins old vertices and has a new edge. Here is a direct incidence check independent of the contraction argument in the pin. Let $f$ count distinct new edges and $v$ count newly seen vertices on this walk. Each new vertex is internal and at a visit it uses two distinct incidences of fresh edges, the reverse of the arrival and the departure. These incidences are disjoint across vertices. The first fresh edge also has a dart at an old vertex. Hence

```math
 2f\ge2v+1,\qquad f-v\ge1 .
```

This works even if the first and last fresh traversals use the same edge in opposite directions. The chosen union after dropping any isolated start vertices has excess at least $`M\rho^3/8-4pN\ge M\rho^3/10`$ in either case. Include only the extensions for triples. The center of a triple is used for sampling and need not be added.

**Common budget.** Let $F$ be the union of every sampled triple and every complete two-sided walk before any deletion-specific tests. Counting multiplicities, each triple contributes at most $`3CBH/m`$ in expectation per block. In the third series each side contributes at most $`4pCBH/((2m)2p)=CBH/m`$, using the bound on weighted columns summed over the selected vertices. The center contributes at most $`CB/m`$. Across all series the total mean is at most $`9MCBH/m\le t/4`$. Each trial contributes at most $`3CH`$. These trials are independent for the fixed endpoint sets. A tail of $`\exp(-\Omega_\gamma(t/H))`$ per label suffices. Thus all labels fit simultaneously with the fresh success counts. Each deletion has its own witnessing subset of $`F\setminus Z`$. Edges added to $F$ for other deletions need never be included in that subset.

In the assigned notation a sufficient choice is

```math
 A_\gamma=4A_0 D_\gamma,\qquad
 c_\gamma=\frac{c_1\eta c_0^4}{2K}.
```

Indeed $`M\ge\eta tL/(2K\log n)`$ eventually. Thus $`J\le c_1 M\rho^4`$ and $`2J\le M\rho^3/10`$. The constants depend only on $`\gamma`$. The point beyond which the estimates hold may depend on the block and list length schedules.

## Lifting to the original graph

Choose $I$ as the union of all recorded positions of $F$. The label bounds imply the caps. For a given list let $U$ consist of the departing owner forks of its witnessing edges, $W$ of their actual owner-fork successors outside $U$, and $Q$ of the other **real** successor endpoints. Each distinct vertex of $Q$ contributes at least one distinct split endpoint. Omitting the dummy copies and the formal sinks from this lower count gives $`|U|\ge |Q|+2J`$. Each fork in $`U\cup W`$ has a distinct representative in $I$, including the successors hidden at the dummy. Use the cut

```math
 (I\setminus\mathrm{rep}(U\cup W))\cup Q\cup W .
```

Its cardinality is at most $`|I|-|U|-|W|+|Q|+|W|\le |I|-2J`$. Integer cardinalities make the saving at least $`\lceil2J\rceil`$.

Suppose a path to an enlarged tap avoids the cut. Its source must represent a member of $`U\cup W`$. It cannot reach an outside raw input. Its path to an inside tap lies entirely in $P$. The initial stretch has no tap even at its owner, so it must reach that owner. It cannot reach $W$. At a member of $U$ it must take one of the two exits and reach the next kept vertex before it can end. A formal sink has no continuation to a real tap. Encountering $Q$ or $W$ hits the cut. Reaching another member of $U$ leaves a strictly shorter suffix of the alleged path. This gives a contradiction by descent. By the tap enlargement step the cut also meets every path to an original tap.

## Evidence and limits

The pinned reduction draws on [Yifan Zhang, December 2026, Lemmas 4.2 and 4.3](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8) for the compressed graph and the three-walk observation. [Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) concerns a fixed output map and a total face dimension. The present proof has to protect a common choice across many lists with separate block caps. The three-walk argument also appears in [Hsieh, McKenzie, Mohanty and Paredes, Appendix A, v2](https://arxiv.org/pdf/2302.01212v2#page=37). I checked those source passages. The earlier capped-face review and the local semantic search supply context. The academic index links the expander preprint to [the proceedings record](https://doi.org/10.1145/3618260.3649705) but did not resolve the Zhang deposit in its citation graph. Search coverage was partial S2AG CS dated 2026-11-10, arXiv metadata through 2026-12-25 and Crossref through July 2026. I make no claim about other editions.

[Menu.lean](Menu.lean) verifies `MenuCheck.walkGain` on lists of paired darts with arbitrary repeats, plus `MenuCheck.liftCut` for directed paths with the endpoints tested. The latter assumes distinct representatives in $I$, the excess bound and the two path implications for the initial and outgoing stretches. Both declarations report only `propext`, `Classical.choice` and `Quot.sound` under `#print axioms` with Lean 4.19.0. The reduction supplying those hypotheses, the probability estimates, the asymptotics and their composition remain hand proofs.

[checks.py](checks.py) enumerates the small menu above and tests the physical cuts in 13 circuits using the original arcs. It covers every list with up to two distinct taps and a repeated-tap control. For each nonempty subset of surviving edges it tests the recorded inputs for that subset and the full recorded input set, counting both even if identical. It checked 1,603,856 cuts, including 93,116 with positive excess after splitting, plus 22 unspoiled pair cases. Omitting the successor initial-stretch test let a raw tap escape the proposed cut in 12 fixtures. A seven-edge multigraph with loops and parallel edges gave 107 nonempty cores over 128 deletions. Exact rational checks covered 3,016 conditional likelihood ratios, 724 triples and 10,784 additions of walks containing new edges. These are small controls on individual steps.

Run from the checkout root with the sibling Mathlib build present.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-menu
python3 -B "$ticket/checks.py"
file="$PWD/$ticket/Menu.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
node graph/github_math.cjs "$ticket/review.md"
```
