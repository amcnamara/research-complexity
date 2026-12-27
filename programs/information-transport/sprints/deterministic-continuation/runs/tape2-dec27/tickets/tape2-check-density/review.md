# Do the same changed sites pay on both inputs?

**Confirmed for both assigned assertions** in [tape2-motion-density at e9efbae](https://github.com/amcnamara/research-complexity/blob/e9efbae3f45845c6f8d7b61633a777e0dafa87e2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#L5-L32). This is a CHECK of the [update obligation](../../../../../../OBLIGATIONS.md). I used the [statement and frozen test](../../results/tape2-check-density.json) to try a sparse code on an arbitrarily prewritten tape, concentrating crossings to just one side of each change. I also tried moving the payment into edited tiles, changing a letter during a pause and letting the two stopping rules disagree.

* **Unconditional cost.** One law works for all fixed exact deterministic machines. Each execution from the cut costs $`\Omega_{\mathcal M,\mu}(B\sqrt S)`$ unit work moves except on original seed mass $`2^{-\Omega_\mu(H)}`$.
* **Linear read.** On that event, for each fixed $`A\gt0`$ and sufficiently large $n$, $`P^+\le AB`$ implies $`P^-=P^+`$. At least $`\Omega_{\mathcal M,A,\mu}(B)`$ sites for this machine have the same changed symbol at arrival on both runs. On each incident edge of each site there are $`\Omega_{\mathcal M,A,\mu}(H)`$ strictly later crossings on both runs. Initial lists of departures match through the witnesses, with states and directions. This alone costs $`\Omega_{\mathcal M,A,\mu}(Bn\sqrt S)`$ after arrival on **each** execution.

**Exposure.** Reused CHECK session. Earlier checks covered last-bit retention, intervals, choices, joint motion, shared negatives, the read tradeoff, guards and reader families. I knew the projection argument, clipped counts, exchanges, stop issues and an earlier density proof for repeated field chunks. I had seen reports and comparisons. I froze before opening this evidence or searching for it. Below I give a separate proof with a dyadic read split, a direct later move cap for expensive reads and a grouped sparse code. I then audit the pinned accounting. The verdict covers only the two statements above.

## Starting costs and source

Use the assignment's binary logs, lengths, field basis and floors. In particular $`0\lt\mu\lt1/8`$ is fixed, $`B=2^{n-1}`$, $`S=\lfloor 2^{\mu n}\rfloor`$, $`L=\lceil\log S\rceil`$, $`Z=SL`$. Rounding gives

```math
\begin{aligned}
 2^{16}Q^2 &\le Z\lt 2^{18}Q^2,\qquad Q^2/2\le tH\le Q^2,\\[0pt]
 nt^2&\le Q^2,\qquad nt\le2H,\qquad H\ge Q\sqrt n/2.
\end{aligned}
```

Hence $`t=\Theta_\mu(\sqrt S)`$, $`H=\Theta_\mu(n\sqrt S)`$ dominates any fixed polynomial in $n$, and $`Zt^2\mathrm{poly}(n)=o(B)`$.

I used the [field source](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md) and [read schedule](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md) as follows. The chunk index specifies distinct padded coefficients of degree at most $`d=\lceil4/\mu\rceil`$ eventually, since $`\log Q\sim\mu n/2`$. The $Q$ arguments in a chunk use distinct coordinates $`(x,p(x))`$ of the uniform bit array. Two chunks intersect in at most $d$ coordinates by the polynomial root bound.

Horner evaluation by binary convolution and fixed linear reduction uses $`O_\mu(n^2)`$ gates. For the seed lookup let $l$ be the largest power of two at most $`L/2`$. Decode the row and column addresses with shared prefixes, make all column subset ORs by adding one element per nonempty subset, mask the selected OR for each row and combine. The two decoders cost at most twice their respective output counts plus the literal cost. Thus lookup costs

```math
 4Q^2/l + 2l + 2^l + O(L) \le S/4096+o(S).
```

One high-bit AND imposes $`F=0^B`$. This leaves room for constants under either convention. Constant propagation removes free constants from any circuit with nonconstant output, and constant tables fit either budget. With $`b=n+S+2`$, padded gate lists with free constants and output choice bound all YES tables by $`b(3b^2)^S\le 2^{8Z}`$.

Start at the true configuration just after advancing off $F$. Charge all preparation separately, leaving its tape and cost unrestricted. Forward input and no length signal make that configuration common for a fixed machine and length. Include every unit work move even on input holds. Normalize an early answer by draining with a remembered verdict, no work motion or edits. The marker is permanent. There is no clock, position signal, reset, advice or feedback.

## An independent split by read cost

Pad an enumeration so normalized machine $i$ has at most $`2^i`$ states and as many work letters. At this length take the exact deciders with $`1\le i\le n`$, $`j=Ci`$ and $`j^{13}\le t`$, for a sufficiently large integer $C$ depending only on coding conventions and $`\mu`$. This semantic selection includes every fixed machine eventually. It requires no effective test of exactness.

On the reference YES observe until $`R=\lfloor Bt/j^{12}\rfloor`$ read moves or arrival, giving the move stop priority even on a tie. For $`p=\min(P^+,R)`$ let $a$ be the least power of two at least one with $`p\le aB`$. Use

```math
\begin{aligned}
 W&=j^4aH,\qquad V=j^3 W,\qquad K=V/H=j^7a,\\[0pt]
 a&\le2t/j^{12},\qquad K\le2t/j^5,\qquad
 V\le 2Q^2/j^5,\qquad p/W\le B/(j^4H).
\end{aligned}
```

At $`p=R`$ stop entirely. Otherwise start a new observation at arrival.

* If $`a^2\gt n`$, observe up to $R$ further moves or halt.
* If $`a^2\le n`$, put $`r=\lceil B/(j^{14}a^2)\rceil`$ and $`u=\lceil H/j^4\rceil`$. Count a site once it has a marker symbol different from its cut symbol and each incident edge has at least $u$ subsequent crossings. Freeze the symbol comparison at arrival even if overwritten later. Stop at $2r$ such sites or halt. At most $`2r+1`$ qualify, since the last move affects only its two endpoints. There is no time or range cap here.

The second case eventually covers every fixed linear read bound for each fixed machine. Even at its most expensive read load, retaining $r$ sites gives $`ru\ge BH/(j^{18}a^2)\ge Bt/(2j^{18})`$ departures. It remains to force the reference to get that far and transfer the charge.

### Local descriptions

Use tiles of width $W$ relative to the cut head. A periodic shift gives at most $`2p/W`$ read crossings of tile boundaries and, in the case capped at $R$ later moves, at most $`2R/W`$ later crossings. Indeed each edge contributes once over all shifts. Add the two counts divided by their respective mean bounds and take a shift at or below average, omitting zero bounds.

For a tile consuming any observed input, give the machine, shift, tile, $p$, endpoints and **all** its read visits, even those consisting only of holds. Record cursors and held letters, work positions, sides, states at joins, phase, start, stop and verdict flags and work move counts. Assign each step to its departure tile. Include zero-action landings. Headers and visits each cost $`O(n)`$ since $`p\le N^2`$ and absolute distance from blank is irrelevant. Preserve the current unadvanced letter at a read stop. In the capped later case also give all visits of this tile after arrival including move counts at $`O(n)`$ bits each. Tiles used only later need no records.

In the site case call an edge low if crossed fewer than $u$ times since arrival. Inspect also the two bounding edges of each tile. Keep as interior the sites between the first and last low edges, empty if fewer than two. Send the interior limits and its ordered subsequent visits. There are at most $`1+2u`$ visits. The permanent marker makes sides, states and flags sufficient at $`O(i)`$ per visit. The count and possible interior start and end offsets fit the header. No unbounded location or timestamp is sent.

On the exterior specify all differences at arrival from the true cut tape. Every change there qualifies for the site count except possibly the cells immediately outside the two extreme low edges. Indeed a low edge incident to an exterior site must be extreme. This includes one low edge with two possible exceptions and no low edges with none. Give these fringe cells separately in the header.

Here is another code for the other differences. In each tile use groups of $`G=j^{14}a^3`$ consecutive cells, shortening the last. Send one occupancy bit per group, then counts for occupied groups, offsets and new symbols. The used tiles occupy at most $`p+1+2W=O(aB)`$ cells. There are $`O(1+p/W+aB/G)=O(1+p/W+r)`$ flags. The remaining cost is $`O(r(i+\log(2j)+\log a))`$ since at most $`2r+1`$ such differences are sent. This prices even isolated symbols scattered over a long nonblank tape.

### Replay at the joins

For selected tiles use donors with equal records. Follow the reference order of tile visits, taking each donor's visits in its own local order. Induct on visits. All tiles begin with the true common tape. A step writes only where it departs, so the next local contents follow from earlier visits there. State, side and landing position match. Read cursors locate every consumed string. Entry and exit letters propagate a held letter across arbitrarily many visits to its consuming step or protected endpoint. A later tail beyond that endpoint is free. The total read moves through the endpoint are preserved.

Split at the marker even within a visit. In the case capped at $R$ later moves, use the whole later tile lists on their own arrival contents, preserving the later move total. In the site case substitute only the donor interiors after arrival. The exterior code gives exact reference contents everywhere else. Follow the reference order of these interiors and complementary pieces. The departure write and landing state match across each cut, even for adjacent donor interiors, a start inside a piece or a stop on a crossing. Arbitrarily long complementary excursions run as on the reference. A real halt preserves its verdict. An observer stop need only yield a legal execution prefix. The mixture can hit the observer's target earlier or later.

## Simultaneity and loss accounting

### Bound the cost of discarding tiles

For each machine discard tiles with at least $V$ observed advances or more than $`V/Q`$ read visits. For a tile in the first class split its local history after every $V$ advances. Take any full portion with at most $`V/(16Q)`$ visits. Send the two whole-tile snapshots at its cuts and its read record including the cut ports, machine, width, shift and portion index. This costs

```math
 2iW+O(n+nV/Q)\le V/16
```

by $`i/j^3\le C^{-3}`$, $`V\ge H`$ and $`n/Q=o(1)`$. The record fixes the consumed positions. Lose at most two partial chunks per visit, then subtract pairwise intersections. At least $`7V/8-d(V/Q)^2/2\ge3V/4`$ distinct coordinates remain.

For a fixed record admitting fewer than $`2^{V/2}`$ consumed strings, its entire occurrence has probability at most $`2^{-V/4}`$. Union over fewer than $`2^{1+V/16}`$ records and sum the geometric tail over all integers $`V\ge H`$. This covers even the seed-dependent choices at every machine with loss $`2^{-\Omega(H)}`$.

Outside this exceptional event, vary these full portions independently **within one machine**. Its visit order and join states match, snapshots restore each tile between portions and at the observation endpoint, and the exposed letter and original continuation remain available. This works at a cut within a visit and at a read stop. Since the portions consume disjoint positions, the accepting continuations and YES count force at most $16Z$ such advances in total. Splits give $`O(1+p/W+B/V)`$ visits. Other full portions have at most $16Q$ advances per visit on average. Remainders on those tiles at most double the full-portion cost. A discarded tile with fewer than $V$ advances costs at most $Q$ per visit on average. Thus across all indices the discarded advances number

```math
 O\left(\sum_i [ Z + Q(1+p/W+B/V)]\right)
 = O(nZ+nQ+BQ/H)=o(B).
```

Parameters inside sums are local to $i$. Here $`Q/H=O(1/\sqrt n)`$ and $`\sum_i j^{-b}\le2/C^b`$ for $`b\ge2`$.

### Bound the cost of repeating records

Partition the suffix into aligned intervals of $H$ positions, each a union of whole chunks. Drop the remainder and any interval containing a stopped read's exposed letter. Each remaining interval is fully consumed or unread at each machine. Drop intervals whose consuming advances use more than one tile in any machine. Each split uses a distinct boundary crossing between advances there. Now a discarded consuming tile costs the full interval in discarded advances. Total length lost is at most $`(n+1)H+2B\sum_i j^{-4}+o(B)\lt B/4`$.

Give each surviving interval $J$ its index and at each machine an unread flag or the entire record of the tile consuming it, even the visits elsewhere in the input. Use explicit lengths and fixed-width fields for parsing. At most $K$ intervals use one tile. Headers per interval and per machine, and the repeated unit terms, cost $`O(n^2B/H+t\,\mathrm{poly}(n))=o(B)`$. The remaining costs at each machine obey

```math
\begin{aligned}
 K n R/W & = j^3 nR/H \le 2B/j^9,\\[0pt]
 K r(i+\log(2j)+\log a)
 &\le 2B(i+\log(2j)+\log a)/(j^7 a),\\[0pt]
 (B/H)i(1+2u)&=O(iB/j^4).
\end{aligned}
```

The first line covers read visits and the capped later visits up to absolute factors. The second covers the sparse code when used. The last prices the interior lists **directly per interval**. Summing gives less than $`B/128`$ bits for large enough $C$ then $n$. In particular at least $`B/(2H)`$ intervals have records of length at most $`H/16`$.

### One exceptional event and one law

Fix a short binary description. Its other consumed positions on the indicated tiles determine a set $E$ across the machines. At one machine these meet at most $`3V/Q`$ chunks by the two discard thresholds. None is a chunk of $J$. Charge both endpoints of a collision within $J$. The number of positions of $J$ with unique coordinates there absent from $E$ is at least

```math
 H-d(H/Q)^2-3dH\sum_i V/Q^2
 \ge H(1-d/t-6d\sum_i j^{-5})\ge 3H/4.
```

Condition only on seed coordinates in $E$. At each such side value with fewer than $`2^{H/2}`$ possible strings on $J$ witnessing this description, the chance of the description is at most $`2^{-H/4}`$ by the remaining independent bits. Averaging and taking a union over fewer than $`2^{1+H/16}`$ strings of description bits costs another $`2^{-\Omega(H)}`$. Conditioning on the actual grid, description or cheap read in advance would invalidate this step.

Two intervals conflict when a machine consumes both on one tile. An interval excludes at most $`1+\sum_i K\le1+2t\sum_i j^{-5}`$ choices including itself. Since $`B/(Zt)\to\infty`$, greedily take $`m=\lceil32Z/H\rceil`$ mutually compatible intervals. For each chosen pattern use one witness seed across **all** machines consuming that interval, with all other recorded side bits fixed. No substituted tile supplies a second selected interval. Unread edits are beyond protected letters. Consequently all machines see one word for each product choice, even though the mixed word need not come from a single seed.

This gives at least $`2^{mH/2}\ge2^{16Z}`$ distinct words in $`mH\le33Z`$ mutable positions. An actual halt short of a target on even one reference would accept all of them by replay, contradicting exactness and the catalogue. A stopped read or capped return transfers its $R$ moves on each run. In the site case exclude every substituted tile and one neighbor outside each end. The relative loss is

```math
 m(W+2)/r=O(Zj^{18}a^3/B)=o(1)
```

uniformly since $`a^2\le n`$. At least $r$ qualifying sites keep their reference arrival values. All departures from each and its neighbors follow the reference through the witnessing endpoint, protecting **both** incident crossing lists. Entrances exceed departures by at most one. Thus at least $2u$ incident crossings give at least $u$ departures, and distinct sites charge disjoint moves.

Choose the first NO in a fixed order among these words, fixing all ties beforehand. On exceptional seeds use the first NO obtained by varying the first $33Z$ suffix bits, possible by the same catalogue bound. This retains every original seed. The law and good event require neither an individual machine chosen in advance nor a cap $A$. For each fixed machine $`R/B\to\infty`$, and $`P^+\le AB`$ eventually gives a complete read with bounded $a$, $`r=\Omega_{\mathcal M,A,\mu}(B)`$ and $`u=\Omega_{\mathcal M,\mu}(H)`$. Determinism forces the displayed executions. A replay of one guessed branch would give no such requirement on other branches.

## Audit of the pinned proof and limits

I also checked the [parent's two-target accounting](https://github.com/amcnamara/research-complexity/blob/e9efbae3f45845c6f8d7b61633a777e0dafa87e2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#L68-L114) as used for the assigned statements. Its actual parameters replace $a$ by $`a_0=1+\lfloor p/B\rfloor`$, $`W,V,K`$ accordingly, and $r$ by $`r_0=\lceil B/(j^{14}a_0\ell)\rceil`$ with $`\ell=\lceil\log(2a_0)\rceil`$. The bounds on width, overlap and splits above still hold. On a completed read below the cap the last target reached, or a missed target at halt, controls what must be described. In a tie the selected target still has its stated overshoot bound. The read records also include extrema per visit, so the internal edges refer to the same span after replay.

* For the site target at most $`2r_0+1`$ changes qualify at that stopping time. Ranking the exterior subsets separately works since the product of the binomial counts is bounded by the union's binomial count at their total size. Rounding is covered by headers. Using ambient length $`O(a_0B)`$ gives $`O(r_0(i+\log(2j)+\ell))`$ bits. Multiplication by $`K=j^7a_0`$ leaves $`O(B(i+\log(2j)+\ell)/(j^7\ell))`$. Interior lists still cost only $`O(iB/j^4)`$ over intervals.
* The other target demands twice the clipped budget $`D=\lfloor BH/j^{10}\rfloor\ge R`$. The sum $X$ over internal read-span edges clipped at $W$ is then at most $2D$ when this target controls coding, since one step adds at most one. Shift averaging also limits that boundary sum to $`2X/W`$. Send snapshots for at most two extreme tiles. On other consuming tiles a boundary hit at least $W$ times pays $W$ toward the shifted sum and covers at most two incident snapshots up to a factor two. Remaining lists charge boundary entries and starts. The extra bits are $`O(iW+i(1+p/W)+iD/W)`$. After repetition $`K iD/W\le iB/j^7`$, $`KiW=iV`$ is negligible and the read estimate covers the other terms. A snapshot preserves all subsequent reference visits there.
* When both targets were attained, both charges transfer even if only one controlled coding. The losses are at most $`m(W+2)`$ sites and $`m(W+1)W`$ selected crossings, respectively. Relative to $`r_0`$ and $D$ the bounds are $`O(Zj^{18}a_0^2\ell/B)`$ and $`O(Zj^{18}a_0^2/B)`$. Both vanish uniformly. These charges can overlap. Neither proof adds them together.

The old [last-bit comparison](https://github.com/amcnamara/research-complexity/blob/e9efbae3f45845c6f8d7b61633a777e0dafa87e2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-172733-local-stops.md) has a different source and cut. Here the added conclusion over the read tradeoff is common changed sites with matching later work on the two exact decisions. It does not give this density after an unrestricted read. Nor can one require **all** departure histories through halt to agree. For example, copy the input in one rightward pass, decide by exhaustive enumeration after arrival on scratch space, then sweep the entire copy before announcing the verdict, using fresh, disjoint verdict-specific states. Every changed site from the suffix read sees a distinguishing departure. This is why the witness endpoint matters.

### Coverage and reproducibility

[Tests](stress.py) exhaust 174,760 change and low-edge profiles through width eight, with 10,795 tight fringe cases. The held-letter control gives eight matches and eight failures. In 384 finite scans with adjacent tile substitutions and nonblank initialization, the transferred endpoint has a different duration in 240 cases and falls below or above the target in 120 cases each. All protected lists agree. There are 405 exact integer schedule tests including 270 in the lighter regime. These test local operations and roundings, without testing MCSP labels.

[Lean](Sites.lean) checks the fringe restriction, list localization, movement balance, disjoint departure charges and simultaneous survival given marker agreement, retained subtrace equality and the loss bound. For `#print axioms`, `localize` uses `propext`, `fringe` also uses `Quot.sound`, and `singleCharge`, `bill` and `survive` use these plus `Classical.choice`. Construction of the traces, the loss estimates, circuit bounds, probability calculation and law are hand proofs.

Run from the repository root, with the sibling math workspace using Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-density
python3 -B "$d/stress.py"
f="$PWD/$d/Sites.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" --trust=0 -j2 -t0 -DwarningAsError=true "$f")
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

### Comparison and priority

[Thistlethwaite, simultaneous windows](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L119-L142) supplies the product and single catalogue charge. [Khanukov, adaptive splicing](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L99-L125) is particularly close on projection and adaptive records. [Cheraghchi et al., STACS 2021, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) explains the importance of excluding time $`N^{1.01}`$ even at arbitrarily small fixed exponents. The gain here is $`\mu/2`$ in the power of $N$, shrinking with $`\mu`$. Even under a linear read the extra factor $n$ leaves that limiting exponent unchanged. I found no implication in these comparisons of a single YES/NO coupling carrying the same changed sites and both later incident lists. Priority remains open.

I searched local program and historical records and compared the academic graph with the primary statements. The S2AG CS v2 snapshot of 2026-11-10 and arXiv 316 through 2026-12-25 have coverage gaps. Crossref to arXiv links date to July 2026. The [journal entry](https://doi.org/10.1007/s00224-022-10113-9) gave nine citations and 41 references. I could not resolve separate S2AG IDs for the STACS DOI or Zenodo records 25138444 and 25208675. Local vectors can lag publication. A stronger claim about unrestricted reads, or equality past the witnesses, needs separate evidence.
