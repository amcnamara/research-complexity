# One simultaneous restriction on the prescribed matching graph

**Confirmed for (14) only.** I reviewed [the existence implication](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/upper.md) at `d27e2651e3d7db751f03dacee85a8d8081a2fddd`. There are absolute constants $`c\gt0`$ and $`b_0\ge2`$ such that for integers $`h\ge b\ge b_0`$ and $`t\ge1`$,

```math
tb\log_2 b\le ch
\quad\Longrightarrow\quad
F_h\big|_{\pi}=\bigwedge_{i=1}^{t} F_b(x_i)
\qquad (14)
```

for one slot assignment $`\pi`$ fixed before any inputs or circuit. It places each of the $`3bt`$ independent bits once and fixes all other slots. The identity holds on the full cube. This settles the assigned sufficiency check for the copies obligation. I give no verdict here on necessity, optimality, signed readers or circuit lower bounds.

**Exposure.** I had reviewed the earlier matching, signed placement, area necessity and related claims. I knew the split, affine conversion and pinning techniques and had seen excerpts of `transfer.md`. The earlier area check had hashed the then-current upper and tower files without reading their proofs. I froze the exposure record and adverse test before receiving this revision. This was a returning review with substantial related exposure.

**Challenge.** I tried to force an extra cost depending on $t$, a divisibility assumption or a point with too many users. I also tried to obtain a matching through an unwanted twin and to make two paths require the same index. All 18 pinned file digests were checked against `git show`. The proof below includes an alternate count of exceptional squares and an independent simultaneous selection proof.

## Two size regimes on the same graph

Use the [designated graph](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). Put $C$ equal to the number of split kinds per point per shore, $`r=\lfloor\sqrt{b/C}\rfloor`$, $`R=\lfloor\sqrt{h/C}\rfloor`$, $`s=\lfloor R/K\rfloor`$. The positive integer $K$ will be fixed after a uniform traffic bound $J$. Pair opposite vertices with the same logical number into one label. Demand a walk from the label of the left end to that of the right end for **each** logical edge. Charge one unit for each label and each interior occurrence, including repeats, on the intermediate torus of side $s$.

### Large logical grids

When $`r^{10}\gt s`$, $`\log_2(s^2)\lt20\log_2 r\le10\log_2 b`$. For the stochastic average $P$ of the [eight unit moves](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L92-L108), use the [Cslib Frontier norm bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L363-L375). For a set $U$ of at most half the points, centering its indicator gives

```math
\langle 1_U,(I-P)1_U\rangle
\ge \frac{|U|(1-|U|/s^2)}{24}\ge |U|/48 .
```

Each outside vertex receives mass at most one. Simplifying loops and parallel edges preserves this external neighborhood. The resulting undirected graph therefore meets [Krivelevich v2, Corollary 8.3](https://arxiv.org/pdf/1812.11562v2#page=19). After dropping loops and merging parallel adjacencies the demand graph has $`tb`$ vertices including isolates and at most $`3tb`$ edges. The combined size is at most $`4tb`$, within the theorem's $`\Omega(s^2/\log_2(s^2))`$ guarantee. Thus $`tb\log_2 b\le a s^2`$ for a sufficiently small absolute $a$ supplies one minor for the whole demand graph.

Take one root per branch set. Join it by simple internal paths to the ends of the model edges. Each adjacency can be used in both directions. Loops stay at the root. Any point belongs to at most one branch set with at most six directed incidences, by the degree bounds on the two shores. Each incidence uses its part of the path at most once per point. This gives constant traffic even for a long internal path and covers $`t=1`$ near the size threshold.

### Many small grids

Suppose $`s\ge r^{10}`$. I checked [the tower construction](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/towers.md) as follows. Use its matrix $`A=\left(\begin{smallmatrix}2&1\\[0pt]1&1\end{smallmatrix}\right)`$, $`k=\lceil\log_2(100r)\rceil`$, $`D=256r`$, $`H=3^{2k}`$ and $`W=DH`$. Since $`W=O(r^{1+\log_2 9})`$ this fits for large $r$. Partition each axis into lengths between $W$ and $`2W`$, absorbing the last remainder. Whole squares of side $D$ in the product cells cover at least a quarter of the points by rounding down on both axes.

**Independent discard bound.** Discard a square if a power $`A^j`$ with $`0\lt |j|\le 2k`$ maps any of it back into its own cell. For every point $x$ in such a square, compare the image of that witness to $x$ in the cell, then bound the image difference by $`HD`$. With ordinary representatives this gives

```math
(A^j-I)x=z+s q,\qquad
\|z\|_\infty\le 3W,\qquad \|q\|_\infty\le H+2
```

for integer vectors $z$ and $q$ once $`3W\le s`$. Indeed both matrix directions have norm at most three per step. Neither eigenvalue of this nonzero power is one. Each pair $`(z,q)`$ determines at most one $x$ over the reals. The discarded point count is at most

```math
4k(6W+1)^2(2H+5)^2=O\!\left(r^{2+4\log_2 9}\log r\right)=o(s^2).
```

This avoids any assumption of invertibility modulo $s$. For large $r$ the number $N$ of remaining squares satisfies $`N\ge s^2/(8D^2)`$.

**Simultaneous selection.** For each such square forbid the cells hit by those nonzero powers. For one power each coordinate image is in a circular interval of span at most $W$. It meets at most three cell intervals, including across the seam. So there are at most $`d=36k`$ forbidden cells per square and its own home is absent.

Color all cells with $`m=100k`$ colors. Over all colorings each home and each of its forbidden cells agree a fraction $`1/m`$ of the time, by swapping the latter color with a spare. Some coloring has at most $`dN/m`$ agreements counted with multiplicity. Discard squares with any agreement and retain one most frequent home color among the rest. This gives a family $S$ satisfying

```math
m^2|S|\ge (m-d)N,\qquad
|S|=\Omega\!\left(\frac{s^2}{r^2\log_2 r}\right).
```

A collision at two distinct levels in $`[-k,k]`$ would, after applying the inverse of the second power, put a selected home in the first square's forbidden set. At equal levels the inverse recovers a unique point and square. This handles one-way conflicts and arbitrarily many squares sharing a home. [Packing.lean](Packing.lean) verifies the counting and uniqueness implications under these geometry hypotheses.

### Worst point within a level

Place one copy in each chosen square, centering and rounding the logical grid in the eigenbasis at spacing twenty as in (13). A first-coordinate move uses $`\sigma=1`$ and a second-coordinate move uses $`\sigma=-1`$. The orthonormal eigenvectors have positive first components with squares $`(1\pm1/\sqrt5)/2`$, both above $`1/4`$. Write $`\beta`$ for the component along the expanding direction of $`A^\sigma`$ and $`\lambda=(3+\sqrt5)/2`$. For ordinary signed coordinate change $n$, the greedy expansion of $`20|n|/\beta\lt40r\lt\lambda^k`$ has digits of magnitude at most two since $`\lambda\lt3`$. Giving them the same sign as $n$ keeps each partial longitudinal displacement within $`20|n|`$ of the start. The transverse displacement is at most $`2/(1-\lambda^{-1})\lt4`$. With source rounding error below one, every pulled-back start stays within $`20\sqrt2 r+20r+5\lt D/2`$ of the center. The final longitudinal remainder is below one. Adding the transverse error and both rounding errors gives endpoint correction norm below eight.

At step $i$ the digit translation at level $`-\sigma i`$ pulls back to $`c_i A^{\sigma i}(1,0)^{\mathsf T}`$. On the return leg the whole digit sum is fixed. Thus for a point, move type and operation type (digit, level change, return, correction), the level fixes the step. Its recovered transverse coordinate differs by less than five from twenty times the unchanged row or column. That integer is unique. For it the increment before modular reduction is fixed, so there are at most two possible signed changes after wrapping. Each determines the partial sum to subtract and hence the source, since rounding preserves separation. There are at most $`8\cdot4\cdot2=64`$ starts per point. Every operation uses a bounded word from a fixed finite set. For any such word and position, a prefix is a permutation, giving bounded visits even at positions between levels.

Distribute the $`b-Cr^2`$ logical padding pairs among the $`r^2`$ sites. Even just below the next square size this needs at most $`4C`$ labels per site including the original kinds. Each site sends at most $`12C`$ edges. Split edges stay put or project to a word of length seventeen, including reverse words. For a directed step, the word and its position determine the source point by inversion of the prefix. The multiplicity is at most $`12C\cdot17\cdot8^{17}`$ plus bounded local stays. This bounds the load of all copies together, including repeated walks. Since $`b=\Theta(r^2)`$, the selected squares supply the required $t$ whenever $`tb\log_2 b\le a s^2`$ for a sufficiently small $a$ independent of $K$. In particular, letting $t$ grow at fixed large $b$ adds no logarithm of $t$.

## From traffic to independent bits

I checked [the transfer argument](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/transfer.md) with separate labels for every intermediate interior occurrence. Take self-edges locally. Use an identity segment for consecutive distinct labels at the same point. Make each segment a request and add one singleton request per label for its own position. Each label occurs in at most seven requests by the two shore degrees. Let $J$ dominate both previous bounds.

For each label at $u$ choose $`X_u=\lfloor\rho u\rfloor+a_u`$ independently, with $`\rho=R/s\in[K,2K)`$ and uniform $`a_u\in\{0,\ldots,K-1\}^2`$. The cells are disjoint and lie in the host since adjacent starts differ by at least $K$, including the last gap to $R$. For an intermediate move $`v=Mu+e-sq`$, the correction after the linear part is

```math
D'=X_v-MX_u+Rq=\rho e+(X_v-\rho v)-M(X_u-\rho u).
```

Each offset error is below $K$ in sup norm and $M$ has row norm at most two. Thus $`\|D'\|_\infty\le5K`$ for any remainder, even with coprime sides. A fixed translation word per correction takes $`O(\log(K+2))`$ positions by [the earlier trace identity](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/routing.md#short-translations). The trace weights after one are $`3,7,18,\ldots`$, with successive ratios at most three. Each of the positive and negative power sums folds from the top by conjugating a translation once per digit and adding at most two signed units. A unit is an inverse shear followed by a shifted shear, or the inverse word.

**Check of joint probabilities.** Let $`P_0`$ bound positions per request. For a fixed visited point, one of nine move types, correction and step index, prefix inversion recovers $`X_u`$ and hence its cell. For each of at most $`3J`$ candidate segments the wrap and endpoint are then fixed. Their two labels are distinct even at a shared location. The probability per candidate is bounded by $`K^{-4}`$ for the joint choices, without conditioning on the correction. Including singletons gives the pointwise sum of visit probabilities at most

```math
\mu=J/K^2+27J(10K+1)^2P_0/K^4 .
```

A bad event is a pair of label-disjoint requests visiting a specified point. Its probability factors. Summing over partners and points for one request costs at most $`P_0\mu`$. A bad event touches at most four labels, so its closed neighborhood has probability sum at most $`28P_0\mu\le1/4`$ for large fixed $K$. Outside the neighborhood all events together use disjoint random variables from this event. Discard zero probabilities and take twice each probability in [Moser and Tardos v3, Theorem 1.1](https://arxiv.org/pdf/0903.0544v3#page=1). The neighbor product is at least half by the sum bound. This supplies one choice avoiding **all** bad events.

At a visited point every request intersects the label set of a chosen visitor, giving at most fourteen requests. Erase cycles after concatenation. Each remaining interior point of a simple path charges a visiting segment, different for different logical edges. Original labels charge their singletons. Coincident visits during a long segment cannot require multiple final indices on that path.

### Exact matching in both directions

The [block size](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L105-L121) and [blueprint](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L52-L92) give more than fourteen old indices per point. The [specified choice](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L90) uses every length-seventeen word. Append eight canceling pairs to any unit move. A stay is also available. A shuffle can realize any desired target index. Reserve a fresh common index on both shores for each original label and each surviving interior point of each path.

Keep the ordered links along each path from left to next right. Only the first reads the bit. The rest and every private interior twin are high. A twin joins opposite shores at the same index. A local path uses its single ordered pair directly. The private indices prevent duplicate pairs on longer paths and the logical graph is simple. Give spare indices high twins and **never** add such a default at a logical endpoint. Select one external color per retained pair, pin the others low, all internal edges high and physical padding high. Each [split path](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L40-L60) must expose one port. Any single port works because its removal leaves two even paths.

At a private index the right and left halves use their twin together or must both use the forward path. Thus any physical matching projects to whole enabled paths matching every logical vertex exactly once, even if every flag in a row is high. One failing copy rules it out. Conversely, take the paths of the logical matchings, twin every unused interior, and complete each split path internally. No step depends on the choices in other copies.

Each old first left port leaves at least one ignored physical slot. Since $`tb\le Js^2`$ and $`R\ge Ks`$, choosing also $`K^2\ge3J`$ leaves enough even to cover $`3tb`$ ignored positions. Insert each ignored logical bit separately. Fixed neighbor numbering just selects the actual positions for the named edges and ignored bits. Set all remaining slots to constants.

Finally $J$ precedes $K$. For all sufficiently large $h$, $`s^2\ge h/(16CK^2)`$ by the two floors. Use the smaller admissible $a$ from the two regimes and take $`c\le a/(16CK^2)`$. Increase $`b_0`$ once to meet all large-size hypotheses. This covers non-square sizes, either side of the regime boundary, and unbounded copy counts without choosing constants as a function of the inputs.

## Verification coverage

* **Hand proof.** The geometry, digit routing, traffic conversion and matching equivalence above were checked on the pinned [upper](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/upper.md), [tower](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/towers.md), [transfer](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/transfer.md) and [slot](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/test.md) arguments. The large-grid case imports the spectral and minor results. Both regimes use the asymmetric local lemma. No hardness assumption enters.
* **Lean.** In Lean 4.19.0 with [Mathlib at the tested revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b), `Placement.collision`, `goodColoring`, `packing` and `levels` verify the alternate finite selection and recovery argument under the stated cell, relative-image and inverse hypotheses. I also replayed the pinned [Levels.lean](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/Levels.lean) in Lean 4.38.0-rc2 for the digit recurrence, transverse bound and row uniqueness. I checked the imported `spectralExpansion_gabberGalil_le` statement and axioms in that environment and compared the seven graph and expander sources used here with the archived Cslib Frontier revision. The axiom reports list `propext` alone for `pullback` and `propext`, `Classical.choice` and `Quot.sound` for the rest. The geometric hypotheses, probabilistic conversion, minor invocation and full theorem remain hand arguments.
* **Finite controls.** The pinned [tower test](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/towers.py) passed for 22,656 moves, half wrapping. My [independent tests](controls.py) checked the discard and count estimates at eight large sizes. For intermediate sides one through four, scales two and three and every remainder, they checked 74,250 ordered endpoint choices and 798,778 positions, including 33,000 wrapping pairs and 45,183 revisiting pairs. No two choices shared the same position with move, correction and step fixed. This checks the inversion count at small scale. It does not estimate the success probability at the large chosen scale.
* **Fault sensitivity of the test.** Two toy copies each have a complete bipartite core of side two and an independent padding pair. A four-color split with repeated visits at one point, an extra old pair, a duplicate color and physical padding agreed on all 262,144 full assignments, with 12,544 positives. Enabling one duplicate twin at a logical endpoint caused 5,376 false positives. Reusing one private index across copies instead caused 2,304 false negatives. This toy graph tests only the conversion.

From the repository root with the tested Mathlib dependencies built in `../math`, replay the independent checks as follows. The parent's [replay instructions](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/verification.md) give the separate Cslib Frontier environment for the two pinned files. Use `git show` at the revision above for both.

```sh
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-placement
python3 -B "$p/controls.py"
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path; print(os.pathsep.join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$p/Packing.lean")
```

## Comparison and priority

[Earlier same-sequence placement (8)](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/seeds.md) pays a factor $`\log_2^{17/16}(t+2)`$ in its side guarantee. This can favor small $t$. Here the factor is $`\log_2 b`$. The distinction matters for many copies of small growing graphs. General minor universality pays the logarithm of host order. The [Krivelevich–Nenadov v2 comparison and Theorem 1.4](https://arxiv.org/pdf/2503.06826v2#page=4) require growing small-set expansion for a growing logarithmic gain, whereas a singleton here has at most eight neighbors. [Barrett and Hume v3, Theorem 1.18](https://arxiv.org/pdf/2112.05305v3#page=7) give a related volume for wiring into a lamplighter Cayley graph. The needed guarantee here is simultaneous placement in each prescribed finite host and conversion to independent Boolean slots.

I searched the program, public and combined indexes for expander minors, matching placement and bounded-congestion wiring, checked primary preprints and searched reference and citation records under preprint and published identifiers. Coverage was partial. The local index and some vectors were stale, the S2AG CS snapshot was dated 2026-11-10 with citations from 2020 and abstracts from 2018, Crossref to arXiv was dated 2026-07 and arXiv metadata ran through 2026-12-25. Barrett–Hume had no resolved S2AG match. I did not reconcile all publication editions. Priority remains open.
