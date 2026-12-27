# How simultaneous substitutions tolerate more slack

ONLINE · [One fixed enlargement](boundary.md) · [Projection ranks](projections.md) · Candidate hand proof

Fix a machine with the pair model of [the parent](../tape-online-claims/movement.md), and a set $E$ containing all $`2^n`$ honest words and having size at most $`2^{n+\Delta}`$. Every accepting path must end on a word in $E$. Require acceptance of all honest words. One arbitrary accepting path suffices for each. The control and work alphabet are fixed, the work tape starts blank and the input is separate, pausable and one-way. The word has $n$ pairs and a stationary end marker. A serial binary input can be grouped in pairs as in the parent. Odd lengths or extra symbols can be excluded. No paid step is removed by grouping. Count work-head moves, including preparation and processing after the last advance, through one verdict at halt. A decision made early may be held while draining remaining input without moving the work head.

Let $`p=\lceil\log_2 n\rceil`$ for $`n\ge2`$. With uniformly random data and their correct claims, for any fixed $`0\le\delta\lt1`$ and $`\Delta\le\delta n`$, except on a fraction at most $`2^{-n/(p(p+1))}`$ for large enough $n$, **every accepting path** uses at least

```math
\Omega\!\left(\frac{n^{2-\delta}}{(\log_2 n)^3}\right)
\qquad (8)
```

moves. The result covers deterministic machines and sound nondeterministic acceptance. The [separate-boundary estimate](boundary.md#price-the-two-cases-separately) gives a stronger time bound when its smaller slack hypothesis holds. Neither bound requires outputs during the scan or fresh starts. All probabilities refer to the same honest law, and the single set $E$ is fixed across all chosen paths, shifts, partitions and mixtures at this length.

## An inequality for records that vary with the input

Let $C$ be a nonempty set of honest words with $`D=n-\log_2|C|`$. Choose one witness for each word. Each witness partitions the pair positions into nonempty parts of size at most $h$. It assigns a record $`\rho`$ to each part. A record determines its set $`S_\rho`$ of positions, though other parts may vary between witnesses with that record. A nonempty record occurs at most once in a witness.

Let $`V_\rho`$ contain the distinct projections on $`S_\rho`$ from words in $C$ with this record. Require that for each **one reference witness** the Cartesian product of these sets across its parts is in $E$. Donors can vary independently with the part. This is a hypothesis on actual pasting. The separately tested unions in [equation (4)](boundary.md#a-ceiling-for-separate-tests-even-with-one-shared-enlargement) need not satisfy it.

Suppose records have a common prefix-free binary code and the sum of code lengths on one witness is at most $L$. Then

```math
K_h-\Delta\le 2\big((p+1)D+L\big),\qquad
K_h=n-\frac{n\log_2 h+2^p-1}{p}.
\qquad (9)
```

In particular the read multiplicity $`p+1`$ multiplies the cost of selecting the exceptional inputs. The local description price $L$ enters only with a constant factor.

**Proof.** Let $P$ be the uniform law on the data in $C$. For each occurring record let $`t_\rho`$ be its probability of occurrence and $`Q_\rho`$ the conditional law given occurrence. For this record write $`S=S_\rho`$ and $`U=U_S`$ for the set of data bits determining those pairs as in [equation (7)](projections.md#a-single-common-record). Write $`d(S)=|S|+b(S)`$ for the full log projection size. Denote binary entropy by $h_2$ and relative entropy in bits by $`D_2`$. The projection fibre bound and conditioning on the whole earlier prefix give

```math
d(S)-\log_2 |V_\rho|
\le |U|-H_{Q_\rho}(X_U)
\le \sum_{j\in U}\mathbb E_{Q_\rho}\,[1-h_2(u_j)],
\qquad (10)
```

where $`u_j`$ is the chance of one conditional on the preceding data under $`Q_\rho`$. Let $`v_j`$ be the corresponding chance under $P$ at that same prefix.

For two binary laws with probabilities $u,v$ of one, one has

```math
1-h_2(u)\le 2D_2(u\Vert v)+2(1-h_2(v)).
\qquad (11)
```

Indeed, normalize the squared masses of the second law to get a third law. Nonnegativity of relative entropy to this law gives
$`1-h_2(u)\le 2D_2(u\Vert v)+\log_2(1+(2v-1)^2)`$.
Use $`\ln(1+t)\le t`$ and $`1-h_2(v)\ge(2v-1)^2/(2\ln 2)`$. The latter follows by integrating the second derivative $`1/(v(1-v)\ln 2)\ge4/\ln 2`$ from the minimum at one half. Endpoints follow by continuity on the common support. A positive mass outside the second support gives infinite divergence and never arises here.

Weight (10) by $`t_\rho`$, apply (11) and sum over records. For the terms with $`v_j`$, undo the conditioning on each occurrence. On each actual witness every $j$ belongs to at most $`p+1`$ of the sets $U$, one for its data and at most one per lag. All deficits are nonnegative. Thus the sum of these terms is at most $`2(p+1)(n-H_P(X))=2(p+1)D`$. This step allows the partition to depend on the word.

For each record the other terms in (11), summed even over **all** $j$ before multiplying by two, cost $`D_2(Q_\rho\Vert P)=\log_2(1/t_\rho)`$ by the relative entropy chain rule and conditioning on an event. Witnesses were fixed before forming these laws. If $`a=\sum_\rho t_\rho`$, then $`a\ge1`$. For lengths $`\ell_\rho`$, the prefix code bound applied to the probability law $`t_\rho/a`$ gives

```math
\sum_\rho t_\rho\log_2(1/t_\rho)
\le \sum_\rho t_\rho\ell_\rho-a\log_2 a\le L .
```

Finally, for each reference the sum of its $`d(S)`$ is at least $`n+K_h`$ by [equation (5)](projections.md#the-product-for-an-arbitrary-partition). Its product of attainable projections has log size at most $`n+\Delta`$ by soundness. Subtract and take expectations. This proves (9).

## Which witnesses can be assembled?

Take $C$ to be the honest words having some accepting path of at most $`wc`$ moves, for integers $`1\le w,h\le n`$ and $`c\ge0`$. If this is empty there is nothing to prove. Select one such path per word. Use the following construction separately on each path.

1. Tile the work tape by consecutive intervals of width $w$. Across the $w$ possible offsets a unit move crosses one tile boundary in total. Choose an offset with at most $c$ crossings on this path. The offsets of different paths can disagree.
2. An input advance belongs to the tile of the work head **before** the transition. After each $h$ advances of a given tile, mark that tile, including when the last advance is also a crossing. This ends a window on the tile. Its next window starts with that tile's next use. At most $`s=\lfloor n/h\rfloor`$ marks occur. A slot means all uses in one such window, possibly in several visits. The owned indices of nonempty slots partition the input. A slot with steps but no advances can be left unchanged in the reference.
3. Split the chronology into visits at every crossing or mark and at halt. A visit stays in one slot up to and including the departing step. At most $`c+s+1`$ visits occur. Include a terminal state at the stop, allowing an empty terminal visit if necessary. Record each slot's visits in their own chronological order.

For each visit save the entry and exit control states, input cursors, held symbols, work offsets relative to the tile, and the kinds of endpoints, including direction, marks and terminal status. The exit is the configuration **after** the departing step. The cursor is the number of pairs consumed. Hence the consumed indices in a visit from $a$ to $b$ are exactly $`[a,b)`$. The last observed symbol may also be the one at $b$ if the head stays. Saving it covers even an entire visit during a pause. No elapsed times are transmitted.

For a slot following a mark on its tile, save the tile's contents when the new slot first enters. At a mark save the updated contents of the departed tile. These two copies agree in the reference because the tile is untouched between them. There is no initial charge for a virgin tile and no snapshot of a tile just for halting. Even a mark on the last advance is allowed its price. At most $`2s`$ snapshots are used. The held input symbol and the tile snapshot serve different purposes.

**Compatibility.** For a fixed reference, choose one matching donor per nonempty slot and keep the reference in the others. Paste each slot's whole sequence of visits in its assigned places in the reference order, translating the donor's tile to the reference tile. The slot record gives its ordered positions and enforces every boundary state, cursor and relative work position. The initial head position is the reference's. Blank starting contents agree on all first visits. At later visits, a tile still has what the chosen donor wrote there, or starts at the common snapshot when the donor changes. Writes on a departing step belong to the departed tile. At a simultaneous crossing and mark the saved state and entering position enforce the crossing, and the snapshot enforces future reuse of the departed tile. All consumed symbols are supplied by their owners. A symbol seen before its owner's visit is the held symbol in the intervening records and agrees at the handover. At halt the terminal state gives the reference verdict. Induction over visits proves legality even when durations differ, and even when a donor used different nondeterministic choices.

Thus **every** product choice for this reference yields an accepted word. Distinct choices of projected tuples give distinct words because ownership is disjoint. The newly assembled path need not be fast. No composition of independent choices for two different reference partitions is used.

## Record cost and movement

Put $`g=\max(1,\lceil\log_2|\Gamma|\rceil)`$, $`a_0=\lceil\log_2 q\rceil`$ for $q$ control states and
$`\lambda=4p+2a_0+48`$.
For a common prefix code at the fixed parameters use fixed-width fields per visit. Two cursors and two relative work offsets, including one cell outside either end, need at most $`4(p+2)`$ bits. Two states use $`2a_0`$ bits. The remaining forty bits suffice for two held symbols from five choices, two endpoint types (initial, terminal, crossing left or right, mark and their applicable combinations), two snapshot flags and the end-of-list flag. A flagged snapshot uses $`wg`$ more bits. No absolute tile name is needed. Equal local records already determine equal owned positions and a translated slot can be used at the indicated reference location. Thus

```math
L\le \lambda(c+s+1)+2gws .
\qquad (12)
```

The term $`2gws`$ pays separately for stored information. Long stationary work inside a visit is unrestricted. Formulas (9) and (12) give the finite bound

```math
\Pr_H[\text{some accepting path has at most }wc\text{ moves}]
\le \min\{1,\ 2^{-(K_h-\Delta-2L)/(2(p+1))}\}.
\qquad (13)
```

For a bound uniform in the slack, choose

```math
h=\left\lfloor 2^{(1-\Delta/n)p-6}\right\rfloor,\qquad
w=\left\lfloor\frac{h}{8gp}\right\rfloor,\qquad
c=\left\lfloor\frac{n}{4\lambda p}\right\rfloor .
```

Assume $`h\ge\max(4\lambda p,8gp)`$. Then $`K_h\ge\Delta+4n/p`$, since $`2^p\lt 2n`$. The four costs $`\lambda c,\lambda s,\lambda,2gws`$ are each at most $`n/(4p)`$. Consequently the right side of (13) is at most $`2^{-n/(p(p+1))}`$, and $`wc\ge nh/(128g\lambda p^2)`$. This proves (8). Even for varying slack the guarantee is superlinear whenever $`n^{1-\Delta/n}/p^3\to\infty`$. For example this includes $`\Delta\le n-(3+\varepsilon)n\log_2 p/p`$ with fixed $`\varepsilon\gt0`$.

## A check using only the common record

One can avoid (11) and all local conditioning at the expense of a weaker movement bound. Group paths by the entire chronological record, including the shift, after-step state, cursor, held symbol and event type at each crossing or mark. At a mark save one snapshot and the new offset if staying inside. Tile locations follow from the initial shift and directions. As in the [REUSE count](../tape-reuse/motion.md) at `60a3ff3e5aa08113f29e07db9e3fc87bef15d439`, with $`r=c+s`$ there are at most

```math
w(r+1)\binom{n+r}{r}(25q)^r(w2^{wg})^s
```

records. There are five event types and five possible held symbols. Monotone cursors cost the binomial factor. Each class permits simultaneous substitutions, so multiply this count by $`2^{-(K_h-\Delta)/(p+1)}`$ by (7). This comparison charges the entire compressed description once for each class and needs no compatibility between classes. The stronger (13) instead pays each local description explicitly and applies the multiplicity factor to the rarity of fast inputs.

All these inequalities are structural. They do not require any decision about membership of a mixture beyond the one guaranteed by soundness. Independent review of the visit construction and the adaptive entropy accounting remains open.

## Precedents and a finite check

The starting points for simultaneous splicing are [Thistlethwaite, §3 at the December source revision](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L86-L129) and [Khanukov, v1.0.1 on local compatibility](https://github.com/khanukov/mcsp-adaptive-splicing/blob/v1.0.1/paper.tex#L66-L95). They provide precedents for shifted tilings, local records with snapshots and independent donors. Here the interface depends on the sequence of consumed positions and the input symbols held during stalls. The comparison uses neither paper's claimed time bound. The [WINDOW analysis](../tape-window-joint/joint.md) at `60a3ff3e5aa08113f29e07db9e3fc87bef15d439` points out the risk in adding marginal credits when pricing only the joint record. In (9) the extra credit comes from ranks specific to the honest graph, and (12) pays for the individual descriptions.

[The finite test](adaptive.py) takes three positions. Each of the eight honest words is absent or has one of five partitions. Each part is its own local record. Across all 1,679,615 nonempty assignments, including 1,678,340 with varying partitions, the test compares the weighted support deficit to the occurrence and rarity costs before Kraft's inequality. It also checks the bound with the actual mean rank and **one** union of all reference products and honest words. It uses integer comparisons after exponentiation. In 34,924 assignments that union filled the entire singleton product. Run `python3 -B adaptive.py` here. This test checks counting only. It gives no verification of tape pasting or the asymptotic estimate.
