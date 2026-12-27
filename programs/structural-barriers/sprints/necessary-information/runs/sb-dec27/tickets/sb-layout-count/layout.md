# Recovering the row names from the cheap tests

**Candidate for the barrier obligation.** For every fixed $`0\lt\delta\lt1/2`$, put $`m=2^a`$, $`k=\lfloor\delta a\rfloor`$, $`w/a\to\infty`$ and $`w\le a^2`$. For every such width sequence and all sufficiently large $a$, a **single full profile** admits both of the following decisions.

| Exact optimum | Repeated member | Hard member |
| --- | --- | --- |
| Paid gates | $`\Theta(m)`$ | $`\Theta(m)`$ |
| Worst-case work moves through halt | $`\Theta(m)`$ | $`\Theta_\delta(ma)`$ |

The hard sequence works against every fixed control with arbitrary common preparation and a fresh permutation at each length. For the optima fix sufficiently large constant bounds on states and work symbols, as [in the parent](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#prepared-work-head-movement). The explicit bound below gives the alphabet dependence when these bounds vary.

Choose any constant $`0\lt\lambda\lt1`$ so small that
```math
(1+\lambda)H_2\left(\frac{\delta}{1+\lambda}\right)\lt1. \qquad (1)
```
Here $`H_2`$ is binary entropy and all logs are binary. Such a choice exists by continuity since $`H_2(\delta)\lt1`$. Designate the first $`r=\lfloor\lambda a\rfloor`$ data columns as active. Write $`d=a+r`$, $`S=md`$ and $`T=mr`$.

**Stronger conclusion.** Fix the two signs and every payload bit except the first. For each row and each digit or active column, use the unique accepting word with those choices. Of these $S$ positive tests let $`E_R`$ be the number ever leaving the closed work interval of radius $R$ about the initial head, up to and including halt. On the hard sequence, eventually for **every** such choice, every exact implementation with at most $a$ states and $`g\le a`$ work symbols, and every nonnegative integer $R$,
```math
E_R+(2R+1)\log g\gt T-18m. \qquad (2)
```
Use $`g\ge2`$ by padding if necessary. Thus at $`R=\lfloor T/(8\log g)\rfloor`$ more than $`T/2`$ tests escape for large $a$. Their fraction has lower limit at least $`\lambda/(2(1+\lambda))`$. At any $`R=O(m)`$ with fixed alphabet, at least $`T-O(m)`$ escape. The count is joint over digits and active columns. The proof does not assign the escapes to specific columns.

## Exact model and profile

Use the [pinned comparison](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#decision-and-observations). For row $`x\in\{0,1\}^a`$ the $`c=a+1+w`$ named columns of $B$ give the digits of $x$, a constant zero and $w$ bits. Columns must be distinct up to complementation. The logical order $`I,J,y,K,L`$ has field lengths $`2m,2c,m,2c,2m`$, totalling $`n=5m+4c`$. Each of $I,J$ must have one hit, at $`(x,\alpha)`$ and $`(z,\beta)`$ respectively, with sign zero then one in each adjacent pair. Require $K,L$ to be the exact reversals of $J,I$ respectively, and
```math
\bigoplus_i y_i=B_{x,z}\oplus\alpha\oplus\beta.
```
Accept precisely these inputs. Require rejection on every other finite word, also at wrong lengths.

In logical order keep all cut matrices up to coherent prefix and suffix tree bijections, the residual graph with terminals and all labels except the first payload bit, and per-address payload tables up to the same left toggle. Only that pivot may be toggled by the addresses at the corresponding end, and the maps remain hidden. Keep all labelled counts leaving a payload bit or both copies of a whole address field free, every raw subset's positive recovery bit and all named pattern counts through $k$ including digits, column complements and the version with a flipped copy of each row.

The [fixed observations argument](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#exact-comparison) still applies. A change of entry toggles the pivot consistently on valid mirrors. Invalid mirrors or fields never accept. Free signs and free payload bits give the required balances when structural completion is possible. Distinct rows agree at zero and differ on digits, and different columns both agree and disagree somewhere. These are exactly the distinctness conditions used for recovery. Complements rename patterns and flipped copies add their complementary counts.

Charge one gate for each binary AND or OR, unary NOT or constant, with free inputs, wiring, fan-out and output selection. The machine has a fixed deterministic finite control, pausable one-way input with permanent end marker and one two-way work head writing locally and moving at most one cell per step. Work moves alone are charged. There is no clock, jump, reset or position readout. A permutation of all slots, initial state, initial head position and arbitrary initial tape contents may depend on the decision but are shared by all its inputs. All paths must halt. The proofs use no randomness.

## Many tables in a profile with a cheap member

Use the [block construction](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#matching-the-order-of-the-count) with the new active width. Take
```math
t=\lceil\log a\rceil,\quad G=2^t,\quad H=G^2,\quad b=3t,\quad
\ell=a-b,\quad h=2^\ell,\quad m=GHh.
```
The $b$ high digits specify a block. Use indicators of distinct blocks for the $`w-r`$ remaining data columns. There are enough blocks since $`GH\ge a^3`$. These indicators are nonconstant, mutually distinct even up to complementation, and different from the digits in either polarity. The named joint counts on the high digits and each indicator force **all** the padding entries since eventually $`b+1\le k`$ and each block count is zero or $h$.

Vary an $`h\times r`$ active array locally. Disallow constants and coincidences up to complementation between active columns or with any low digit. The excluded fraction is at most
```math
2^{1-h}\left(r(\ell+1)+\binom r2\right)=o(1).
```
This also prevents collisions with high digits or padding, constant within the block. Group the remaining arrays by counts of simultaneous ones on every subset of at most $k$ of the $`p=\ell+r`$ low and active columns. Inclusion-exclusion then gives every pattern count there. Write $`u=\delta/(1+\lambda)`$ and $`v=u/(1-u)\lt1`$. The number of counts satisfies
```math
D=\sum_{i=0}^k\binom pi
\le v^{-k}(1+v)^p
\le 2^{(1+\lambda)H_2(u)a}.
```
The first inequality weights each retained term by at least $`v^k`$. The second uses $`p\le(1+\lambda)a`$ and $`k\le\delta a`$. By (1), $`GH(1+D\log(h+1))=o(m)`$.

Choose a largest group. Repeat one element in all blocks for the easy member, and allow independent choices from the group in each block. Tests involving high digits or padding merely select the contributing blocks. Every resulting table has the same full profile. The size of this subfamily $`\mathcal F`$ satisfies
```math
\log|\mathcal F|\ge GH\big(hr-1-D\log(h+1)\big)=T-o(m). \qquad (3)
```
The loss here is sublinear even in $m$. Distinct arrays give distinct decisions, by setting the pivot on a valid test of a differing entry.

**Costs inherited with the new width.** Every compatible table has at most these $T$ unrestricted bits. Use the [paid-gate construction](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#gate-costs-and-the-limit-of-counting) with just **one** group of active selectors. Build all their subset ORs with at most $`2^r\le m`$ gates and shared zero. For each row gate the appropriate wire by its base row indicator. A balanced OR tree supplies block indicators and all digits by combining right children at each level. Check signs, copies, membership, parity and the other selectors in $`O(m+c)`$ gates. The essential payload bits require at least $`m-1`$ gates by fan-in.

For the repeated member the [prepared reader](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#prepared-work-head-movement) stores one repeated low-digit, zero and active lookup per region of $H$ blocks. Each region costs $`O(H(h+b+w)+h(\ell+1+r))=O(Hh)`$ cells. Thin marks before the hit and retain the records of matching rank parity in the selected region. After $`\ell`$ halvings the unique record is selected. The total movement is $`O(m+\ell Hh)=O(m)`$. For any member, putting a record beside each row instead costs $`O(ma)`$ cells and moves. Both readers compare all reverse copies, check signs and parity and test the final marker. All sweeps have the same bounds on errors. In any layout an acceptance must reach the marker, and a stationary head stretch cannot repeat a pre-read state and symbol on fresh arrivals without accepting a longer word. Thus $`M`$ moves with $Q$ states allow at most $`(M+1)Qg+M`$ advances on a positive, forcing $`\Omega(m)`$ moves for fixed control.

## What a short part of the tape determines

Fix one implementation and one slice, meaning a choice of $`\alpha,\beta`$ and the $`m-1`$ payload bits away from the pivot. **Do not encode the row order or the matching of the two row fields.** Supply the following information in physical coordinates, for a public length and choice of parameters.

* Three binary masks of length $n$. The first marks the $m$ positions in $I$ of sign $`\alpha`$, the second their $m$ mirror positions in $L$. The third is the base word containing just the ones of the chosen nonpivot payload.
* The position of the pivot and the two physical positions of the chosen signed column and its mirror for each of the $d$ tested columns, listed in digit order followed by active order. Give also the single bit $`s=\alpha\oplus\beta\oplus\bigoplus_{i\ne1}y_i`$ with one-based pivot index.
* The control, initial state, alphabet size and radius. Give the $`2R+1`$ initial symbols about the head in order, centered at its starting position.

Only the symbol string needs space proportional to the length of the work interval. We may restrict to $`0\le R\le T`$, since larger radii satisfy (2) trivially. Including the radius, all fields except the symbols together have a description of length at most
```math
3n+(2d+1)\lceil\log n\rceil+1+O(a^2\log a+\log(T+1))
=15m+o(m)\le16m. \qquad (4)
```
Indeed the transition table has $`O(a^2)`$ entries, constant input alphabet and $`O(\log a)`$ bits per entry. Use fixed field lengths and pad the metadata to $`16m`$ bits. Absolute tape coordinates cannot be observed. No payload permutation or further sign information is needed.

**Decoder.** Enumerate the first mask in increasing physical order. For each such position $i$ and tested column $z$, try every position $j$ of the second mask and both pivot values $p$. Start with the base word. Set $`i,j`$ and the column's two indicated positions to one and the pivot to $p$. Simulate up to halt, first exit from the interval or first repeated full configuration inside it, including the input position and current work contents. This is a finite calculation even on fictitious descriptions. It uses no symbols beyond the given interval. Count as seen only an acceptance through halt without exit.

For a true description of an exact reader, any incorrect match between $i$ and $j$ must reject, and the unique correct match has just one accepting pivot. Therefore each cell $`(i,z)`$ has at most one seen witness. If seen, record $`p\oplus s`$. Otherwise leave a hole. If $x$ is the actual row name of front $i$, the recorded bit is $`B_{x,z}`$. A hole occurs **exactly** if that test's unique positive leaves the interval. An exit on a negative probe has no effect. This uses both exact rejection and the movement convention through halt.

**Completion.** The masks give a public order for all $m$ rows, including those on which no test succeeds locally. List the missing bits in that order, within a row in the fixed column order. Their locations are already known. There are $`E_R`$ bits to give. After filling, read the first $a$ bits in each row as its name and assign the last $r$ bits to that name. Reject inconsistent fills, in particular repeated names. Valid names run through every binary address once. All other entries are fixed. Hence **at most** $`2^{E_R}`$ named tables can give this description even if the true layout differs for every table. Filling in an entirely unseen row pays for its name too. There is no factorial term.

For example, take a singleton active column and swap its supporting row with a neighbour differing only on the low digit. Swap their physical order at the same time. The visible active bits agree and the order-one counts agree. Erasing precisely the two differing digit bits hides the swap. Ignoring the missing digit bits would allow zero bits of completion and could not distinguish the two tables. [The finite check](decode.py) tests this case, entire hidden rows and arbitrary partial rows.

## One sequence for all layouts, slices and radii

Count a member of $`\mathcal F`$ as bad if some admissible description from an exact implementation violates (2). Fix the metadata from (4), so $g,R$ are fixed. The initial string has at most $`g^{2R+1}`$ choices. For each string giving a violation, the number of possible tables is at most
```math
2^{E_R}\le 2^{T-18m}/g^{2R+1}.
```
The holes are computed from the description alone, so this bound does not require a separate list of cheap tests. Discard descriptions with conflicting witnesses or no valid implementation. Summing first over symbol strings and then metadata bounds the total by $`2^{16m}2^{T-18m}=2^{T-2m}`$. By (3) this is less than a $`2^{-m}`$ fraction of the subfamily eventually. Choose one survivor per size. The union already covered every fixed sign choice and nonpivot payload, including choices varying with the width or implementation. Every fixed control lies in the counted range eventually. This proves (2) and the claimed worst-case gap. Selection is existential.

**Scope.** Any lower bound depending only on the specified observations and valid across layouts must stay at most linear on the hard member because it has the same value on the repeated member. Paid gate cost stays linear throughout this profile. The argument applies to decisions with arbitrary fixed physical permutations, even when computing a new verdict from scratch. It uses no restriction on how one implementation simulates another. It leaves the half-order endpoint open.
