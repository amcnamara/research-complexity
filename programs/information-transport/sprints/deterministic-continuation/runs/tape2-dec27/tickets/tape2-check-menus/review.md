# How many negative tables can have a short continuation?

**Confirmed** for [tape2-layout-pool, trace.md through the absolute count](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/trace.md#L1-L72) at `89772603867c01d1f7b72777ef8f41945cdb37b4`. For every full-domain exact deterministic decider in the stated one-work-tape model, fixed base, support, menu rule and family of products in the assignment,

```math
\#\{\text{distinct genuine NOs admitting a cut with fewer than }Zw/(4096i)\text{ work moves left}\}
\lt 2^{M-Z/32}.
```

This counts masks on any fixed set of whole suffix rows of total length $`32Z\le M\le33Z`$, including the union over names, weights, pins, layouts and witnesses. Menus have at most $`2^{Z/4096}`$ actual points from marker arrival through halt. Each shift has at most $`2^{Z/64}`$ predeclared products. The rule is fixed before counting. There is no bound on earlier preparation or reading. The threshold in $n$ is uniform for $`1\le i\le n`$ at fixed $`0\lt\mu\lt1/8`$. The claim concerns a single support. I make no inference about how often a layout or support occurs, the separate selection law, edges, rates, timing, transfers or later revisions.

**Exposure.** I reused the CHECK session for last-bit retention, intervals, choices, joint motion, shared negatives, tradeoff, guards, families, density, persistence and common edits. I knew earlier coding, field, crossing, projection and timing arguments, had seen reports, index titles and comparisons involving read layouts, and had worked on the earlier path lemma. I froze the adverse test and that exposure before opening the evidence for this assignment. I tried to encode the answer via relative positions, uncrossed copies, choice of grid, site-dependent tags or comparison times. The independent finite argument below replaces the sample calculation. My checks of the circuit and replay are by hand with additional tests.

## One description per fast word

Write $`L=\lceil\log_2 S\rceil`$, $`Z=SL`$, $`k=\lceil33Z/Q\rceil`$, $`w=Q/4096`$ and $`T=Zw/(4096i)`$. Here $`S=\lfloor2^{\mu n}\rfloor`$ and $`Q=2^{\lfloor(\log_2 Z)/2\rfloor-8}`$, so $`kQ\le34Z`$ eventually, $`Q=\Theta(\sqrt Z)`$ and $`L=\Theta_\mu(n)`$. Assume the displayed count fails. Choose one entire witness per distinct mask. The state and symbol sets each have size at most $`2^i`$. The input can hold or advance and stays at the marker throughout the continuation. Take early decisions with the stated frozen-work drain.

1. Give the ordered list of named rows and mask weights in $`O(kn)=o(Z)`$ bits. To specify the pinned positions and values, rank subsets of at most $`\lfloor Z/4096\rfloor`$ positions among at most $`34Z`$, then give their values. The log count is at most $`(Z/4096)\log_2(2\mathrm e\cdot34\cdot4096)+O(\log Z)\lt Z/128`$ by the binomial bound, including the count of positions.
2. Give the cut state, head extrema and final head relative to the cut. These cost $O(n)$ bits since $`\log(T+Q)=O(n)`$. Give every strip intersecting the range, including its start, orientation and row, ordered by position. Starts lie in $`[-T-Q,T]`$. With at most $`\lfloor Q/n^2\rfloor`$ copies per named row this costs $`O(n+nkQ/n^2)=o(Z)`$. The range is contiguous. This leaves no hidden interior placement even when the prehistory travels arbitrarily far. The description omits the cut time, absolute origin, exterior contents, distant strips and code pairs.
3. Label each internal strip edge by the larger of its two logical coordinates modulo $w$, also for reversed copies. Every unit move contributes to at most one label. Some label $`\sigma`$ has fewer than $`T/w`$ crossings. Use logical blocks starting at $`\sigma`$ modulo $w$, cyclically. The **same** target point and layout serve every grid. The selected product index costs at most $`Z/64+1`$ bits because the family is fixed at this shift and profile. Shift and all individual block weights cost $`O((1+kQ/w)n)=o(Z)`$.
4. Set aside in every copy the logical blocks meeting either row end or wrapping, and those containing the start or halt head in a strip. This list is determined by the description. A halt landing in a block excludes it. All other recorded physical blocks have complete visits, possibly none. Record the two sides and entering and exit states including the landing state, with list and continuation bits. Even adding two exit bits for terminal status and verdict costs at most $7i$ per visit plus one delimiter per list. Every entry is across a selected edge. Even double charging gives fewer than $`2T/w`$ visits, with $`O((kQ/n^2)Q/w)=o(Z)`$ delimiters. The cost is below $`Z/256`$ eventually since $`14/4096\lt1/256`$. Stationary writing needs no extra entries.

Thus $`1/128+1/64+1/256\lt1/32`$ leaves slack for the small fields, lengths and rounding. There are at most $`2^{Z/32}`$ descriptions. One class $C$ has $`|C|\ge 2^{M-Z/16}`$. Its members qualify as mutual comparisons in the chosen product, at the same weights and pins. The descriptions alone need not determine their strip symbols.

## A second proof of menu agreement

For the recorded strips, take **all** their sites at the common offsets. At any comparison word $y$ in $C$, one menu index fixes an entire symbol array on these sites. For each target $x$ there exists such an index displaying the site functions of $x$ applied to the bits of $y$. This follows by restricting a whole comparison witness, even if the unrecorded strips differ. Pad smaller menus by repeating an entry. Use $`K\le 2^{Z/4096}`$ indices.

The [pinned proof](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/anchors.md) works. With $`e=\lceil Z/12\rceil`$, the fraction of bad ordered samples is at most $`\binom Me 2^{4Z-63e}\le 2^{4Z-52e}\lt1`$ because $`\mathrm e M/e\le396\mathrm e\lt2^{11}`$. Fewer than $e$ exceptional coordinates cost at most $`Z/12`$ bits to fix. The additional sample from the chosen class is important when its fixed value differs from the 64 initial observations.

I also obtained a greedy proof in [Greedy.lean](Greedy.lean). It gives the following exact finite cost.

* Start with one baseline in $C$ and all $M$ variable coordinates remaining. When a word differs from the baseline on more than a tenth of the remaining coordinates, retain it as a comparison and remove all those disagreements. Stop after at most 60 additions. Every removed coordinate has both values witnessed. Let $r$ be the remaining size and $p$ the number of patterns there.
* After 60 additions $`r\le33Z(9/10)^{60}\lt Z/16`$, so $`p^{16}\le2^Z`$. At an earlier stop, give a pattern weight eight per agreement with the baseline, multiplicatively. The sum over all patterns is $`9^r`$. Every present pattern has weight at least $`8^{9r/10}`$, so $`p^2\le 2^r`$ since $`9^{10}\lt 2^5 8^9`$. Now $`|C|\le p2^{M-r}`$ gives $`p|C|\le 2^M`$, again $`p^{16}\le2^Z`$. This pays for the number of patterns even when many coordinates remain.
* Choose one representative for each residual pattern. Label a target by its pattern, its witnessing menu index at each common comparison, and its index at its pattern representative. There are at most $`pK^{62}`$ labels. In one largest class, for every donor and site, a common comparison or the shared representative displays that donor bit. The baseline covers constant sites outside the support as well. Equal indices there imply that both targets' codes give the same symbol on the donor bit. This holds at every copy even for noninjective codes.

The entry used to certify one bit may differ from the entry used to certify another **across sampled words**. Within each sampled word a single index has to work simultaneously. This distinction keeps the loss independent of the number of physical sites.

## From that class to a contradiction

Fix the actual bits of the excluded logical blocks at cost $`(3k+2)w\lt Z/32`$ eventually. Denote the remaining class by $G$. The greedy proof gives

```math
\log_2|G|\ \ge\ M-\left(\frac1{16}+\frac1{16}+\frac{62}{4096}+\frac1{32}\right)Z
\ \gt\ M-Z/5.
```

The pinned losses $`1/12+65/4096`$ in place of $`1/16+62/4096`$ also fit. For each logical block take all its words occurring in $G$. Their Cartesian product stays inside the chosen product because its constraints are blockwise. Each pin is still satisfied and **individual block weights** preserve the row totals. Unnamed rows and named rows outside the support are unaltered. Deleting those extra zero rows preserves cardinality. On the named support rows the product contains at least $`|G|`$ assignments and has ambient length at most $M$. Thus its log deficit $`\Delta`$ is strictly below $`Z/5`$.

Fix one reference in $G$. Each combination, including any YES, reaches a **single** menu point matching that reference's control, exterior on the reference footprint and encoding of the new mask. Use head-relative coordinates. Run the reference on the exterior and the fixed blocks. For each other logical block choose a donor in $G$ with that block word and use its local computation for every recorded copy. The agreement lemma identifies the initial symbols there with the donor's own cut symbols. A copy never entered needs no work.

Induct over the reference sequence of transfers. Each region has its own contents after precisely its previous local visits. A crossing writes on departure, and entry side and state identify the next local start. The donor's next visit is finite, leaves its new contents and supplies the prescribed landing side and state. This also covers two adjacent replaced regions without an intervening exterior step. Local paths may have different durations. The permanent marker and absence of a clock or position signal make those differences immaterial. The exterior follows the reference path, so no unrecorded strip or unconstrained exterior cell is needed. The initial and terminal positions are outside the replaced regions. With zero visits the same argument simply follows the reference, including an already halted verdict. Reachability and determinism force rejection of every combination.

## Checking that a YES is in this very product

I checked [pieces.md](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md) with the [field and gate conventions](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pool.md#L11-L27). The fixed base has a zero first half. In the suffix, evaluating the padded high-address polynomial at the low argument costs $`\mathrm{poly}_\mu(n)`$ gates by binary convolution and fixed linear reduction, using a constant number of field coefficients for fixed $`\mu`$. The array on the resulting pair of field elements is arbitrary.

Here is a direct price for that lookup. Let $a$ be the largest power of two at most $`L/2`$. Split the $`Q^2`$ entries into rows of length $a$ and decode the two address parts with shared binary trees. For the low part build every subset OR by adding one column to an earlier subset. Gate one wire per high row by its high indicator and OR the answers. With $`a\gt L/4`$ the total is at most

```math
4Q^2/a + O(2^a+a+n)+\mathrm{poly}_\mu(n)
\le S/4096+o_\mu(S)
```

since $`Q^2\le SL/65536`$. This includes two AND gates per internal node of the high decoder and at most two further gates per high row. The suffix test, two paid constants if needed and final XOR take constant additional gates. No randomness or catalogue estimate is needed for the base.

For the mask set $`v=L-\log_2 w-8\lceil\log_2 L\rceil`$, a positive integer eventually, with $`v/L\to1/2`$. At a current nonempty set $A$ of suffixes of length $m$ inside one block, define $`A_p`$ as the completions after prefix $p$. The deficit reduction from choosing $p$ is

```math
g(p)=|p|+\log_2(|A_p|/|A|).
```

Appending a bit increases this by at most one, and may decrease it. When the remaining deficit is at least $v$, stop each allowed word at the **first** crossing of $v$. This partitions $A$ by a prefix-free family with $`v\le g\lt v+1`$. Its fair prefix probability is at least $`2^{-v-1}`$ by summing $`2^{-g(p)}|A_p|/|A|`$. Otherwise take whole words with fair mass above $`2^{-v}`$. Stop on exhaustion. Nonfinal pieces always reduce the deficit by at least $v$.

Select a dyadic length range $`[b,2b)`$ of fair mass at least $`2^{-v-1}/L`$ before looking at its templates. At local start $s$, put $`u=b\lfloor s/b\rfloor`$. Use $`R=4L^2 2^v`$ independent fair templates on $`[u,\min(w,u+3b))`$. These windows fit all candidates. Give each pair $`(b,u)`$ independent randomness, shared across all blocks. After a hit the next start is at least $`u+b`$, so there is no second use of that pair **within this block**. Conditional failure per attempt is at most $`\exp(-2L)`$. Examine each block in isolation on the common random lists. A union bound over at most $`kQ`$ attempts gives $`kQ\exp(-2L)=o(1)`$. Fix lists succeeding everywhere. No conditioning across blocks or recognition circuit for the arbitrary sets is needed.

Subtract the shift modulo $Q$ before decoding block and local column. For each template, OR its one-columns cumulatively through every possible right endpoint, costing at most $`3wR`$ per scale across the aligned start intervals. All scales cost at most $`3wLR\le12\cdot 2^L/L^5=o(S)`$. For a chosen piece AND its right truncation with a shared lower endpoint test. OR the pieces in each block. Each nonfinal piece uses at most two gates and the last costs a constant per block. Row and block selection, decoding and output combination cost $`O((k+Q)n+kQ/w)=o_\mu(S)`$ since $`Q=\Theta(\sqrt{SL})`$ and $`Q/w=4096`$. This implements an actual Cartesian choice in the shifted coordinates. The total bound is

```math
S/4096+2\Delta/v+o_\mu(S)
\le (1/4096+4/5+o_\mu(1))S\lt S.
```

This YES contradicts the full-domain rejection, including when variable blocks have no physical copies. It proves the strict count. To use this test on any new run one still needs the simultaneous comparison guarantee, including positive arrangements. A separate code interpretation for each isolated input would not supply it.

## Verification and comparison

[marker.py](marker.py) tests a deterministic local marker rule with two actual menu points on the same run. The first changes the encoding and returns to the same head and state. There are reversed and directly touching strips, one row with no copies, a start and finish inside strips, pinned block choices and variable stationary writes. Across four shifts it checked 1,944 combinations in eight classes, including 972 outside their original class. There were 71,928 complete visits, 57,348 direct transfers and 1,566 duration differences from class references. Altering a gap symbol flipped the verdict in all four controls. Other controls show why sitewise menu choices, general relations in place of products, row totals alone under mixing and a guarantee only at a costly shift would break particular deductions. The test includes sparse pattern counts through length 2,048. These are finite continuation tests. They establish neither the MCSP labels of small examples nor a realization of the hypothesis by every decider.

I reran the pinned `menus.py` (144,640 sample tuples and 2,268 replays) and `pieces.py` (262,938 prefix cases and 8,591 pieces). In Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `MenuCheck.menus` proves the finite extraction through the class size and the symbol equality, assuming the whole-array witnesses and density. Every printed theorem in `Greedy.lean` reports `propext`, `Classical.choice` and `Quot.sound`. Reruns of [Anchors.lean](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/Anchors.lean) and [Prefix.lean](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/Prefix.lean) report those three except `volume` uses only `propext`. The earlier [Visits.lean](https://github.com/amcnamara/research-complexity/blob/46519fb13419f5ab9ae49c0b35bc353bf615cdfa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-intervals/Visits.lean) has no axioms for projection and only `propext` for assembly, exchange and gaps. Mapping tape runs to those abstract paths, the uniform counts, the template argument and the circuits remain hand proofs.

**Prior work.** The [earlier local completion](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/volume.md) fixes literals and row weights. The present construction needs arbitrary allowed block sets. [Thistlethwaite's simultaneous product lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L117-L144) uses timed crossing and window records. [Khanukov's splicing proof in version 1.0.2](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L99-L125) uses agreement at ports and snapshots to assemble accepting paths. Here the specific extra issues are reachability under one menu index, agreement on donor values and a YES inside a rejected product. [Linial, Luby, Saks and Zuckerman](https://www.cs.utexas.edu/~diz/pubs/llsz.pdf#page=3) control the size and construction time of a hitting set for rectangles. This argument charges Boolean gates for a selected member. [Cheraghchi et al., STACS 2021, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) give a conditional time consequence for a one-work-tape model. The present verification is restricted to the displayed count.

After freezing I searched the program, local and public indices for one-tape MCSP, crossing records, layouts and rectangle hitting sets, and checked the primary arguments above. Academic coverage was S2AG CS v2 of 2026-11-10, arXiv 316 with updates through 2026-12-25 and Crossref to arXiv of 2026-07. The MCSP journal record `10.1007/s00224-022-10113-9` showed nine citations and 41 references. The STACS identifier and Zenodo records `25138444` and `25208675` lacked resolved S2AG IDs. For rectangle hitting sets the conference record `10.1145/167088.167166` showed ten citations and no indexed references, and `10.1007/BF01200907` did not resolve there. These are incomplete citation and edition checks. Priority remains open.

## Reproduction from the checkout root

Use the pinned Lean toolchain and prebuilt sibling Mathlib dependencies.

```sh
set -eo pipefail
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$r/tickets/tape2-check-menus
p=89772603867c01d1f7b72777ef8f41945cdb37b4
a=$p:$r/tickets/tape2-layout-pool
python3 -B "$d/marker.py"
for f in menus.py pieces.py; do
  git show "$a/$f" | python3 -B -
done
export LEAN_PATH=$(printf "%s:" "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)
run_menu_check () {
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$@")
}
run_menu_check "$PWD/$d/Greedy.lean"
for f in Anchors.lean Prefix.lean; do
  git show "$a/$f" | run_menu_check --stdin
done
git show "46519fb13419f5ab9ae49c0b35bc353bf615cdfa:$r/tickets/tape2-check-intervals/Visits.lean" |
  run_menu_check --stdin
node graph/github_math.cjs "$d/review.md"
```
