# Parallel question budgets for signed grid votes

**Confirmed for the three assigned statements.** This checks [bit-small-questions](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/comparison.md) at `df35a69cc019fb2419b18b548ba5caa7be1fcd77` for the alternative obligation. All languages below are total. A promise reduction must send every input to an instance satisfying every promise. An extension may answer arbitrarily elsewhere subject to its resource bound.

Fix integers $`j\ge1`$ and $`b\ge3`$. Put $`p(n)=\lceil\log_2(n+2)\rceil`$. The nonnegative integer function $`D(N)=\Theta(p(N)^b)`$ is fixed and computable in time polynomial in $N$. For a grid print of length $N$ let $T$ count the full triangles and let $e$ be the smaller of the two vote counts. The normalized deficit satisfies

```math
 \frac{2e}{T}\le 2^{-(N-D(N))/(6j)} .
```

Let $`T_k`$ be the class of languages decidable in polynomial time with at most $k$ parallel NP questions. The class $H$ chooses before querying between $`T_{j-1}`$ and at most $j$ existential circuits, each with $`O(p(n)^{b-1})`$ physical binary gates and only constants and existential inputs. Both modes are uniform and deterministic with polynomial time for all preprocessing, writing and postprocessing on every input. The decoder may see the original input. The two budgets cannot be mixed in one batch.

| Claim | Verdict | Inputs and external premises |
|---|---|---|
| Total extension in $H$ | Confirmed | Any supplied full face, the stated exterior, charged print and upper bound on $D$ suffice. Box agreement and proximity are unused. I verified the oriented identity and cancellation directly. |
| Every language of $H$ reduces to the promise | Confirmed | Uses the lower bound on $D$ for the short mode. The imported stripe construction is checked below including the supplied address and every occupied box at $t=2,R=0$. |
| $`H=T_j`$ exactly when $`T_{j-1}=T_j`$ | Confirmed | Independent of the grid. Uses fixed $j$, compact existential circuits and the whole decoder table. No hierarchy assumption. |

The only general computational fact needed in the two translations involving unrestricted NP is uniform polynomial compilation of a fixed polynomial-time witness verifier, with the instance fixed. One can unroll its bounded tape configurations into Boolean gates, with polynomially many cells at each time and polynomial printing cost including references. No hardness assumption or unverified external theorem is needed. The equivalence decides neither class equality. These conclusions concern the signed grid decision and give no lower bound for the common endpoint bit.

**Independence.** This session had earlier exposure to the sprint, including signed grids, margin, box size, choice and circuit costs. The full disclosure and adverse test were frozen before opening this parent. I challenged the supplied minority vote, sparsely read coordinates, power-of-two changes in wire width, oscillating slack, arbitrary answer tables and repeated changes of mode. My checks include three Lean modules and a separate circuit printer and reader.

## 1. Total extension

### Signed count and the limit on the number of levels

Use the integer rectangle $`[0,2W]\times[0,W]`$ with $W=tS$, $`t\ge2`$ and $S$ a positive multiple of 36. Each unit cell has a southwest-to-northeast diagonal. Exterior labels are two except for zero and one at $`(W-1,0),(W,0)`$ respectively. Elsewhere the high output bit selects label two when set, and the low bit is the label otherwise. Cells starting at horizontal coordinate $`x\ge W`$ are on the right. A full triangle has all three labels and is positive for cyclic $012$ counterclockwise. The supply specifies one such triangle by its cell and which side of the diagonal it occupies.

The charge of an aligned $S$ by $S$ box is its signed sum of full faces. Within a half all nonzero charges must agree in sign. Every occupied box must lie within Chebyshev distance $R$ in box indices of a charged box of its own half, with $`0\le R\lt t`$.

For labels in counterclockwise order give an edge flux $+1$ on $01$, $-1$ on $10$ and zero otherwise. The three fluxes sum to the signed full-face indicator, including zero on repeated labels. The two triangles of a cell with corners southwest, southeast, northeast, northwest in order $a,b,c,d$ use $`(a,b,c)`$ and $`(a,c,d)`$. Their shared diagonal cancels. Interior sides do too. [Bands.lean](Bands.lean) checks the local identity on all triples.

The bottom edge from $`(W-1,0)`$ to $`(W,0)`$ supplies total sign one. On the right only the seam contributes, so the right sum $r$ has $`\lvert r\rvert\le W`$. The vote is the right-half bit XOR the negative-sign bit. Thus votes for one minus votes for zero equal $`r-(1-r)=2r-1`$. The strict majority always gives $`[r\gt0]`$. When the deficit is at most one half, $`T\le 2\lvert 2r-1\rvert\le 6W`$. This argument does not presume the supplied vote is correct.

### Checking the projected groups

The [projected cover](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/projection.md) uses the distinct coordinate bits occurring in the two input wires of any gate or either output. Their number $`h=h_x+h_y\le 2g+2`$ counts even direct outputs and may include unused gates. Project an integer on one axis by deleting unobserved bits and packing the rest in order, giving rank $P(x)$.

I checked the retained-step argument by recursion on low bits. For an ignored bit, project the quotient by two. For a kept bit, double the projected quotient and add the remainder. When the quotient changes the remainder goes from one to zero. Induction gives $`P(x+1)\le P(x)+1`$, also for an empty mask. To split a step interval $`[A,B)`$, first compare the endpoint **vertices**. If their quotients coincide use $c=A$. Otherwise split the quotient interval at $d$ and take $c=2d+1$. Restoring low ones on the left and zeroes on the right gives

```math
 A\le c\lt B,\qquad P(A)\le P(c),\qquad P(c+1)\le P(B).
```

[Axis.lean](Axis.lean) proves these facts and the rank bound. Keep step $c$ and one occurrence crossing each intervening forward rank on either side. First passage exists by the unit bound. With $m$ used bits there are at most $`2(2^m-1)+1`$ retained occurrences. For any integer potential on ranks, the increments on the two retained lists telescope to the two endpoint differences. Adding the connector gives the increment for the whole interval. Consequently the discarded steps have zero total increment for every potential. The retained support can be recognized with two rank intervals, a successor check and one fixed pair in $O(m+1)$ gates. An existential test need not specify which physical crossing was retained.

Split the columns at $`0,1,W-2,W-1,W,W+1,2W-1,2W`$ and the rows at $`0,1,W-1,W`$. Each sector fixes the half and all exterior overrides at each corner. A sector touching an exterior has a singleton step axis and loses nothing. Elsewhere keep both products obtained by retaining one axis and using the other in full. What is omitted is exactly the product of the two discarded sets. For each horizontal step, its flux along the bottom minus its flux along the top sums to zero over discarded vertical steps by the potential identity. Likewise the right minus left flux vanishes after summing over discarded horizontal steps. The omitted faces therefore balance within each half. Overlap of the kept products is harmless because the omitted faces are counted outside their **union**.

For a retained occurrence, classify the other axis as follows.

1. Split the **step indices** using $A$ and $B-1$ as singletons, once if equal. For any other index the highest bit where the endpoints differ determines the side. Its first lower disagreement with that side's endpoint fixes a pivot $v$ and hence a block with $v$ free low bits. This partitions all remaining indices.
2. Take each last step separately. For a nonlast step with $t'$ trailing ones, fix the used bits strictly between $t'$ and $v$. The pivot and higher used bits are fixed by the template. The carry determines the bits through $t'$ on both ends. Both projected ranks are fixed. For $Z(r)$ the number of unused positions below $r$, the exact group size is $`2^{Z(v)-Z(t'+1)}`$ by independent choice of the untouched middle bits.
3. For each triangle index the vote is fixed whenever full. At most $2(N+1)$ blocks, $N+1$ carry or last-step types, $`2^m`$ middle patterns, the retained-axis bound, 21 sectors, two products and two orientations give at most $`336(N+1)^2 2^h`$ groups. This is bounded by $`M=2^u`$ with $`u=h+10+2p(N)`$.

**Gate cost at arbitrary gaps.** For a positive threshold exponent $a$ the singleton cases cannot help. On each endpoint template separately, classify a position by equality to a used bit or by the gap between used bits, including the outer gaps. Each list has at most $2m+1$ categories. Replace a pivot by the largest allowed pivot in its category and a carry by the least possible carry in its category. The projected pair stays fixed, and the exponent cannot decrease. Conversely $`Z(t'+1)+a\le Z(v)`$ forces $`t'\lt v`$ and certifies a real block and carry, even within the same gap. Empty lists give a constant rejection.

With one selected bit per list, running OR and a second-hit flag enforce uniqueness. Prefix and suffix ORs compare either selector with any fixed used position. For each pivot the acceptable carries form a prefix. Preprocessing computes the last eligible wire by integer arithmetic on the original input. The circuit connects to that wire without a variable-width comparator. In the pinned selector, for lists of lengths $r,s$ the two validity and comparison arrays cost at most $`4(r+s)+2`$ gates, the threshold and final conjunctions $2s+2$, and the two projected endpoints $8m$ more. This gives $28m+14$ with complements absorbed into binary tables. Four labeller copies read the packed coordinates. Fixed sector choices, overrides, orientations and vote tests cost constant overhead per copy group. The number of templates is constant. Thus $O(g+1)$ gates and existential bits suffice for the whole predicate. An existential assignment specifies one group's properties. Combining its choices does not require checking a physical address or counting the union by a circuit.

### Choosing and decoding the batch

Let $`\ell`$ denote binary length with $`\ell(0)=1`$. The three binary geometry fields with unary lengths and terminators cost $`H_0=2(\ell(S)+\ell(t)+\ell(R))+3`$. Let $`i=\ell(2W)+\ell(W)`$, $`w=\lceil\log_2(i+g+2)\rceil`$. Coordinates come horizontal first, low bit first within each field. The unary input count, unary gate count and supplied address cost $`i+1,g+1,i+1`$ respectively. Each gate then needs four table bits and two indices, and there are two output indices. Thus

```math
 N=H_0+2i+3+g(5+2w)+2w\ \ge\ 6\log_2 W+g(5+2w).
```

Indeed $W=tS$ and $`\ell(2W)=\ell(W)+1`$. Also $`H_0\le 3i`$, so $`N+2\le(5+2w)(i+g+2)`$ and $`w\le p(N)\le 2w+3`$. The supply pays for two of the six leading units. There is no omission of dead gates or repeated indices.

Put $`s=\lfloor(N-D(N))/(6j)\rfloor`$ and $B=s-u$. For sufficiently large lengths $`s\ge1`$, so the preceding bound $`T\le6W`$ applies on promise. If $`jB\gt\lfloor\log_2(6W)\rfloor`$, take $k=j-1$ ordinary queries. Otherwise the failed guard implies

```math
 g(5+2w-12j)\ \le\ D(N)+6j(13+2p(N))+16 .
```

This follows by substituting $`s\gt(N-D(N))/(6j)-1`$, $`u\le 2g+12+2p(N)`$ and $`6\log_2 6\lt16`$. Eventually $`w\ge 12j`$, so the coefficient on the left is at least $w$. Hence $`g=O(p(N)^{b-1})`$ on this branch. Now $`B=N/(6j)-O(p(N)^b)`$, so $`(j+1)B\gt\log_2(6W)`$ eventually. Take $k=j$ short queries. All branch decisions use integer operations before the batch.

In either case $`q=2^B\ge2`$ and $`q^{k+1}\gt 6W`$. Set level zero present with the vote of the supplied face. For each level $a$ from one through $k$ test existence of a group of size at least $`q^a`$ with the supplied vote flipped $a$ times. Return the vote at the highest present level, allowing holes.

If a present level $a$ is wrong then $`q^a\le e`$, even at zero where the supplied face might have been discarded. At most $e$ correct faces were discarded, by balance. The deficit gives $`T\ge2Mq e`$ since $`Mq=2^s`$. Thus the retained correct faces number at least $`T-2e\ge Mq e`$. The sum of sizes of correct groups dominates that union. Some correct group has size at least $`qe\ge q^{a+1}`$. This either gives the next hit or contradicts the ceiling. [Levels.lean](Levels.lean) checks the inference with finite sets, including overlaps and the level-zero case.

Syntax, geometry and the supplied face can be checked directly. Reject failed local checks. Below a fixed cutoff direct finite evaluation costs bounded time. At larger lengths the branch size estimates hold on all structurally valid prints, since they use only header sizes, the circuit and the fixed bound on $D$. The query construction and bounds therefore apply even on inputs failing global promises. Only the correctness proof needs those promises. This gives a single total extension in $H$.

## 2. Reduction into promised grids

### Compile answers into levels

Run the given machine's preprocessing to select one mode. Use $k=j-1$ slots in the ordinary mode and $k=j$ in the short mode, filling unused slots with always-false predicates. Compute the decision table $f$ on all $`2^k`$ reply sets by deterministic simulation with the original input. Use the machine's polynomial clock also on hypothetical replies, assigning arbitrary outputs on timeout. Put $`v=f(\varnothing)`$. For each $a$ between one and $k$, mark the end sets of all strictly increasing chains from the empty set with $a$ changes of the decision, one change per step. Form an OR over marked sets of the AND of the predicates in that set.

Use a separate block of witness variables per original predicate within each new circuit. A predicate used several times in the same circuit can share its output. Any verified end set is contained in the true yes set $A$. Conversely, witnesses for its elements can coexist whenever it is contained in $A$. So the successful levels form a prefix. If a longest chain ended with the wrong decision, appending $A$ would strictly extend it. The last successful level, counting zero, therefore has the correct parity relative to $v$. This works for arbitrary postprocessing, including negated answers. Substituting guessed verification bits directly into an arbitrary nonmonotone $f$ would let the guess hide a true answer.

For the ordinary case compile the fixed NP predicates in polynomial size. For a short question with $s$ binary gates, at most $2s+1$ input names can occur at gate pins and its output. Prune and consistently relabel them, preserving repeated names. A direct output still uses at most one name. The number of terms is at most $`2^k`$, each of size at most $k$. Consequently the total gate count $F$ of all new predicates and a common witness width $`\nu`$ are polynomial in $n$ in the ordinary mode and $`O_j(p(n)^{b-1})`$ in the short mode. Padding checks fit these bounds. Multiple accepting words are allowed.

### Check of the imported placement

The [grid argument](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/grid.md#lower-translation-at-exact-padding) imports the [sixth review's placement](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md#lower-bound-by-changing-the-spacing-of-repeated-stripes). I verified that the cited report has the same Git blob at both revisions. I used the model and placement in lines 37–50 and 80–119. The following checks discharge that input for the assigned claim.

For $`k\ge1`$ choose an integer $`L\ge\nu+3`$. Write

```math
 h_0=kL+2,\qquad c=\ell(2k+1),\qquad \rho=h_0+c,\qquad
 W=72\cdot2^\rho,\quad S=W/2,\quad t=2,\quad R=0 .
```

Use label two as blank, keeping the prescribed exterior. Vary the interior only in the columns $`[64,80)\cdot2^\rho`$. Band $a'$ means rows with $`\lfloor y/2^{h_0}\rfloor=a'`$. Band zero is blank when $v=0$ and label zero inside the stripe when $v=1$. The only full face here is the lower triangle in cell $`(W-1+v,0)`$, with counterclockwise labels $012$ or $120$ respectively. In the latter case the preceding cell uses only zero and one. The bottom exception at $W-1$ cannot form a further full face one column to its left. This gives a positive face voting $v$ independently of the predicates. For $k=0$ the same bottom layouts alone suffice, for example at $W=72$ with an all-blank or all-zero interior.

For positive level $a$ use band $2a$. The top $`\nu`$ bits within the band select a witness. A rejected word gives blank rows. For an accepted word the phase, read at positions $`(k-a)L`$ and $`(k-a)L+1`$ from the low end of the vertical field, runs through four values. Their labels are $`z,1-z,2,2`$, where $`z=v\oplus(a\bmod2)`$. These two bits lie below the witness field. The witness occupies $`2^{h_0-\nu}`$ rows and the cycle period is $`2^{(k-a)L+2}`$, giving exactly $`2^{aL-\nu}`$ cycles per accepted word.

For consecutive stripe labels $x,y$, the two signs on the left border cell are $`(\mathrm{flux}(x,y),0)`$ and those on the right are $`(0,-\mathrm{flux}(x,y))`$. The stripe interior repeats labels. Only the first phase transition has nonzero flux. Trailing blank phases and intervening blank bands exclude extra transitions between witnesses or levels. The left and right border faces both vote $z$. Their column indices are $`64\cdot2^\rho-1`$ and $`80\cdot2^\rho-1`$. They and the supplied face lie in the bottom pair of boxes adjoining the seam, since $`(2k+1)2^{h_0}\lt2^\rho\lt S`$.

If level $a$ has $`n_a`$ accepting words, it contributes $`2m_a`$ faces with $`m_a=n_a2^{aL-\nu}`$. Suppose $a$ is the last nonempty level. Earlier votes including the supplied one number at most $`1+2\sum_{i=1}^{a-1}2^{iL}\le4\cdot2^{(a-1)L}`$. The last level has $`m_a\ge2^{aL-\nu}`$. Hence its vote wins by more than one and

```math
 \frac{2e}{T}\le \frac{4\cdot2^{(a-1)L}}{2^{aL-\nu}}=2^{-(L-\nu-2)} .
```

If either side had zero charge, the difference of votes would have magnitude one. Thus both occupied boxes have nonzero charge. When all predicates fail only the supplied face remains, and its box has charge one. Either way the within-half sign and radius-zero requirements hold. [Bands.lean](Bands.lean) checks the local signs, bottom triangles and last-level inequalities from the histogram and sign identities.

### Self-consistent printed length

The horizontal test reads the high four bits since the stripe is aligned at multiples of $`2^{\rho+4}`$. Band comparisons read $c+7$ high vertical bits. Phase and witness inputs are direct taps with charged indices. Thus $`g=F+O_k(1)`$. Using $`\ell(S)=\rho+6`$, $`\ell(2)=2`$, $`\ell(0)=1`$ gives $`H_0=2\rho+21`$ and $`i=2\rho+15`$. Substituting in the full length, including the address, gives

```math
 N=6kL+66+6c+g(5+2w)+2w .
```

It suffices that $`N-D(N)\le6j(L-\nu-2)`$. Both choices below fix the padding from the original input length.

* For $`k=j-1\gt0`$, the surplus $6L$ absorbs $`66+6c+g(5+2w)+2w+6j(\nu+2)`$ for a sufficiently large fixed polynomial $L$ in $n+2$. For example dominate $`g+\nu+2`$ by a polynomial $P(n)$ and take a sufficiently large constant times $`P(n)^2`$, increasing $P$ to dominate $n+2$. The index width grows only logarithmically in $`L+g+2`$. Nonnegativity of $D$ suffices.
* For $k=j$, take $`L=2^{A p(n)}`$ with fixed sufficiently large integer $A$. Uniformly for larger $A$ we have $`L\ge g+\nu+3`$, $`w\le A p(n)+O_j(1)`$ and $`p(N)\ge A p(n)`$. Thus $`N-6jL+6j(\nu+2)\le C(A+1)p(n)^b`$ with $C$ independent of further increases of $A$. The lower growth bound gives $`D(N)\ge c_0 A^b p(n)^b`$ for a constant $`c_0\gt0`$ once $N$ passes its cutoff. A single $A$ covers that cutoff and the overhead for all inputs. No monotonicity is used.

Since $`2^{p(n)}\le2(n+2)`$, this gives polynomial print length and writing time. The reduction prints only the succinct description. The winning level has the computed language bit on every input, including cases in which the supplied triangle votes against that bit. Thus the map is uniform, many-one and always lands inside the promise.

## 3. Upper coincidence for total languages

The [class argument](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/questions.md#when-the-higher-level-is-reached) starts from $`T_{j-1}\subseteq H\subseteq T_j`$. For the second inclusion, one fixed NP language can recognize tagged ordinary queries and circuit queries. This proves sufficiency of ordinary equality.

For necessity use a single total problem $`U_j`$ containing $j$ explicit existential circuits and a $`2^j`$-bit decision table, rejecting malformed prints. This is complete for $`T_j`$ under polynomial many-one maps. Compile each predicate, compute the table, add dummy no records and pad the records to a common gate count with unused gates. In the pinned layout, a connected output cone of $s$ binary gates contains at most $s+1$ distinct input names, since at most $2s$ edges connect all vertices. Direct outputs also fit. Renaming preserves equality of wires within each question. After padding to $s$ gates and $s+1$ input bits, the $`2s+3`$ sites per record include two constants. The resulting unpadded package length is

```math
 s+1+2^j+j\big(2s+3+s(4+2u_s)+u_s\big),\qquad
 u_s=\lceil\log_2(2s+3)\rceil .
```

Assume $`H=T_j`$ and fix its hybrid machine for this one complete problem. On the short branch issue no query. Package its entire short batch and its table as another instance of $`U_j`$, with no extra length padding. For current input length $m$ the new length is $`O_j(p(m)^{b-1}\log(p(m)+1))`$, below $m/2$ eventually. The package preserves the **decision**, even when decoding used the whole current input. Long raw variable names are read in preprocessing, then consistently replaced. A bound only on witness length would not justify this shortening.

Iterate on a single smaller instance. If a long branch is selected, issue that one batch of at most $j-1$ ordinary questions and finish. At bounded size use a fixed finite computation. Strict shortening above the cutoff gives at most $m+1$ visits with one polynomial upper bound per visit. No advice, guessed history or second batch is needed. Thus $`U_j\in T_{j-1}`$, proving necessity. For $j=1$ the ordinary branch has no queries, so the argument includes this endpoint.

## Earlier work and verification limits

These comparisons are for attribution. The proof above includes the specific identities and translations it uses.

* [Friedl, Ivanyos, Santha and Verhoeven, v1, Theorem 2](https://arxiv.org/pdf/quant-ph/0505185v1#page=6) give the oriented boundary identity in general dimension. [Kontogiannis et al., v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) relate endpoint signs to zeros inside fully coloured triangles in a different construction. The vote gap and the cost of the supplied address need separate arguments here.
* The longest-changing-chain method is classical. See [Beigel, 1991](https://www.sciencedirect.com/science/article/pii/0304397591901604) and the single-oracle example in [Beigel and Chang, immediately before Lemma 12](https://cis.temple.edu/~beigel/papers/bc-cqueries-journal.pdf#page=7). The fixed number of predicates is what permits a constant-size answer table and a linear gate bound in the individual predicate size. The two-oracle lemma itself is unnecessary.
* The [pinned comparison](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/comparison.md) credits earlier internal reports for the placement, branch choice and related classification. I checked the cited placement and the exact-multiplicity argument. I give no verdict on other slack laws, printed-bit question caps, a removal of the address, or lower-level coincidence.

I searched program records for signed grids, supplied triangles, deficits and parallel queries, and the cumulative and DOI collections for parallel NP, mind changes and bounded question length. The local graph and DOI vectors carried staleness warnings. The academic snapshot used S2AG CS v2 of 2026-11-10, citing years from 2020, abstracts from 2018, arXiv 316 with changes through 2026-12-25, and Crossref to arXiv from 2026-07. I checked both citation directions for the [Beigel article](https://doi.org/10.1016/0304-3975%2891%2990160-4), the [conference](https://doi.org/10.1109/ISTCS.1997.595168) and [journal](https://doi.org/10.1006/inco.2000.2918) identifiers of Commutative Queries, [Buss and Hay](https://doi.org/10.1016/0890-5401%2891%2990075-D), [Wagner](https://doi.org/10.1137/0219058), the two geometry preprints and their [Sperner journal](https://doi.org/10.1007/s00224-008-9121-2) and [endpoint preprint](https://doi.org/10.48550/arXiv.2609.23879) identifiers. Several reference lists were empty and the Beigel–Chang journal identifier lacked an S2AG match. Other editions and citing results remain incompletely reconciled. Priority is open.

### Replay from the repository root

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-grid-budgets
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions
pin=df35a69cc019fb2419b18b548ba5caa7be1fcd77
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
unset PYTHONOPTIMIZE
check_lean_file --version
for f in Routing Walks Selectors
do
  git show "$pin:$parent/$f.lean" | check_lean_file --stdin
done
for f in pack intervals lengths
do
  git show "$pin:$parent/$f.py" | python3 -B -Werror -
done
test "$(git rev-parse "$pin:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md")" = \
     "$(git rev-parse "e516bde31158f815c9eabb21a07f730138772f69:programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md")"
for f in Axis Levels Bands
do
  check_lean_file "$here/$f.lean"
done
python3 -B -Werror "$here/stripe.py"
```

The three pinned Lean files checked deterministic descent, forward crossings and cancellation, level growth and selector representatives. The additional [axis](Axis.lean), [level](Levels.lean) and [band](Bands.lean) proofs cover the steps specified above. Lean 4.19.0 reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The full gate compiler, dyadic partition, geometric realization of the histogram, complexity bounds and machine translations remain hand proofs.

The pinned finite checks reproduced 2,660 packages, 500 root budgets, 2,122 answer and table pairs, 18,042 intervals and masks, 15,784 repeated edge types, 10,000 selector tests and 216 grids. Omitted products contained 30,476 full faces, and kept products overlapped on 11,672. The length test reproduced 720 gate-budget samples and 74 ordinary and 58 short guard successes among 540 finite guard trials. Both guards can fail on small inputs, which the fixed initial computation covers.

[Independent print check](stripe.py) writes and parses every index, table and address for synthetic predicates with specified truth tables. It checks every height with integer bit masks, skipping provably blank columns. Only a change of high horizontal bits, a side override or a bottom exception can produce distinct neighbouring columns. The comparison checks exact locations, orientations and signs. Across 602 boards it matched all 560,474 full faces, with 82 losing supplied votes. These boards include empty levels and arbitrary accepted-word counts through two-bit witnesses for two levels. The script checked 12 additional prints straddling index-width changes with unused gates. It checked 378 separate padding inequalities at one fixed exponent with slack alternating between $`p(N)^b`$ and $`\lfloor p(N)^b/4\rfloor`$. The small boards check geometry and the spacing estimate separately from the asymptotic padding requirement. No oracle answers are computed by the tests.

**Next decision.** Retain the three scoped implications for the supplied-face model. An address-free version would need to replace both the level-zero guarantee and the lost coordinate charge before reusing this proof.
