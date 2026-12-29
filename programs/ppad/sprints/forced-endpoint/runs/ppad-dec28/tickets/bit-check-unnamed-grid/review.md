# Independent check of the signed grid without a supplied triangle

**Confirmed under the stated uniform costs.** This checks [the classification](https://github.com/amcnamara/research-complexity/blob/5e4f753c44b0ceb172685a32231e5afd7e53a303/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/comparison.md) at `5e4f753c44b0ceb172685a32231e5afd7e53a303` for the [alternative obligation](../../../../../../OBLIGATIONS.md). Every endpoint of the compact graph can vote for the wrong answer on the same grid. The higher levels correct it, as the [explicit test](#a-unanimously-wrong-first-vote) below illustrates.

## Scope and verdicts

Fix integers $`j\ge1`$, $`b\ge3`$, $`p(n)=\lceil\log_2(n+2)\rceil`$, $`s(n)=p(n)^{b-1}`$ and $`k=\lfloor3j/2\rfloor`$. Fix any nonnegative integer $`D(N)=\Theta(p(N)^b)`$ computable in time polynomial in $N$. Let $G$ be the **total languages** reducing by one deterministic polynomial-time map into the two promised sides. There is no supplied address or vote. The grid decision may answer freely outside the promise.

On $m$ bits keep $`u\to v`$ exactly when $`A(u)=v`$ and $`B(v)=u`$. Require $`B(0)=B(A(0))=0\ne A(0)`$. A loop contributes two to the total degree. The known source zero has degree one, so the parity of the number of odd degrees guarantees another endpoint.

Write $`E_a(u)`$ for one arbitrary first bit of a nonzero endpoint followed by at most $a$ parallel existential questions, with scale $u$ for the graph width plus both proposal circuits and for each question separately. Polynomial scale allows ordinary NP questions. The batch may depend on the bit. With the original input and the true answers, polynomial-time decoding must be correct for **every obtainable bit**. Require a valid source on every input, time and size bounds even on unused branches, and no advice, randomness or error. A short predicate has only constants and existential inputs. Charge physical binary gates including any computation on those inputs.

| Case | From promised grid reductions | Into the grid by one reduction |
|---|---|---|
| Odd $j$ | Confirmed $`G\subseteq E_k(\mathrm{poly})`$ | Confirmed $`E_k(\mathrm{poly})\subseteq G`$ |
| Even $j$ | Confirmed that $G$ fits a polynomial-time choice of $`E_{k-1}(\mathrm{poly})`$ or $`E_k(s)`$ **before** the graph response | Confirmed for every such computation with the same initial choice |

Let $`T_a`$ allow up to $a$ ordinary parallel NP questions. Let $H$ choose before querying between $`T_{j-1}`$ and up to $j$ short questions without a graph. **Both implications are confirmed** for $`G=H\iff T_j=T_{j-1}`$. This leaves the truth of the collapse open.

**External premises.** No complexity-class equality, separator, efficient endpoint search, or external geometric theorem is assumed. I checked the [projected cover](https://github.com/amcnamara/research-complexity/blob/5e4f753c44b0ceb172685a32231e5afd7e53a303/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/projection.md), [constant-side placement](https://github.com/amcnamara/research-complexity/blob/5e4f753c44b0ceb172685a32231e5afd7e53a303/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#place-a-labelled-graph-on-constant-boxes) and [query packing](https://github.com/amcnamara/research-complexity/blob/5e4f753c44b0ceb172685a32231e5afd7e53a303/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/questions.md) used by the parent. The three source files match the revisions cited there. The proof uses elementary finite counting and the ordinary polynomial-size compilation of a fixed polynomial-time verifier, obtained by unrolling its bounded tape updates. The comparisons at the end are for attribution. I give no verdict on the separate location-list or oracle claims.

**Exposure.** My pre-disclosure test targeted mixed replies, orientation, neutral boxes, the shortened print, uniform padding and removal of the short branch. I had substantial previous exposure to the model and related grid, choice and supplied-triangle reviews. I froze that exposure and the test before deferred reading, then checked all 13 digests of the disclosed parent.

## From the grid to one bit and a batch

Use integers $`W=tS`$ with $S$ a positive multiple of 36, $`t\ge2`$ and $`0\le R\lt t`$. Cells of the $`2W\times W`$ rectangle use the southwest to northeast diagonal and belong to the right half from column $W$ onward. The exterior is two except for labels zero and one at $`(W-1,0),(W,0)`$. A full triangle contributes $+1$ for cyclic $012$ counterclockwise, otherwise $-1$. Its vote is the half bit XOR the negative-sign bit. Nonzero sums of aligned $`S\times S`$ boxes must agree in sign within a half. Every occupied box needs a charged box in that half within Chebyshev distance $R$.

On each counterclockwise triangle subtract the number of $10$ edges from that of $01$ edges. This is exactly the signed contribution, including zero for a nonfull triangle. Internal edges cancel. Only the bottom inlet contributes to the whole, and only the seam of length $W$ can contribute to the right. Hence the right charge $d$ and the vote counts satisfy

```math
d_{\mathrm{left}}+d=1,\qquad |d|\le W,\qquad
T_1-T_0=2d-1,\qquad T=T_1+T_0 .
```

In particular $T$ is odd and the majority is $`[d\gt0]`$. With $`e=\min(T_0,T_1)`$ the promised $`2e/T\le2^{-(N-D(N))/(6j)}`$ eventually implies $`4e\le T`$ and $`T\le 6W`$. This direction does not require the box conditions.

### A small graph with no promised majority of its own

Let $`h_x,h_y`$ count the raw coordinate bits named on each axis anywhere in the gate inputs and output indices. Include unused gates. Put $`h_0=h_x+h_y\le2g+2`$. For each coordinate project its used bits in order of significance to a packed rank $P$. An increment can raise the rank by at most one since it clears trailing ones. Split the columns at $`0,1,W-2,W-1,W,W+1,2W-1,2W`$ and rows at $`0,1,W-1,W`$. Exterior and inlet flags at the four corners are constant per sector.

In each step interval $`[a,b)`$ let $`c,c+1`$ straddle the highest differing bit of the **vertices** $`a,b`$. Before this change all lower bits finish at one, after it they start at zero. Retain the consecutive rank lists from $`P(a)`$ to $`P(c)`$ and from $`P(c+1)`$ to $`P(b)`$, joined by the physical step $c$ even for identical projected ends. Each unit rise lifts to its first physical crossing on the relevant side. The two lists have the required endpoints and adjacent pieces share a vertex. This works also with no used bits on an axis.

In the [compact rectangle](https://github.com/amcnamara/research-complexity/blob/5e4f753c44b0ceb172685a32231e5afd7e53a303/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/locations.md#shorten-both-axes-for-the-converse) track the seam and inlet by position. Every compact cell lifts to two retained steps, preserving its four ordered labels and its half. The singleton pieces next to exterior exceptions prevent a lift across a boundary. Two neighbouring compact cells can lift far apart.

Make one vertex per compact triangle. An interior binary edge of type $01$ connects the triangle reading $10$ to the triangle reading $01$. Zero points to the sole exterior $01$ incidence. Missing proposals point to self, with unused codes looping. The inlet triangle points back to zero on its predecessor wire. Thus $`B(0)=B(A(0))=0\ne A(0)`$. A nonfull triangle has either one of each incidence or neither. In the latter case a loop contributes two. Every nonzero degree-one vertex is a full triangle and gives a genuine vote. A charged label $L$ can be made literal by encoding $u$ as $`(L(u),u)`$, setting $`L(0)=0`$, translating both proposals and looping invalid names.

There are a constant number of pieces with fewer than $`2^{h_x+1}`$ or $`2^{h_y+1}`$ steps apiece. Constant-many additions and comparisons on the short ranks, neighbour arithmetic, and a constant number of label evaluations cost $`O(g+1)`$ gates plus width. All masks, piece positions and offsets are compiled from the original print. No circuit reconstructs a long physical address.

### The multiplicities need the larger physical grid

Keep the union of products with at least one retained step. For any potential on ranks the discarded steps on an axis sum to zero change, by telescoping both lists and the connector. A discarded product has no exterior exceptions. The horizontal edge contributions of a cell are a difference of potentials in its row rank, and the vertical contributions a difference in its column rank. Summing in the corresponding directions cancels both. This deletes equally many votes of each kind within each sector.

Fix a retained occurrence on one axis. On the other axis split the step indices by the binary prefixes of $a$ and $`b-1`$. Besides singleton endpoints, classify each integer by its highest disagreement with its endpoint on the corresponding side. This gives aligned blocks with $v$ free low digits. Isolate each last step. Otherwise fix the number $r$ of trailing ones and all used bits strictly between $r$ and $v$. Both projected ranks are then fixed. If $Z(l)$ counts unused positions below $l$, exactly $`2^{Z(v)-Z(r+1)}`$ steps have those data. For a fixed triangle index these are distinct faces of one vote whenever full. Summing the class **counts** over 21 sectors, two product choices, two triangles, retained positions, at most $`2(N+1)`$ blocks and $`N+1`$ carry types gives at most

```math
336(N+1)^2 2^{h_0}\le M=2^u,\qquad u=h_0+10+2p(N).
```

For a positive threshold exponent $`a_*`$, ignore singleton groups. Per endpoint template, group each of $`v,r`$ by singleton used positions and intervening gaps. Within a pair of categories taking the largest permitted $v$ and smallest $r$ preserves all used bits of the transition and only increases the exponent. Passing the positive threshold forces $`r\lt v`$, even within a single gap. One-hot selectors, their running ORs and exactly-one checks cost linear size in the number of used bits plus one. For a given pivot the eligible carry indices form a prefix by $`Z(r+1)\le Z(v)-a_*`$. Compute **which prefix** in preprocessing, then use its single OR wire. Build the used ranks by per-bit selection, test the retained rank intervals on the other axis and evaluate the corners. This gives $`O(g+1)`$ gates including the constant number of templates. The potentially long exponent is never compared inside the short circuit.

### The branch and the highest occupied level

The coordinate fields are horizontal then vertical, low bit first within each field. Interpret high output one as label two and otherwise use the low output. Each gate can name two earlier wires. The print prefixes each binary dimension or radius with its unary length and a zero. For binary length $`\ell(0)=1`$, the raw widths, unary counts, three length-prefixed numbers, two constants, four truth bits per gate and all wire names give

```math
\begin{aligned}
i&=\ell(2W)+\ell(W),\qquad w=\lceil\log_2(i+g+2)\rceil,\\[0pt]
N&=2(\ell(S)+\ell(t)+\ell(R))+3+i+2+g(5+2w)+2w\\[0pt]
 &\ge 4\log_2 W+g(5+2w).
\end{aligned}
```

The supplied print would add $`i+1`$ bits. Use this shorter $N$ everywhere, including in $D$. The header is $`O(i)`$, so $`w=\Theta(p(N))`$ and $`g=O(N/p(N))`$. Define

```math
B_*=\left\lfloor\frac{N-D(N)}{6j}\right\rfloor-u,\qquad q=2^{B_*}.
```

Eventually $`B_*=N/(6j)-o(N)\gt0`$. Since $`4(k+1)\gt6j`$, $`q^{k+1}\gt6W`$. For odd $j$ use $`K=k`$ ordinary questions. For even $j$ use $`K=k-1`$ ordinary questions if $`q^k\gt6W`$, and $`K=k`$ short questions otherwise. These integer tests take polynomial time before any graph response.

In the last case $`4k=6j`$ and $`kB_*\le\lfloor\log_2 W\rfloor+3`$. Combining the floor and length bounds yields

```math
g(5+2w)\le D(N)+6j(u+1)+12.
```

With $`u\le2g+12+2p(N)`$ the coefficient of $g$ on the right is $`12j`$. Eventually $`w\ge12j`$, so $`gw=O(p(N)^b)`$. This pays for **both** the graph and each predicate at $`O(p(N)^{b-1})`$ gates, including graph width. Under a polynomial-length reduction $`p(N)=O(p(n))`$ even when the output is much shorter than its input. Finite small lengths allow a fixed bounded computation with a dummy valid graph. All promised images meet the conditions. Syntax or guard failures elsewhere may use a default.

At level zero allow each obtainable compact vote. At positive level $`i'`$ allow either vote with a physical class of size at least $`q^{i'}`$. If a wrong vote occurs then $`e\ge q^{i'}`$, including at zero. The margin gives $`T\ge2Mqe`$. The correct classes cover at least $`T-2e\ge Mqe`$ distinct faces after balanced deletion. Their summed sizes may be larger. At most $M$ classes therefore suffice to force one of size at least $`qe\ge q^{i'+1}`$. A wrong vote at $K$ would contradict $`T\le6W\lt q^{K+1}`$. Thus the highest occupied level $r$ is unanimous for the correct bit.

After the graph returns $z$, put $`f(i')=z\oplus(i'\bmod 2)`$. In parallel ask for each positive $`i'\le K`$ whether **some** level at least $`i'`$ offers $`f(i')`$. These are constant-size disjunctions of existential tests at the chosen scale. Count zero as a hit. The last hit is $r$ if $`f(r)`$ is correct, and $`r-1`$ otherwise, using level $r$ in the preceding suffix. An incorrect match at $`r=0`$ is impossible. This uses every obtainable initial bit correctly even with gaps.

## A unanimously wrong first vote

As an adverse check take $`U=2^\rho`$, $`W=72U`$, $`S=36U`$, $`t=2`$ and $`R=0`$. In columns $`64U\le x\lt80U`$ below height $`64U`$, use the labels $`0,2,2,1`$ by row modulo four. Leave everything else two, subject to the true exterior. The four highest horizontal bits equal binary 0100 in the stripe. Three gates test this, one tests the result together with a zero high vertical bit, one compares the two low vertical bits for equality, and one NAND supplies the high output. Use the lowest vertical bit directly as the low output. This gives $`g=6`$, $`h_0=7`$, $`w=\lceil\log_2(2\rho+23)\rceil`$ and $`N=4\rho+68+14w`$.

The bottom inlet supplies the only zero vote. Each of the $`16U-1`$ interior wraps from phase three to zero gives one negative face at the left edge and one positive at the right. There are no other changes using two distinct nonblank labels. Both left boxes have negative charge and both right boxes positive. Thus $`T=32U-1`$, $`e=1`$. For large $`\rho`$, $`N\le6(\rho+3)`$ and $`2/T\lt2^{-(\rho+3)}`$, sufficient for every allowed deficit.

But the three used vertical bits on the middle piece give the lists $`1,2,3`$ and $`4,5,6,7`$. The only nonblank interior row in this compact sequence has label one, with blank neighbours. The compact graph offers **only zero**. By contrast the physical left step $`64U-1`$ is a retained connector and the block $`[32U,64U)`$ with $`y\equiv3\bmod8`$ supplies $`4U`$ equal one votes in a single class. The carry has two trailing ones. This beats every requested threshold eventually. For $`j=1`$ this follows from the strict leading inequality $`4k\lt6j`$. For $`j\ge2`$ use $`k\ge3`$, $`kB_*\le N/4-ku`$, $`u=17+2p(N)`$ and $`w\le p(N)`$.

[wrap.py](wrap.py) checks the literal six-gate template and index-width jumps. It also counts all cells at $`U=1,2,4`$. A separate radius test ends the bottom pattern at $`32U`$, then uses labels zero, one, one, zero on the four bands with $`\lfloor y/U\rfloor`$ equal to 64, 65, 67, 68 respectively. The two upper boxes are occupied with zero charge. They fail radius zero and pass $`R=1=t-1`$. This variant tests the box rule alone. Among 216 arithmetic cases with an oscillating deficit, 40 used the ordinary mode, 48 short, and 128 were below the eventual guards.

## From the graph and batch to one grid

### Requiring only positive certificates

For the selected budget fix the graph and prepare both padded batches of $K$ questions. Prune unused existential gates and rename inputs consistently. A connected cone of $a$ binary gates uses at most $`a+1`$ distinct inputs by the edge count, also valid for a direct wire. Fixing the original input, tabulate both polynomial decoders on their $`2^K`$ answer strings. Write $`f_z(Y)`$ for the decoder on graph bit $z$ and yes set $Y$.

At level zero retain the graph but label endpoints of bit $z$ by $`f_z(\varnothing)`$. At level $`i'`$ offer a bit if there exists a nonzero endpoint with original bit $z$ and a strictly increasing chain from the empty set with $`i'`$ changes of $`f_z`$, ending at a subset of the true yes set. The offered bit is $`f_z(\varnothing)\oplus(i'\bmod2)`$. A degree-one test checks $`A(B(u))=u`$ and $`B(A(u))=u`$ at a guessed nonzero vertex $u$ and requires exactly one to return the vertex. This excludes loops. The test costs a constant number of graph evaluations plus linear work in $m$.

Enumerate the possible chains at construction time. Their terminal sets specify a monotone OR of ANDs of the old answers. Give each old question independent witness bits and reuse its output within the new predicate. Thus every feasible subset can be witnessed and a false answer cannot be asserted true. No certificate of nonexistence is required. Since $K$ is fixed, both votes on every level have existential predicates of the selected scale.

If a chain ends in a wrong bit, appending the actual yes set is a strict increase and corrects it. The chain has length at most $K$. This proves unanimity at the joint maximum despite different initial votes or different branch maxima. Including unreachable histories would be unsound. For example a reachable constant-zero decoder and an unreachable decoder flipping to one on a true question would incorrectly offer just one at the highest level without the endpoint test. [Chains.lean](Chains.lean) proves the general argument including monotonicity, the cap and the joint maximum.

### Checking the literal placement

Let $F$ count graph, label and predicate gates. Use a common width $`\nu\ge m+9`$ covering all pruned witnesses. Count every padded word. Take $`L\ge2\nu+1`$ and set

```math
h=KL+2,\quad c=\ell(4K+1),\quad \rho=h+c,\quad
W=72\cdot2^\rho,\quad S=W/2,\quad t=2,\quad R=0 .
```

For the base use the linked tile construction with $`V=2^m`$ and half-width $`w_0=36(2V+2)`$. I checked the placement before imposing any agreement. Each nonzero vertex has two consecutive columns in the half given by its label XOR its source status. Columns start at twice its index plus either zero or $`2V+4`$. The inlet uses the two central bottom tiles. Each arc has its own horizontal row at the tail index plus one. The incoming and outgoing columns are disjoint across vertices and meet only the appropriate bottom join. Loops have both directions.

Each used port reads $01$ in counterclockwise order on entry and $10$ on exit. Shared edges therefore agree. Two-port tiles extend each binary perimeter value forward across the following twos in a separate cyclic word. Each point of the first inner ring copies that word at its projection onto the nearest side. In boundary cells touching a two the carried value is constant there, since changes occur only across binary ports. The corner projections agree and the remaining interior is binary. This works also on the double inlet tile. At crossings the two adjacent entrance-to-exit turns use disjoint routes in the three-by-three subdivision and the same outer port offsets. Only a lone port creates a full triangle. Thus the base has exactly one positive face per sink and one negative per nonzero source, with the required votes. Local row and column ownership, division by constant 36, and a constant number of proposal and label evaluations cost $`O(F+m)`$ gates.

Place that rectangle in band zero by replacing each vertex by a block of side $`P=2^{h-\nu}`$. Use small coordinates $`w_0+\lfloor(x-W)/P\rfloor,\lfloor y/P\rfloor`$ and blank padding. Since $`2w_0\lt2^\nu`$, the footprint fits. Only a cell advancing both coordinates can be full, and each small cell has exactly one such image, preserving order and side. At height one the copied inlet consists of adjacent constant runs of length $P$ at the seam. The true bottom override adds no face. The cell across the seam is binary and all other bottom cells omit one binary label. The original bottom cells copy higher up at $`P-1\ge1`$.

For each positive level $a$ and proposed vote $z$ use band $`4a-2+2z`$ of height $`2^h`$ in columns $`[64\cdot2^\rho,80\cdot2^\rho)`$. The high $`\nu`$ within-band bits are the witness. On acceptance read two phase bits starting at low position $`h-aL-2`$ and print $`z,1-z,2,2`$ by phase. The lowest possible start is zero and neither bit overlaps the witness. There are exactly $`2^{aL-\nu}`$ complete cycles per word. Only the phase-zero to phase-one change contributes, with triples $`(2,z,1-z)`$ at the left and $`(z,2,1-z)`$ at the right in counterclockwise order. Both vote $z$. The final blank phase prevents a spurious face at a witness boundary. Blank bands separate the levels.

### Counting both edges and both votes

If level zero is the last, all graph votes agree. This makes every occupied box charged, with a fixed sign in its half. Otherwise let $a$ be the highest active level. One accepted word there suffices for $`C_a\ge2\cdot2^{aL-\nu}`$ faces, all correct. At any lower positive level $`i'`$ allow both votes, all words, and both edges, giving at most $`4\cdot 2^{i'L}`$ faces. With at most $`2^m`$ base faces, induction using $`2^\nu/2^L+4\le2^\nu`$ yields

```math
 1\le C_{\lt a}\le2^{\nu+(a-1)L},\qquad
 C_a\ge 2\cdot2^{L-2\nu}C_{\lt a},\qquad
 \frac{2e}{T}\le\frac{2C_{\lt a}}{C_a}\le 2^{-(L-2\nu)} .
```

Allow every earlier vote to be wrong. The difference in favour of the correct bit still exceeds one. Neither charge $d$ nor $`1-d`$ can then vanish, and the sign decision is correct. Only the two central bottom boxes $`(1,0),(2,0)`$ can be occupied. The bottom footprint extends less than $S$ on each side, the stripe edges are strictly inside those columns and $`(4K+1)2^h\lt S`$. Thus the sign and radius promises hold with $`R=0`$, even with mixed earlier levels.

### Paying for the exact print

Compute the base quotient by dropping $`h-\nu`$ bits **before** subtracting $`W/P`$, which is integral. Only $`\nu+c+O(1)`$ bits remain. Column and band tests use a fixed number of high bits, and phase and word taps are direct wires. Thus $`g=O_K(F+\nu+1)`$ independently of $L$. The indices of all these taps still cost $w$ bits each. The three-number header costs $`2\rho+21`$ bits. With $`i=2\rho+15`$, this gives

```math
 N=4KL+46+4c+g(5+2w)+2w,\qquad
 N-D(N)\le6j(L-2\nu)\quad\text{required for the estimate above}.
```

* **Ordinary branch.** The difference $`6j-4K`$ is two for odd $j$ and four for even $j$. A sufficiently large fixed multiple of $`(F+\nu+2)^2`$ for $L$ covers $`12j\nu`$, the constants and the gate and wire overhead since $`w=O_K(\log(L+F+\nu+2))`$. Here $`D\ge0`$ suffices.
* **Short branch.** Now $`6j=4K`$. Both $F$ and $`\nu`$ are $`O(s(n))`$. Put $`L=2^{A p(n)}`$ for a fixed large integer $A$. For all sufficiently large $A$, $`w\le A p(n)+O_K(1)`$ and $`N-4KL+12j\nu\le C(A+1)p(n)^b`$ with $C$ independent of further increases of $A$. But $`N\ge L`$ and the eventual lower bound gives $`D(N)\ge c_0 A^b p(n)^b`$ for some $`c_0\gt0`$. One choice of $A$ covers this inequality, the onset of the bound, and $`L\ge2\nu+1`$ for all inputs, including bounded lengths.

This uses no monotonicity in $D$. The resulting $L$ is polynomial in $`n+2`$. The printer writes the binary dimensions with their prefixes, unary counts, gates and outputs. It needs neither a vote nor a location. In particular $`j=1`$ gives one ordinary question after the bit. At $`j=2`$ there are two ordinary or three short questions after the bit, with the graph already subject to that choice.

## Comparing to the supplied class

**Necessity, confirmed.** We have $`T_{j-1}\subseteq H\subseteq T_j`$ and $`T_j\subseteq G`$. For the latter, use one-bit constant proposals $`A(u)=1`$, $`B(u)=0`$, giving just the edge from zero to one. Ignore the returned bit. The ordinary allowance is at least $j$ in either parity. Thus $`G=H`$ forces $`H=T_j`$.

Take the total problem consisting of $j$ indexed circuit satisfiability questions and the decoder's answer table, rejecting malformed strings. It is complete for $`T_j`$ by compiling the verifiers and evaluating the decoder on the constantly many possible answer vectors. Under the last equality a fixed hybrid machine decides this problem. On its short branch, **before any query**, replace the whole instance by the new questions and the full answer table for this branch on this input. Fill any unused question slots by false. Prune and renumber the existential inputs of each cone, preserving every repeated use of a bit. This gives an unpadded package of length $`O_j(s(n)\log(s(n)+2))=o(n)`$, including indices, counts and table.

Repeat on strictly smaller packages above a fixed threshold. This takes polynomial time even with only one bit of shrinkage per step. Stop at a bounded case decidable by exhaustive evaluation or the ordinary branch of the same machine. The decision has been preserved at each step. There is at most one batch of $`j-1`$ ordinary queries in all. Completeness now gives $`T_j=T_{j-1}`$, with $`T_0=\mathrm P`$.

**Sufficiency, confirmed.** Remove the graph from the level description by choosing a fixed initial colour $c$. Ask the suffix questions for $`f(i')=c\oplus(i'\bmod 2)`$ starting at **zero**, where existence of a level-zero vote is tested by a guessed endpoint. If there is a hit, the last hit gives the peak colour by the same two cases. If there is none, the peak must be at zero with colour $`1-c`$. This puts $G$ in $`T_{k+1}`$ by ordinary polynomial-size existential questions on all reduction images.

Assume $`T_j=T_{j-1}`$. XOR of a $`T_{j-1}`$ decision with one NP answer stays in $`T_{j-1}`$ by appending that question in parallel. As an independent way to check iteration, for a fixed batch with true set $Y$ and decoder $f$ use

```math
 f(Y)=\bigoplus_{S\subseteq Y}\ \bigoplus_{U\subseteq S} f(U).
```

Indeed the multiplicity of $`f(U)`$ is $`2^{|Y\setminus U|}`$ for $`U\subseteq Y`$. For each possible $S$, compute the inner coefficient during preprocessing and test its conjunction with $`S\subseteq Y`$ by simultaneous positive witnesses. There are constantly many NP predicates. Iterating the closure shows $`G\subseteq T_{j-1}\subseteq H`$. The opposite inclusion follows from $`H\subseteq T_j\subseteq G`$. This establishes the criterion on total languages, without deciding the collapse or the optimality of an extra ordinary question.

## Prior work and limits

The [supplied-triangle budget](https://github.com/amcnamara/research-complexity/blob/5e4f753c44b0ceb172685a32231e5afd7e53a303/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/questions.md#models) uses the printed address both to obtain the first vote and to charge the two additional coordinate fields. Here the initial bit must work for every reachable answer, and the leading coefficient drops from six to four. Both effects enter the verdict.

* The signed incidence identity is the planar case of [Friedl, Ivanyos, Santha and Verhoeven, v1, Theorem 2](https://arxiv.org/pdf/quant-ph/0505185v1#page=6). For endpoint signs in a different layout compare [Kontogiannis et al., v3, Lemmas 4.3 and 4.5](https://arxiv.org/pdf/2609.23879v3#page=28). The checks here use the actual exterior, diagonal, projected ranks and charged local gates of this assignment.
* For single-decoder mind changes see [Beigel and Chang, pp. 6–7 before Lemma 12](https://cis.temple.edu/~beigel/papers/bc-cqueries-journal.pdf#page=7). For descending sets and difference representations see [Buss and Hay, pp. 12–13](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/ttreducecs/paper.pdf#page=13). The joint maximum here additionally needs a reachable graph bit, common final answer and physical gate budget.

I checked the program and history, semantic results, primary texts and citation links in both directions. The offline search included the November 10, 2026 S2AG CS v2 snapshot (citing years from 2020 and abstracts from 2018), arXiv changes through December 25, 2026 and July 2026 Crossref to arXiv links. Coverage is incomplete and some local vectors were stale. The Beigel–Chang [conference identifier](https://doi.org/10.1109/istcs.1997.595168) had 13 citing records in the S2 cache and two in the OpenAlex feed. The [journal identifier](https://doi.org/10.1006/inco.2000.2918) was unresolved in the S2 graph. Buss–Hay had 29 journal and three conference citing records and no outgoing edges there. Searches at the Friedl preprint and journal identifiers and the Kontogiannis preprint returned no S2 graph edges. **Priority remains open.**

## Verification and replay

* [Boundary.lean](Boundary.lean) checks the local directed degree and sign identities, the overridden inlet at every magnification used here, and the stripe transitions, including a free next row at a word boundary.
* [Chains.lean](Chains.lean) checks the change certificates and the unanimous joint maximum. [Counts.lean](Counts.lean) checks sign and seam arithmetic, promotion with overlap, the last level and the small-budget estimate from its numerical hypotheses.
* I also reran the four pinned Lean files covering first crossings, suffix decoding, pure dilation, print and dilution arithmetic. Under Lean 4.19.0 the reported axioms use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The geometric cover, gate compilation, tile layout, asymptotic bounds and class reductions including repacking still use hand proofs.
* The pinned Python checks include 43,690 single and 10,496,170 paired profiles (1,033,164 mixed bases), 364 dilations (276 mixed), 16 combined boards, 18,042 intervals, 72 compact grids and 768 ordinary and 384 short padding examples. These are finite controls. The six-gate and radius tests above are separate.

Replay from the repository root with the matching built Mathlib packages.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-unnamed-grid
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote
pin=5e4f753c44b0ceb172685a32231e5afd7e53a303
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
for file in Levels Steps Stretch Budget; do
    git show "$pin:$parent/$file.lean" | check_lean_file --stdin
done
for file in layers charges placement lift; do
    git show "$pin:$parent/$file.py" | python3 -B -Werror -
done
for name in Boundary Chains Counts; do
    check_lean_file "$here/$name.lean"
done
python3 -B -Werror "$here/wrap.py"
node graph/github_math.cjs "$here/review.md"
node --test graph/test_markdown_math.cjs
```
