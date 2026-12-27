# Repeated field chunks force more motion before the payload

**PREFIX · candidate for [update](../../../../../../OBLIGATIONS.md).** At the first cut in [the paired-choice experiment](../tape2-source/late.md), suppose a matching YES takes $`O(RSL)`$ further steps. For $`k=\lfloor L/16\rfloor`$, outside seed mass $`2^{-\Omega(SL)}`$, the earlier work head has already made

```math
\Omega\left(\frac{N\sqrt{SL}}{R}\,16\cdot 2^{2k}\right)
=\Omega\left(N S^{3/8}\sqrt L\right)
```

unit moves. This improves the [one-occurrence charge (10)](../tape2-scale-residual/decision.md#how-much-must-the-simulator-spend-before-the-first-cut) by a factor of order $`S^{1/8}`$. The estimate includes all motion through the cut. On runs within a constant of this new scale, almost every different chunk requires a long walk **inside every active copy**. A machine can use the intervening zeros, or represent the input in any way it chooses.

The key is the order of selection. Fix the entire path and a grid on the work tape. For each different chunk, look for **any one copy** read locally. Count at most one such representative in the information argument. If few representatives exist, almost every chunk has to travel on **all** copies. The information in repeated bits is never multiplied.

## Model and exact rows

Use [SOURCE](../tape2-source/late.md) at `c84c83f65b2f928ee26f1b5ff192483c34b193fa`, [CHECK](../tape2-check-choices/review.md) at `b0da71b40278269c5fb385cd4785a949ae98cabe` and [SCALE](../tape2-scale-residual/decision.md) at `d9da0748e11e16d43837d7498a55df5aa197a0a1`. With binary logs put

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad B=SL,\quad
m=\lfloor(1-\epsilon)B\rfloor,\quad a=\lceil\log m\rceil,\\[0pt]
1&\le k\le\lfloor L/16\rfloor,\quad R=2^{4k+5},\quad D=N/R,\quad
d=n-a-4k-5,\quad b=m+(R/2)2^a,\\[0pt]
q&=2^{\lfloor(\log(\epsilon B/8))/2\rfloor},\quad d_0=\lceil4/\mu\rceil,\quad
J=16\cdot 2^{2k},\quad M=D/(2q).
\end{aligned}
```

Fix rational $`0\lt\mu\lt1/8`$ and fixed $`0\lt\epsilon\lt1/2`$. In particular $`q^2=\Theta_\epsilon(B)`$, $`J^2=8R`$ and $`nJ=o(q)`$ uniformly in the displayed range of $k$. Use binary AND, OR and unary NOT with free inputs, fan-out and output selection, and either free or unit-cost constants. Use the full table in increasing order with fields

```math
(Z,y,X,D_1,D_2,r_1,r_2,p)
\quad\text{of widths}\quad (d,1,4k,1,1,1,1,a).
```

For clarity one can fix the first monic irreducible in binary coefficient order for the field of size $q$, with low coefficient blocks first and high zero padding. At each draw use the first exact core prescribed by the following rule. In the leading-10 region of $Z$ with $`y=0`$ start from $`r_1`$, enumerate subsets of the available points in lexicographic indicator order, and within each use increasing points and a fixed literal order in [SOURCE's one-gate substitutions](../tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation). Take the first path reaching cost above $`c=S-2k-1`$, and the immediate predecessor on that path at its first crossing. Here every subset's path starts afresh. Minimum cost can be determined by finite search. The initial cost is at most $`(1-7\epsilon/8+o(1))S`$ by packing the field data and payload, and $`2^{D/4}`$ distinct endpoints exceed the size of the full YES catalogue. Each substitution increases cost by at most one, so that predecessor has minimum cost $c$. Propagation preserves the minimum of the nonconstant core with either treatment of constants. No efficiency of this selection is assumed.

Use the other regions and endpoints exactly as in SOURCE. The seed $U$ consists of $`q^2`$ fair independent bits. Independently take a uniform $m$-bit string $u$ and a uniform $A$ choosing one two-variable bundle of each of $k$ pairs. Use either fixed experiment bit $`\beta`$ or their fair mixture. Up to the first cut after $`N-b`$ advances the table is the core AND the conjunction $`X_A`$ of selected variables. In the last $`y=0`$ block the core is $u$ padded on the left by zeros. The ending is a string $v$ of length $m$ followed by the final $`y=1`$ block with values $`E_\beta(p)\land X_T`$, where $`E_\beta`$ is one except for $`\beta`$ at the last $p$. By the [reviewed labels](../tape2-check-choices/review.md#label-audit) the answer is YES exactly for $`v=u`$ and $`T\subseteq A`$. Matching uses at most $`2k+1`$ gates beyond the core. A discrepancy costs at least two extra gates against the one gate of slack by restriction. Flipping the literal last bit of a matching YES gives NO. The construction and core selection precede the machine. The proof works equally for **every** fixed admissible selection of the cores since it only uses the field region and the full YES catalogue.

Use one fixed full-domain exact decider with finite state and alphabet, a blank two-way work tape, one local work head moving at most one and writing only the scanned site, and a separate pausable forward input with permanent marker. No length, threshold, clock, position observation, advice, reset or support signal is supplied. Charge through one verdict including all delays. Drain after early decisions with stationary work head. The lower bound even permits any initialization common to the parameter pair, and local nondeterminism with soundness on every accepting path. Fix a machine after fixing the law.

## A clipped bound and a local bound

For all sufficiently large $n$, outside original seed mass $`2^{-\Omega_{\mu,\epsilon,\mathcal M}(B)}`$, simultaneously for either experiment, every $`u,A`$, every accepting path on every extension of its prefix to length $N$ and every cut $`i\in[N-b,N]`$, write $P$ for work moves through advance $i$. The cut precedes the next inspection. Let $I$ be the edges between the extreme work positions reached through the cut, including the starting and landing sites. Let $`H_e`$ count later moves across $e$ in either direction through halt, and set

```math
X_s=\sum_{e\in I}\min\{s,H_e\}.
```

The following bounds hold with constants depending only on the machine $`\mathcal M`$, $`\mu`$ and $`\epsilon`$.

```math
\frac{P}{Jq}+\frac{X_B}{B}\ \ge\ c_1 D . \qquad (1)
```

For the local statement take the leading-zero $Z$ region at $`y=0`$. The low $`\log q`$ bits $x$ of $p$ vary over a chunk. Denote the other bits of $`(Z,p)`$ by $w$. An active copy consists of the $q$ consecutive entries at these fixed higher bits with one fixed $X$ satisfying $`X_A=1`$ and fixed $`D_1,D_2,r_1,r_2`$. Every entry is $`U_{x,P_w(x)}`$ for the indicated field polynomial. There are $M$ different names $w$, and exactly $J$ disjoint copies for each. Indeed $`2k`$ of the $`4k`$ bits in $X$ are constrained, and all four other bits are free. Inactive blocks never enter this count. All these copies end before the first cut.

For each copy measure the diameter of the old work-head sites **at the $q$ advancing steps**. Denote by $Y$ the sum of these diameters over the $`MJ`$ copies. The time segments from the first to last such old site within each copy are disjoint. A work move can be counted in only one segment, so $`Y\le P`$. We prove

```math
D\ \le\ C_1\left(\frac{Y}{Jq}+\frac{nP}{B}+\frac{X_B}{B}\right). \qquad (2)
```

In particular if $`P=o(DB/n)`$ and $`X_B=o(DB)`$, then for all but $`o(M)`$ names **every single copy** has diameter $`\Omega(B)`$. This last assertion follows from the proof below, beyond the sum in (2). It applies when $`P=O(DJq)`$ and remaining time is $`O(RB)`$. Thus even a storage scheme that does expensive rearrangement in the zero regions must usually move during the copies themselves or pay a larger bill elsewhere.

## One representative per name, allowing partial copies

Here is a stronger concentration estimate. Set $`r=q`$ for (1) and (2). More generally fix any integer sequence $`n^2\le r\le q`$, and put

```math
K=\lfloor r/(4d_0)\rfloor,\qquad h=\lfloor Kr/2\rfloor,\qquad
W=\lfloor h/(64g)\rfloor,
```

where $`g\ge1`$ bits encode one work symbol. Write $`\rho_r(w)`$ for the minimum, over active copies of $w$ and over sets of $r$ advances **within one such copy**, of the diameter of the old sites of those advances. Repeated visits to a site count according to their distinct input positions. Outside seed mass $`2^{-\Omega(r^2)}`$ for this choice of $r$, with the same path and cut quantifiers,

```math
r\sum_w\left(1-\frac{\rho_r(w)}{W}\right)_+
\ \le\ C_2\left(B+h b+\frac{nP+X_W}{W}\right). \qquad (3)
```

Here $`h,W=\Theta(r^2)`$. It suffices to consider $`P\le N^2`$, since otherwise the right side dominates even $`rM`$.

Fix one grid of width $W$ translated relative to the initial head. Count a name if some one active copy has at least $r$ advancing sites in some one tile. Let $F$ be the number counted. Choose **one** such copy and tile for each counted name and take the first $r$ advances there in that copy. This choice can depend on the entire path. Write $C$ for **all** tile crossings through the cut, including during pauses, zeros, the cost-adjustment region and any preparation. Let $V$ be the sum of $`\min\{W,H_e\}`$ over grid boundaries in $I$. We claim that on good seeds for every translate,

```math
rF\le C_3(B+h b+n C+V). \qquad (4)
```

The proof modifies [CHECK's two kinds of disjoint substitutions](../tape2-check-choices/review.md#two-kinds-of-disjoint-substitutions). The changed input to the counting step is a set of distinct names, with one trajectory-selected occurrence of each, possibly using only some positions.

**Projection.** For each selected name the $r$ positions are distinct seed coordinates. Two different names have at most $`d_0`$ coordinates in common, even for different subsets of $x$, because distinct polynomials of degree at most $`d_0`$ agree at at most that many points. Thus any $K$ selected names expose at least $`K(r-Kd_0)\ge h`$ coordinates. Two copies of one name could agree everywhere. The choice above prevents this collision inside a group.

**Portions.** Sort representatives by tile, then by input position. Form $G$ groups of $K$, with one possible remainder. Within a tile, if successive groups share it, mark the last selected advance of the earlier group there. Include a remainder when placing these marks. There are at most $G$ marks. At each tile a group owns its entire pre-cut history between the appropriate marks, including its first or last portion as applicable. This includes every intervening visit to that tile in the portion, including steps on other copies, inactive data and pauses. Selected physical copies are disjoint in input order, so all $r$ selected advances of each representative belong to that group. Leave tiles with no representatives and remainder portions fixed. A visit ends on a crossing, mark or cut. There are at most $`C+G+1`$ visits in all, using the departure tile on crossings.

**Which final portions can change?** Discard a full group if it owns the final portion of a tile containing either extreme of the prefix span, the cut head or the halt site, or having a post-cut advance, or incident to a boundary in $I$ with at least $W$ later crossings. Each such final portion has only one owner. We lose at most

```math
4+b+2V/W
```

groups. Earlier portions of these tiles can still be used with their endpoint snapshots. For any retained final portion both bounding edges lie in $I$ and have fewer than $W$ later crossings. Every later visit to it enters from outside and leaves, with the input stationary. These later visits number at most $`2V`$ altogether. One can include a stationary end action to account for a halt on landing.

**Records.** Give each retained group a separate record. At fixed parameters include the shift, cut, selected physical copy indices, their chosen tiles, portion list and flags, and visits in local order. For every prefix visit give both endpoint states, relative work positions, input cursors, held symbols including marker and flags. Use the updated tape contents at each incident mark as a snapshot. A portion starting at initialization uses the common tape. For each retained final portion give also the ordered list of its later visits with the two sides, endpoint states and held letter. They never advance, so these later visits need only constant-size fields. Counts before lists suffice, since the later counts per retained tile are at most $`2W`$, and pre-cut counts and positions fit $`O_{\mathcal M}(n)`$ bits under the cap. There is no timestamp. At a simultaneous mark and crossing the write affects only the departing tile.

The prefix cursor intervals specify all consumed positions in each portion. Intersecting them with the named copy and taking the first $r$ such advances in the chosen portion identifies the selected bits. No separate subset description is necessary. Earlier portions of that tile end before this copy's first selected advance and contain none of its advances in that tile. The physical address determines $`w,x`$ even when the selection of $A$ varies. Records over all these choices have total length on this path at most

```math
2gWG + O_{\mathcal M}\big(n(C+G+1+KG)+V\big). \qquad (5)
```

Only one copy index is sent per name. Any number of nonselected copies may occur inside the visits.

**Product and exceptional set.** For a record $E$ take the set $`\mathcal P_E`$ of selected bit patterns over all occurrences of that record on the allowed accepting paths, with this cap. On the reference path replace each retained group's visits independently by a donor for any such pattern. Start a tile portion from the common contents, a matching snapshot, or the continuation of the same donor history on the tile. Other tiles cannot write it. At marks, including a mark on an exit, the snapshots match. Visits agree at ports, and the symbols held during chains of pauses agree up to the advance consuming that position or the permanent marker. At the cut a changed tile with a retained final portion uses its own donor's later visits in order. They fit the reference later cursor because they consume nothing and match the held letter. All other cut contents agree by construction. Thus the later input is unchanged, and the resulting path is legal and accepting. The hybrid word need not respect any copy equality or source promise.

Different products give different words by the disjoint selected positions. Soundness on every word therefore gives $`\sum_E\log|\mathcal P_E|\le Z_0`$ on the path, summing per retained group, with

```math
Z_0=\log|\mathrm{YES}|\le
\log\left((n+S+2)(3(n+S+2)^2)^S\right)=O(B).
```

The estimate uses padded circuit lists and allows free constants. For a fixed record, occurrence on the original uniform seed has probability at most $`|\mathcal P_E|\,2^{-h}`$ by the projection calculation. This includes existence of any row, extension, path, grid or cut witnessing the record. Fewer than $`2^{\lfloor h/4\rfloor+1}`$ bit strings have length at most $`\lfloor h/4\rfloor`$. Except on seed mass at most $`2^{1-h/4}`$, every occurring record this short thus has at least $`2^{h/2}`$ patterns. This step uses no independence between groups, no fresh bits per copy, and no conditioning on a fast run.

There are at most $`2Z_0/h`$ retained short groups. Charge each retained long group at least $`h/4`$ in (5). Add back the discarded groups, using $`h/W=O_{\mathcal M}(1)`$. The mark term absorbs since $`2gW\le h/32`$ and $`n(K+1)=o(h)`$. Consequently

```math
Gh=O_{\mathcal M}(B+h b+n C+V).
```

As $`F\lt K(G+1)`$ and $`Kr=O(h)`$, this proves (4).

## From the local count to actual moves

Average (4) over the $W$ translates on this **one** path. Each unit work move crosses a grid boundary on exactly one translate, so the means of $C$ and $V$ are $`P/W`$ and $`X_W/W`$. For each name choose a copy and $r$ advances realizing $`\rho_r(w)`$. Those sites lie in one tile for at least $`(W-\rho_r(w))_+`$ translates, by counting the possible residues of the leftmost site. This gives (3). Different names and different translates may choose different copies. The same exceptional set suffices.

For $`r=q`$, $`W,h=\Theta(B)`$, and $`J\sum_w\rho_q(w)\le Y`$. Thus

```math
\frac D2=qM
\le \frac{qY}{JW}
  + O_{\mathcal M,\mu,\epsilon}\left(B(1+b)+\frac{nP+X_B}{B}\right).
```

Here $`B(1+b)/D=O(R^2B^2/N)=o(1)`$ since $`\mu\lt1/8`$. Absorb it to obtain (2). Use $`Y\le P`$ and $`nJ/q=o(1)`$ to obtain (1). In particular if the number $Q$ of remaining steps through halt satisfies $`Q=O(RB)`$, then $`X_B/B\le Q/B=O(R)=o(D)`$. It follows that $`P=\Omega(DJq)`$. Even without this cap, the total motion on the accepting path is at least of that order since $`Jq=o(B)`$. The implied constants in the path inequalities can be chosen independent of $k$ in its range. For the ticket's largest $k$, $`R=\Theta(S^{1/4})`$ and $`J=\Theta(S^{1/8})`$, giving the exponent stated at the start.

For the assertion about individual copies, each name with $`\rho_q(w)\le W/2`$ contributes at least $`q/2`$ to (3). Their fraction is at most

```math
O_{\mathcal M,\mu,\epsilon}\left(
\frac{B(1+b)}{D}+\frac{nP+X_B}{BD}
\right).
\qquad (6)
```

This tends to zero under the local hypotheses. A tape storing one contiguous copy for use in every repetition would read a chunk locally in a straightforward sequential comparison. Equation (6) limits even a single such cheap comparison per name if the rest of the path has the stated budgets. Conversely spending $`\Omega(DB/n)`$ in the prefix already exceeds the new scale by an unbounded factor. The terms in (2) can overlap. They give an alternative and are never summed as disjoint physical costs.

For $`r=\lceil\tau q\rceil`$ with fixed $`0\lt\tau\le1`$ the same reasoning shows that **every** subset of $r$ advances in **every** active copy of all but $`o(M)`$ names spans $`\Omega_\tau(B)`$ cells under the same hypotheses. For a shrinking $`\tau=r/q`$ with $`r\ge n^2`$, (3) bounds the fraction of names with $`\rho_r(w)\le W/2`$ by

```math
O_{\mathcal M,\mu,\epsilon}\left(
\frac{B}{\tau D}+\frac{\tau B b}{D}+
\frac{nP+X_B}{\tau^3 BD}\right).
```

For example, under $`P=O(DJq)`$ and $`Q=O(RB)`$, take $`r=\lceil q(nJ/q)^{1/4}\rceil`$. The fraction tends to zero. The failure probability for this refinement is $`2^{-\Omega(r^2)}`$, weaker than at a fixed fraction. No union over the subsets of advances is required. The diameter concerns positions at advances, hence motion and span. It gives no count of edits or of sites still different from initialization.

## Consequences and formal coverage

A deterministic machine reaches the identical entire configuration at the first cut on every extension of the same history. If even one accepting extension on a good row has the short remaining time, its earlier bill is the bill on the matching and rejecting continuations alike. This is true also on the matching stem at the second cut. There is no lower bound here on the cost of a prescribed rejection **after** the cut. The motion charge itself applies to any sound accepting path. Guessing need not preserve a common prefix configuration on other choices. No path costs or costs at different cuts are added. The gain in the exponent for this comparison is proportional to $`\mu`$, and it does not reach the [class endpoint](../../../../../../STATE.md).

[Density.lean](Density.lean) proves `distinct` for arbitrary clipped projections, `translates` for the interval of old sites, `oneEach` for an arbitrary choice of representative per name, and `allCopies` for converting the grid counts to the sum of actual diameters. Each prints `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. [formal.py](formal.py) checks the dependency revisions including the sibling Mathlib pin, following [the earlier replay](../tape2-prefix/formal.py). Run `python3 -B formal.py` in this directory. The translation of machine paths to visits, substitution and the asymptotic estimates are hand arguments. The independent review of (3) in SOURCE predates the representative selection and covers the parent claim only.
