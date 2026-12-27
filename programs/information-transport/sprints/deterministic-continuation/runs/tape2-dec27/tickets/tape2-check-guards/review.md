# Guarded prefixes and the cost before the cut

**CHECK · confirmed within the assignment.** I checked [tape2-prefix-guards, guards.md](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/guards.md#L11-L127) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf` for [update](../../../../../../OBLIGATIONS.md). I confirm the simultaneous family, the labels and exact matched cost, (5) and its earlier-motion implication. The review excludes the control language, optimality, other extensions and later revisions.

**Exposure and test.** This is a reused review session. I had checked last-bit retention, simultaneous intervals, paired choices, a joint bound, a common-list law and a read tradeoff. I knew the restriction, polynomial projection, held-symbol, catalogue and clipping methods and had seen supervisor comparisons, titles and summaries about wrong columns, read scales and controls. The [statement-only freeze](../../results/tape2-check-guards.json) at 17:40:32 UTC on 27 December 2026 preceded reading this evidence. My tests tried to pay for a defect by removing selected bundles, to lose a gate at the guard, and to hide seed information in the choice of witness or in returns outside the old span. Below I count crossings on the entire time interval of each copy and split tiles into two classes. This avoids assuming a diameter estimate for repeated names.

## Family and gate counts

Use the question's binary logs, floors, ceilings and increasing addresses. Fix rational $`0\lt\mu\lt1/8`$ and fixed $`0\lt\epsilon\lt1/2`$. With $`N=2^n`$ write

```math
\begin{aligned}
S&=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad B=SL,\quad
k=\lfloor L/16\rfloor,\quad R=2^{4k+5},\\[0pt]
m&=\lfloor(1-\epsilon)B\rfloor,\quad a=\lceil\log m\rceil,\quad
b=m+(R/2)2^a,\quad q=2^{\lfloor\log(\epsilon B/8)/2\rfloor}.
\end{aligned}
```

The fields $`(z,Z,y,X,D_1,D_2,r_1,r_2,p)`$ have widths $`(1,d,1,4k,1,1,1,1,a)`$ with $`d=n-a-4k-6`$. Write $`D=N/R`$, so $`2^{d+a}=D/2`$. Eventually $`d\ge3`$, $`k\ge1`$ and $`\log q\le a`$. I rechecked the [earlier lookup and substitution argument](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md#L85-L106) with these widths and target $`c=S-2k-3`$.

Use the same uniform seed of $`q^2`$ bits $U$ in the descriptions of both experiments. For either $`\beta\in\{0,1\}`$ and every payload $u$ of $m$ bits, use a core $`G(Z,y,r_1,r_2,p)`$. At $`y=0`$ use the following disjoint regions.

* On $Z$ starting with zero, let $x$ be the low $`\log q`$ bits of $p$. Use $`U_{x,P_w(x)}`$, where the remaining bits $w$ of $`(Z,p)`$ specify coefficients over the field of order $q$, low coefficients first and zero padded at the high end. Fix the polynomial basis in advance. Distinct names give distinct formal polynomials of degree at most $`d_0=\lceil4/\mu\rceil`$ eventually since $`\log q=(\mu/2+o(1))n`$.
* Start the leading-10 region at $`r_1`$. The leading-110 marker is one. The final $Z$ has $u$ left-padded with zeros to $`2^a`$ entries. Other entries are zero.

At $`y=1`$ only the final $Z$ is live. It has $`E_\beta(p)`$, one except for $`\beta`$ at the final $p$. All changes below are confined to the leading-10 region at $`y=0`$.

**Budget.** Charge one per binary AND, binary OR and unary NOT. Inputs, fan-out and output choice are free. Write $C$ for minimum gate count, so YES means $`C\le S`$. A nonconstant output permits propagating constants away, including after fixing unused inputs. Thus free or paid constants give the same minima here. For each $`t\in\{m,q^2\}`$ let $`w_0=2^{\lceil\log(L^2)\rceil}`$ and $`p_0=L-4\lceil\log L\rceil`$. Decode rows and columns by shared binary prefixes. Group column indicators in groups of at most $`p_0`$ and form all their subset ORs by adding one element at a time. Only the last $`\lceil t/w_0\rceil`$ rows need combining, even when padding almost doubles the length. OR one choice per group, mask by the row and OR the rows. This costs at most

```math
\lceil t/w_0\rceil(\lceil w_0/p_0\rceil+1)
+\lceil w_0/p_0\rceil 2^{p_0}
+O(t/w_0+w_0+n)=t/L+o(S).
```

Indeed $`2^{p_0}\le S/L^4`$, and $`w_0=\Theta(L^2)`$. Horner evaluation with binary convolution and fixed linear reduction, tests and routing cost $`O_\mu(n^2)`$. Since $`\epsilon B/32\lt q^2\le\epsilon B/8`$, the start costs at most $`(1-7\epsilon/8+o(1))S\lt c`$.

**Exact cost.** In the scratch region build $`r_1\lor F`$ from $`F=0`$. To add one address to $F$, replace $`r_1`$ by $`r_1\lor r_2`$, feed each point literal in turn by substituting into $`r_2`$, then set $`r_2=1`$. A positive literal uses AND. For a negative one, three successive substitutions give $`\neg(\neg r_2\lor x_i)`$. Feeding a single new gate to every use of a primary input in a minimum circuit increases cost by at most one. Fixing the final constant costs nothing by propagation. The marker and a zero survive, including midway through a point.

Evaluating at $`r_1=0`$ distinguishes all subsets of the $`2^{d-2+a}=D/8`$ points. Padded gate lists, including the output choice, bound the log of the full YES catalogue by

```math
Z_0=\log\big((n+S+2)(3(n+S+2)^2)^S\big)=(2+o(1))B.
```

Since $`D/8\gg B`$, restarting for each subset must produce a path above $c$. The predecessor of its first strict crossing costs exactly $c$. Fix all ties in advance as in the pin. The hard core can depend on $`U,u,\beta`$ and need not be efficiently found. The field region is invariant. This fixes the family before choosing a machine.

**Addresses and upper costs.** Partition $X$ into $k$ pairs of two-bit bundles in order. Choose one bundle per pair for $A$. For any set $T$ of bundles let $`X_T`$ conjoin all their bits, with the empty conjunction one. Use the first $`N-b`$ entries of $`G\land(\neg z\lor X_A)`$. The zero half recovers $u$ and the marker in the one half recovers $A$, so the $`2^{m+k}`$ rows are distinct for each seed and experiment. The last $`y=1`$ block has exactly $`2^{4k+4+a}=(R/2)2^a`$ entries. Immediately before it are the last $m$ entries with $`z=1`$, final $Z$, $`y=0`$, and $`X,D_1,D_2,r_1,r_2`$ all ones. They start at $`p=2^a-m`$. The preceding address is padded when this is positive and in the previous scratch-bit setting when it is zero. Thus the column $`s_\beta(v,T)=v\,\Vert\,\mathrm{table}(E_\beta(p)\land X_T)`$ replaces precisely these $m$ bits and the final block, in the specified field order.

For $`v=u`$ and $`T\subseteq A`$ use

```math
G\land\left(\neg z\lor\left(X_T\land(y\lor X_{A\setminus T})\right)\right).
```

The zero half is unchanged. In the one half only the final block can use a live $`y=1`$ entry. For a proper subset the inner mask takes $`2k`$ gates even for empty $T$, omitting the vacuous AND. Three more gates suffice. At $`T=A`$ use just $`X_A`$ inside the OR, saving one gate.

**Could a cheaper shared circuit change a label?** On correct payload let $`t=2|A\cup T|`$. Set all but one of the union variables to one successively. Each costs at least one direct reader by propagation. At $`z=1`$ use the marker for $A$ and a nonfinal $p$ in the last block for $T$, with the other bits of $X$ one. These witnesses survive all earlier fixings. The zero half keeps the restriction nonconstant. Fix any unused bits of $X$ to one. With the remaining bit $x$, the cofactors in order $`(z,x)`$ satisfy

```math
F_{00}=F_{01}=F_{11}=G,\qquad F_{10}\ne G.
```

Both selectors matter. If just one gate read the selectors directly it would take both, making the mixed corners symmetric. Thus at least two distinct gates read the selectors directly. Take the last in a topological order of the output cone. On the diagonal choose zero for AND, one for OR, either value for NOT. All direct readers simplify away and this last one becomes constant. Since the output is nonconstant, a successor exists and disappears as well. It cannot be a direct reader by the choice of order. This proves cost at least $`c+t-1+3`$ despite sharing. This lower bound equals $`S-1`$ for $`T=A`$ and is at least $`S+1`$ for even one forbidden bundle.

For $`v\ne u`$ or a literal final flip of a displayed YES the same witnesses avoid the damage. Fix the whole union to one, then each other bit of $X$ to one. A toggled bit outside the union takes any chosen erroneous address to an intact copy with both relevant masks still passing. This witnesses essentiality in either direction of error, even at $`T=\varnothing`$. The defect is now confined to $`D_1=D_2=1`$. The same toggle test first pays for $`D_1=1`$ and then for $`D_2=0`$, which restores $G$. Consequently the cost is at least $`c+4k+2=S+2k-1\ge S+1`$. This covers both last-bit values. No label compares experiments.

## Motion on a single accepting path

Fix one exact full-domain deterministic decider or one full-domain sound, complete locally nondeterministic recognizer after the family. Use finite control and alphabet, a blank integer work tape with one head, and a separate forward input with pauses and a permanent marker. A step reads both scanned symbols and can write only at the work departure site, move at most one cell, and advance the input by zero or one. There is no clock, position signal, length information, advice, reset or feedback. Drain early verdicts with stationary work head and charge all steps. Use a cut immediately after $`i\in[N-b,N]`$ advances, before the next inspection. Let $P$ count earlier work moves including this landing, $I$ be the internal edges of the range reached including start and landing, and $`H_e`$ the crossings after the cut through halt. Write $`X_s=\sum_{e\in I}\min\{s,H_e\}`$.

I checked the [record estimate for repeated names](https://github.com/amcnamara/research-complexity/blob/79972a714f7be3dd35087fe12e14b4300e4bdde8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-density/density.md#one-representative-per-name-allowing-partial-copies) and used the following variant. Restrict attention to $`P\le N^2`$, since larger $P$ suffices directly. Select the field region at $`z=0`$, $Z$ beginning with zero, $`y=0`$. As $x$ varies each physical copy occupies $q$ consecutive positions. All $X$ and four other bits are free. Thus

```math
M=\frac{D}{4q}\ \text{names},\qquad J=16\cdot 2^{4k}=R/2\ \text{copies per name},\qquad qJM=N/8 .
```

All these advances precede the first allowed cut. With $`g\ge1`$ bits per work symbol choose

```math
K=\lfloor q/(2d_0)\rfloor,\quad h=\lfloor Kq/2\rfloor,\quad
W=\lfloor h/(128g)\rfloor .
```

Here $`h,W=\Theta(B)`$ and $`W\le B`$ eventually. Fix one translation of the work grid of width $W$. Let $`C_0`$ count all earlier grid crossings, and let $V$ sum $`\min\{W,H_e\}`$ on grid edges in $I$.

**One representative or many crossings.** For a physical copy list all grid crossing times from the departure of its first advance up to, but excluding, the departure of its last advance. This includes any intervening pauses. An empty list suffices for all the advancing departures to lie in one tile. Pick one such copy for each name admitting one. Write $F$ for the number picked. The crossing lists are disjoint because the physical input intervals are disjoint. Each missing name has $J$ nonempty lists. Hence

```math
JM\le C_0+JF .
```

A leave-and-return during a pause can cause a charge even when all advancing departures are in one tile. There is no converse assumption. Entropy is counted only on the $F$ distinct names. Any $K$ reveal at least $`Kq-d_0\binom K2\ge h`$ different seed bits, by the polynomial root bound on each pair.

### Disjoint substitutions with two kinds of tile

A visit uses a maximal sequence of steps departing from one tile, split also at marks and at the cut. A crossing belongs to the departing tile.

1. In a tile with at least $K$ representatives, order them by input. Take consecutive full groups of $K$. Mark immediately after the last selected advance of each group, including the final full one. Give it all of the tile's earlier visits since initialization or the previous mark, through this mark. The last partial group and any tail stay fixed. Record the updated tile at every incident mark. This class always restores the tape at the end of its portion.
2. Pool tiles containing between one and $`K-1`$ representatives in spatial order. Close each group when it first reaches $K$. It has fewer than $`2K`$ representatives on at most $K$ tiles. Keep the first $K$ for the projection, give the group the entire histories of all its tiles and leave an incomplete pool fixed. Only this class can change a tile at the cut.

Let $H$ count the full groups before exclusions. Since a tile of the first kind with $j$ full groups holds fewer than $`(j+1)K\le2jK`$ representatives, $`F\le 2KH+K`$. Discard a group of the second kind if any owned tile contains a span extreme, the cut or halt site, a later advancing departure, or touches an edge of $I$ with $`H_e\ge W`$. Each such tile has at most one owner. This removes at most

```math
4+b+2V/W
```

groups. A retained whole tile was visited before the cut and misses both extremes, so both its boundary edges belong to $I$. Each later visit enters and exits with the input stationary. There are at most $`2W`$ per retained tile and at most $`2V`$ in total. The exclusion protects against returns from outside the range, however long the excursion. A stationary terminal action can mark a halt on landing.

**Records.** Fix the length and machine. Give each retained group its own binary record with the shift, cut, kind, $K$ physical copy indices in order, tiles, portion flags and visit lists in local order. For earlier visits save entry and exit states, relative head positions, cursors, held symbols including the marker and boundary flags. The record can include the next symbol at the cut even though the path has yet to inspect it. Include initial or marked endpoint information as above. Earlier positions and visit counts fit $`O(n)`$ bits each under the cap. For each later visit of a retained whole tile, entry and exit sides, states, held letter and terminal flags cost only a constant. No later timestamp or cursor is necessary. Store list lengths in the headers. The total bit length is bounded by

```math
2gWH+O_{\mathcal M}\big(n(C_0+H+1+KH)+V\big).
```

Indeed there are at most $`C_0+H+1`$ earlier visits across all tiles after marking, at most two snapshots per group of the first kind, and at most $K$ tiles per group of the second. Arbitrarily long runs of holds need no extra fields.

**Why independent donors work.** For a record $e$, let $`\mathcal P_e`$ consist of the patterns at its $K$ selected copies realized by any occurrence on a capped accepting path in the question. Allow both experiments, all payloads, selections, extensions, cuts and translations. Physical indices alone identify the selected coordinates. Fix a reference path. Independently for each retained group choose a donor attaining any pattern for its record.

Replay the reference sequence of visits, using donor visits for the owned pieces. Entry and exit cursors fix the earlier consumed intervals. Assign these intervals their donor letters, leaving reference intervals and the entire later input unchanged. A chain of holds crossing visits sees a common symbol because each endpoint agrees with the reference up to the consuming step or marker. Inside a visit use the donor's own transitions. Each portion starts blank, at a matching snapshot, or continuing its own donor's history. A crossing writes only at departure, even if it coincides with a mark. No other tile can alter that history. Snapshots restore the reference contents for the untouched tail.

After the cut a changed tile continues with its own ordered donor visits. Its entry and exit sides fix the head locations. Even if the donor used a different later cursor, these visits consume nothing and agree on the held letter. All later advances and all excursions through untouched tiles use the reference. Endpoint states join, the terminal verdict agrees, and elapsed time is invisible. Each guessed local step is still permissible. Thus every choice gives a legal accepting path. Different tuples differ on disjoint selected input positions. The resulting words need not satisfy any promise. Full-domain soundness gives, summing once per retained group,

```math
\sum_e\log|\mathcal P_e|\le Z_0 .
```

### Original seed probability and motion accounting

A fixed short record of length at most $`h/4`$ with fewer than $`2^{h/2}`$ patterns can occur on at most $`2^{-h/2}`$ of the original uniform seeds. Its selected copies reveal at least $h$ specified independent coordinates. Equivalently, pick one offending witness per bad seed and erase $h$ such bits in canonical order. Its record and pattern recover the erased bits. Summing over the fewer than $`2^{1+h/4}`$ short records costs at most $`2^{1-h/4}\le2^{-\delta B}`$ for some $`\delta\gt0`$. There is no conditioning on a payload, path, running time or grid.

On every remaining seed all short records on any one path therefore account for at most $`2Z_0/h`$ groups. Long records each pay more than $`h/4`$ bits. The exclusions and length estimate give

```math
H\le4+b+2V/W+2Z_0/h+
\frac4h\Big(2gWH+O_{\mathcal M}\big(n(C_0+H+1+KH)+V\big)\Big).
```

Absorb the terms proportional to $H$ since $`8gW/h\le1/16`$ and $`n(K+1)=o(h)`$. Using $`F\le2KH+K`$ and $`Kq=\Theta(h)`$ gives, with an integer constant $`A_0`$ and $`E=B(1+b)`$,

```math
qF\le A_0(E+nC_0+V).
```

For large $n$ we have $`Jn\le q`$ since $`R=O(S^{1/4})`$. Multiply the missing-name bound by $q$ and apply this record estimate on each grid. Sum over all $W$ translations. Each earlier unit move crosses exactly one translated boundary. Each internal edge contributes to exactly one later sum, yielding $`X_W\le X_B`$. The result is

```math
WqJM\le (A_0+1)qP+JA_0(WE+X_W).
```

Divide by $W$. Now $`JE=O(R^2B^2)=o(N)`$ since $`5\mu/2\lt1`$. Also $`q/W=O(1/q)`$, $`J/W=O(R/B)`$ and $`qJM=N/8`$. This proves for a fixed $`\eta\gt0`$

```math
P/q+R X_B/B\ \ge\ \eta N .
```

**Deterministic verdict.** Confirmed simultaneously for both experiments, every $`u,A`$, every accepting extension of the prefix to length $N$ and every indicated cut. The constants may depend on the fixed machine and parameters. The work through a cut is fixed by the consumed prefix in the deterministic model.

**Guessed-path verdict.** Confirmed on every accepting path with the same simultaneous scope for each fixed locally nondeterministic machine. Soundness on all words supports the catalogue argument. Completeness supplies a path on YES. Distinct extensions may use different guesses. No transfer to a rejecting path is required.

**Earlier moves.** In either case $`O(RB)`$ remaining steps on that path give $`R X_B/B=O(R^2)=o(N)`$. Therefore $`P=\Omega(Nq)=\Omega(N\sqrt B)`$ already through the cut.

## Comparison and limits

The [previous density bound](https://github.com/amcnamara/research-complexity/blob/79972a714f7be3dd35087fe12e14b4300e4bdde8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-density/density.md#a-clipped-bound-and-a-local-bound) used $`D/(2q)`$ names with $`16\cdot2^{2k}`$ active copies apiece. Halving the names and using $`16\cdot2^{4k}`$ copies makes the selected volume a constant fraction of the input. The gain requires the extra gate in the asymmetric restriction. The [earlier majority-selector proof](https://github.com/amcnamara/research-complexity/blob/b584209014d568609fba1c7cef7a510075d78310/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-swap/majority.md#exact-price-of-the-majority-selector) also uses a last reader. Here the unequal mixed corners force multiple readers even with only two distinct cofactor functions. Compare [Jukna, Theorems 1.28 and 1.29](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=45) on fan-out and successor elimination and [Carmosino, Dang and Jackman, Theorem 13](https://arxiv.org/pdf/2602.17942#page=11) on circuit simplification. Allowing an arbitrary binary implication gate would invalidate the three-gate price.

The exchange uses the product idea in [Thistlethwaite's simultaneous splicing lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L129-L142) and the record probability method in [Khanukov's splicing and counting argument](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L99-L125). The present calculation handles identical repetitions, unbounded visit durations and later costs clipped only on old edges. I used the local proofs above to check those points. The $`\sqrt B`$ gain depends on the threshold exponent. It supplies no fixed exponent gain uniform as $`\mu`$ decreases and hence does not give the premise of [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3). The first remaining issue for update is forcing a further cost after expensive preparation. This review gives no lower bound for a specified rejected continuation.

I searched the shared program index by clipping, crossing records, MCSP, cofactors and reader elimination, and checked the cited source statements. The academic graph covered S2AG CS v2 dated 2026-11-10, arXiv 316 through 2026-12-25 and Crossref to arXiv through 2026-07. In both citation directions I found 9 citing and 41 referenced records for the [journal MCSP entry](https://doi.org/10.1007/s00224-022-10113-9), 15 and 0 for [Jukna](https://doi.org/10.1007/978-3-642-24508-4), 0 and 42 for [arXiv 2602.17942](https://arxiv.org/abs/2602.17942). The [STACS identifier](https://doi.org/10.4230/LIPIcs.STACS.2021.23) and deposits [25138444](https://doi.org/10.5281/zenodo.25138444) and [25208675](https://doi.org/10.5281/zenodo.25208675) had no resolved S2AG record. The index has incomplete coverage. Priority remains open.

## Reproduction

From the repository root use the following commands. The comparisons guard against accidentally testing a different parent.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-guards
p=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards
rev=5c7b66a1619ec5eb7a5687129f8af64e00191fdf
for f in Guard.lean formal.py corners.py
do
  git show "$rev:$p/$f" | cmp - "$p/$f" || exit 1
done
python3 -B "$p/formal.py"
python3 -B "$p/corners.py"
python3 -B "$d/audit.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "../$d/Copies.lean")
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

* [Copies.lean](Copies.lean) proves `charge`, `perGrid` and `sweep`. Lean 4.19.0 lists `propext`, `Classical.choice` and `Quot.sound` for each. It uses the grid data, distinct crossing times in the lists, inclusion in all crossings, the record bound and $`Jn\le q`$ as hypotheses. Identifying those lists with trajectories, deriving the record bound, evaluating the translated sums and taking asymptotics are hand arguments.
* The pinned [Guard.lean](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/Guard.lean) replayed with the [shared circuit model](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/Loss.lean). The three-gate and restriction theorems use at most the same three axioms. The actual restrictions of these tables and exact saturation remain hand arguments. The pinned [finite check](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/corners.py) replayed 2,048 label cases at threshold 13.
* My [audit.py](audit.py) enumerates semantic wire sets of shared circuits. It excludes cost below $`C(G)+3`$ for 180 mixed-corner functions with nonconstant two-input $G$ of cost at most three. Twelve direct guard costs were attained within five gates. A separate one-pair model with both scratch bits checks 96 prefixes, 192 positive entries and their flips, 192 forbidden requests with matching payload and 4,736 wrong payloads. It includes $`m=3,4`$ at $`a=2`$. It checks the restriction witnesses without assuming an exact cost for those toy cores.
* The audit also tests 36 rounded integer budgets and 59,049 walk and shift combinations. It found 4,374 excursions hidden between advancing departures and 13,637 instances of strict clipping. These finite tests support the checks of the general arguments and supply no asymptotic premise.
