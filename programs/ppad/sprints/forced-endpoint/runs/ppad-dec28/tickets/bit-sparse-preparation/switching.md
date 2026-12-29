# Changing selectors while preserving specified digits

**Intermediate lemma for lift.** In the [aggregate-use experiment](../bit-aggregate-uses/budget.md#3-what-remains-true-for-two-selections) at `511efbe4a1e339acc39bbea516fdce6ac18ecaee`, a selector copies an earlier gate whose index is written in binary. Allow a different short list of specified columns at each selector. Allow the common restriction and all prepared print bits to depend on the contents of **all** these columns together, in both directions. This note gives sufficient hypotheses to recover the gate and block estimates of that experiment.

Fixing one pattern in advance could prevent selecting half the earlier gates even if only one digit per selector is specified. Instead, start at a complete random choice, count costs there, and change one or two entries without changing any specified digit. Two facts matter. Almost every gate receives appreciable total proposal weight. Also, summing the tests at changed assignments has exactly the original uniform measure for each choice of the selectors to be changed.

## 1. Proposal weights

Put $`s=2^k`$, $K=sk$. Use one or two disjoint selector families. In one family let $z$ be a uniform injection of $`T=\Theta(s)`$ selectors into a fixed set $H$ of $`n=\Theta(s)`$ earlier gates with distinct $k$-bit indices. Sample the other injection independently if present, allowing overlaps in images. In what follows include both injections in the state $z$ and work in just one family. All parameters other than sizes are fixed before taking limits.

For constants $`0\lt\eta\lt1`$, $`\alpha=\eta/16`$, specify at most $`\alpha k/2`$ columns of each selector. Write $`C_i(g)`$ for the cell of $g$ in the partition of $H$ by these columns of selector $i$. With $`b_*=s^{1-\alpha}`$, define

```math
p_i(g)=\frac{{\bf1}\{z_i\in C_i(g),\ |C_i(g)|\ge b_*\}}{|C_i(g)|},
\qquad W(g)=\sum_i p_i(g).
```

For a fixed $i$, propose $g$ with these weights. If the occupied cell is too small, stay put. Reject any proposal already in the family's original image. For a fixed ordered pair of distinct selectors propose independently and reject the entire change if either proposal fails these tests or the two gates coincide. Rejection always leaves the state unchanged. In particular there is **no rescaling by the available cell size** after excluding occupied gates.

Every accepted transition has the same probability as its reverse. The cells are identical in the reverse move and all released gates are distinct and vacant. The resulting matrices including the diagonal are symmetric and stochastic, preserving uniform measure. For a statistic of the new state $y$ and the fixed index or pair $I$ this means

```math
\mathbb E_z\sum_y P_I(z,y)f_I(y)=\mathbb E_y f_I(y). \qquad (1)
```

Both injections' specified patterns stay fixed throughout each transition. We can sum (1) over any **fixed** set of allowed indices or pairs. We use this for nonnegative upper bounds on successful proposals. Which successes we count on the left may depend arbitrarily on $z$. The upper bound $`f_I`$ must only require $I$ and $y$.

### Enough proposals to unselected gates

For each selector, small cells cover at most $`2^{\alpha k/2}b_*=o(s)`$ gates. By double counting, all but $o(s)$ gates belong to large cells for at least $T/2$ selectors. For such a gate let $`\mu=\mathbb E W(g)`$. Then

```math
\frac{T}{2n}\le\mu\le\frac{T}{n},\qquad
\mathrm{Var} W(g)\le \frac{\mu}{b_*}+\frac{\mu^2}{n-1}.
```

Each large cell contributes expectation $1/n$ and $`p_i^2\le p_i/b_*`$. For different selectors, summing the product of two nonnegative functions of their entries over distinct ordered values gives at most the sum over all pairs. Division by $n(n-1)$ gives at most $n/(n-1)$ times the product of their marginal means. This proves the variance bound with no common-mask hypothesis. Chebyshev gives a constant $`c\gt0`$ for which the expected number of gates with $`W(g)\lt c`$ is $o(s)$. The estimate holds before filtering for vacancy. We only need it on unselected gates and never condition the injection on particular defects.

Forbid each selector itself and $`O(k^2)`$ fixed partners per selector. For distinct unselected $g,h$, restrict their selector lists in any way that leaves weight at least $c/2$ each. The total allowed ordered weight for the pair is at least

```math
\frac c2\left(\frac c2-O(k^2)/b_*\right)\ge c^2/8. \qquad (2)
```

Indeed the forbidden second choices cost at most $`O(k^2)/b_*`$ for each first choice. The remaining proposals are accepted.

## 2. Costs at the original state

Here are the hypotheses about reads and candidates used in this lemma. They are the completed version of [the packing test](../bit-packed-names/packing.md#2-observations-on-a-completed-injection) at `56ba090e8f2df4f3cb0372718aa3bc0c2ac61364` and [the two-child test](../bit-two-child-charge/bypass.md) at `c8b5402f3116b5c216dd0666f8b8ca274366ee53`. We state them explicitly to separate this sampling argument from the rectangle argument.

* The observed map $R$ and opposite map $J$ have $m=O(s)$ records each, two $w=k+O(1)$ bit names and four truth entries per record, $`w\ge k`$. For each specified pattern fix one restriction, small set $Q$ of indices, usable records and pool $`\mathcal P`$ of ordinary argument positions in $H$. Pool positions have three literal occurrences, all in different records in usable concentrated names. A record sees at most $`D_0`$ source arguments from this pool, with $`D_0`$ fixed. In particular a gate has at most $6k$ pool occurrences. These facts are unchanged under a transition. In evaluating possible readers, a concentrated name is allowed anywhere in $Q$. All other names are fixed at completion except for controls, with at most two possibilities per name. Every weak name in a usable record is fixed at completion. Every usable nonweak name is concentrated. A full record has no weak names, a mixed one has just one.
* Let $`F_z`$ list all weak reads in usable $J$ parents, with multiplicity. Let $`B_z`$ contain $Q$ and all legal possibilities of nonconcentrated $J$ fields **other than** the fields listed in $`F_z`$. Take $`\mathcal P_*(z)`$ to consist of positions of $`\mathcal P`$ whose gates are unselected in this family and whose $R$ occurrences all avoid $`B_z`$. A remaining $R$ occurrence is paid if its coordinate is in $`F_z`$, unpaid otherwise. Unpaid coordinates have no possible reader at $z$.
* At a usable $J$ parent with one or two weak names, require the children named by **all** its weak fields to be distinct, uniquely read in $`F_z`$, outside $`B_z`$ and usable. For an ordinary block require full children. For an extended block require two children, one full and one mixed, with the mixed weak name pointing to a usable full record of $J$. Count only the parent and children in the block. The additional full record is kept separately and may be shared. These blocks are disjoint in their counted records.
* At a completed state, count small positions of selected gates in the larger pool $`\mathcal P`$, including every position with an unread occurrence. Require uniformly $o(K)$ small positions in total. Use completed blocks defined by the same types and unique possible reads outside $Q$ among all fields. For each fixed $`\nu\gt0`$ assume uniformly $o(s)$ selected gate and completed block incidences with at least $`\nu k`$ **distinct repeated** pool positions from one argument in that block. Also assume $o(s)$ ordered triples of two different selected gates and a completed block containing at least $`\nu k`$ distinct pool positions from one argument of each. For this last assertion, the gate pairs have bounded degree by the $6k$ and $`3D_0`$ bounds. A forbidden linear number would give linearly many disjoint pairs and a linear matching per pair. The estimates are needed for each block type separately.

For a gate $g$ in $H$ let $`b_g`$ be its maximum number of unpaid occurrences of $`\mathcal P_*(z)`$ at a single $R$ coordinate. Use zero for an empty maximum. For positive maxima fix a maximizing coordinate $`x_g`$. Let $`d_g`$ count its other unpaid occurrences. Call the gate active if $`b_g\ge\epsilon k`$ for fixed $`\epsilon\gt0`$. Let $`A_C,I_C`$ count occurrences of active and inactive candidates in a block $C$, using $`\mathcal P_*(z)`$. Put $`e_C=(A_C-2k)_+`$. Write $`L_0`$ for the number of inactive gates in $H$, even those with no candidates.

## 3. Which reads can change

Assume each copied selector argument occurs directly at most $`C_1 k`$ times over both lists. Its only varying source positions are these argument digits. All indirect slots depend only on the specified pattern or are fixed for the change. Assume for each selector $i$ a set of at least $`\eta k`$ marked digits, each occurring directly in $J$ at most once. A name of $J$ with over half these marks is dominant for $i$. There is at most one. Require it to contain no control. Forbid partners touching a common $J$ name by direct occurrences of the varying arguments. This costs only $`O(C_1kw)=O(k^2)`$ partners per selector, including itself.

Fix the base state. A nondominant name of $J$ touching $i$ directly misses at least $`\eta k/2`$ distinct marked digits, so it has at most $`2^{k-\eta k/2+1}`$ possible legal values while $i$ changes and controls vary. This holds for signed and repeated copies, since indirect bits are fixed, and for allowed pairs since the partner cannot change the same name. Concentrated reads can always be covered by $Q$. Write $`D_i`$ for the union of these nondominant ranges over touched nonconcentrated names, with size at most $`2 C_1 k s^{1-\eta/2}`$. A dominant name outside the concentrated class supplies at most one new read $`r_i(g)`$ when $i$ is set to $g$. Use an absent value if no such legal read exists. For compatible proposals this is determined by the base state and $g$ alone, even in a pair.

For this $i$, exclude from a single gate test any gate having a candidate $R$ occurrence in $`D_i`$. Exclude from a block test any block with a child in $`D_i`$ or any direct occurrence of the changing argument in its counted records. For pairs apply both selectors' block exclusions. Per selector either exclusion affects at most

```math
D_* = O(k^2 s^{1-\eta/2})
```

objects. For gates multiply by the slots in a record. For blocks use disjointness and the total direct use bound. The mixed child's weak input is fixed in a surviving block. The outside full record may have many users or change its own names. Its usable full status and concentration suffice at completion.

For a surviving gate test only $`r_i(g)`$ can newly read any of its unpaid coordinates. For a surviving block test the defining weak reads are unchanged. All other possible readers still miss the children except possibly the one or two dominant reads. Thus if these miss too, the block is a completed block at the new state. This statement uses actual possible readers there. It would be unjustified to demand that all the base candidates remain in $`\mathcal P_*(y)`$. They need only be in $`\mathcal P`$.

When proposing at most constantly many single tests per object, the total excluded weight at a state is bounded by $`O(TD_*/b_*)=o(s)`$. For constantly many ordered gate pairs per block the corresponding bound is $`O(T^2D_*/b_*^2)=o(s)`$, taking the union of the exclusions of both selectors. Both bounds follow from $`2\alpha\lt\eta/2`$. A single test valued at $O(k)$ therefore loses only $o(K)$ in aggregate. These estimates need no probabilistic independence between the charged objects and the exclusions.

## 4. Consequences

### Unpaid coordinates

For each unselected $g$ with $`W(g)\ge c`$, propose $`i\mapsto g`$ for every $i$ with the weights in Section 1. In a surviving test the new read leaves at least $`d_g`$ occurrences unread, hence at least $`d_g/3`$ distinct small positions at the new selected gate. Bound successes using (1) with $`f_i(y)`$ the number of small positions of the gate at selector $i$ in $y$. Summing over $i$ gives $o(K)$. The losses for excluded tests and for low weight gates are $o(K)$ by Sections 1 and 3 and the $6k$ bound. Selected gates at the base have no candidates. Therefore

```math
\mathbb E\sum_{g\in H}d_g=o(K). \qquad (3)
```

If an active gate's own extra read misses $`x_g`$, a surviving test leaves at least $`\epsilon k`$ **distinct** positions small, by distinct records for each position. The same calculation gives expected total weight $o(s)$ of such misses, including an allowance for the exclusions. Outside an expected $o(s)$ active gates, the selectors with $`r_i(g)=x_g`$ thus have weight at least $c/2$. For these selectors the extra read is spent outside $`F_z`$. The conclusion is about single choices, so a second selector cannot explain the success by supplying this read instead.

### Active occurrences in blocks

Use either block type. Consider incidences of an active gate and a block with at least $`\nu k`$ distinct repeated positions from one argument, at fixed $`\nu\gt0`$. Only a bounded number can come from one gate or one block. Ignore an expected $o(s)$ incidences by the own-read conclusion. Each remaining incidence has proposal weight at least $c/2$ from selectors spending their extra read outside $`F_z`$. Apart from the exclusions of Section 3 the block persists and the selected gate exhibits the repetition. Use (1) with $`f_i(y)`$ counting completed blocks in which the selected gate at $i$ has these repetitions. The sum over $i$ is uniformly $o(s)$. Thus there were only an expected $o(s)$ such incidences. Below the threshold there are at most $`3D_0`$ arguments per block and two excess copies per repeated position. Letting $`\nu`$ tend to zero gives expected $o(K)$ repetitions beyond first occurrences.

For fixed $`\xi\gt0`$ consider blocks with at least $`(2+\xi)k`$ distinct active positions. Some two different active gates contribute linearly many distinct positions each, in one argument per gate. Indeed the largest argument has a linear contribution and removing its whole gate costs at most $2k$ distinct positions. Use $`3D_0`$ again to fix a common positive threshold $`\nu k`$. Propose one such ordered pair per block, ignoring the expected $o(s)$ blocks lost at exceptional gates. Both selectors have weight at least $c/2$ for their own reads. By (2) and Section 3 there is at least constant weight per proposed block up to total excluded weight $o(s)$. Both reads miss every paid child, even if they coincide.

For each ordered allowed pair $i,j$ use (1) with $`f_{ij}(y)`$ counting completed blocks with the two linear sets for the selected gates at $i,j$. At a given $y$ the injection determines the indices from the gate pair. The sum of these counts is uniformly $o(s)$ by the completed hypothesis. At the base, different successful blocks for the same change are still distinct at completion. Thus the expected number reaching the threshold is $o(s)$. This argument sums over fixed pairs, without multiplying by the number of possible predecessors of $y$. Each block costs $O(k)$ slots. Letting $`\xi`$ tend to zero and adding back the repetition bound proves, for each type,

```math
\mathbb E\sum_C e_C=o(K). \qquad (4)
```

### Inactive occurrences in high ordinary blocks

Call an ordinary block high if $`A_C\ge\epsilon k`$. For an unselected inactive $g$, allow one exceptional ordinary block if the weight of selectors with $`r_i(g)`$ among its children is **strictly greater** than $W(g)/2$. Children are disjoint, so there is at most one. Each other block admits weight at least $W(g)/2$ missing its children. A tie causes no problem.

Suppose a high block contains at least $`\xi k`$ inactive occurrences outside their gates' exceptions. Choose an inactive gate contributing a linear number of these positions and an active one contributing a linear number of active positions, in one argument each. The constants can depend on $`\xi,\epsilon,D_0`$, since the copy multiplicity is at most three. Low weight or failed own-read guarantees lose only an expected $o(s)$ blocks. Now use the avoiding selectors for the inactive gate and the own-read selectors for the active gate. The same pair calculation proves that only an expected $o(s)$ blocks meet this threshold. Letting $`\xi`$ tend to zero gives $o(K)$ expected unprotected mass on high blocks.

At most $`L_0`$ high blocks can receive the remaining protected occurrences. Each has at most $4w$ candidate slots and $`2w+e_C-A_C\ge0`$. Hence

```math
\mathbb E\sum_{C\ {\rm high}} I_C
\le 2w\,\mathbb E L_0+
\mathbb E\sum_{C\ {\rm high}}(2w+e_C-A_C)+o(K). \qquad (5)
```

Equations (3) through (5) use the original completed state for all charges. They allow the restrictions to vary with the specified pattern provided the completed estimates hold uniformly and the restrictions are fixed within each pattern.

## 5. Author checks

Under Lean 4.19.0 [Switch.lean](Switch.lean) clears the finite denominators in (1) assuming symmetry and equal row sums, checks the weight inequality for compatible lists in (2) and verifies the strict majority argument. From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-preparation/Switch.lean`. The five reported results use only `propext` and `Quot.sound`.

Run `python3 -B switch_check.py` here. [The finite test](switch_check.py) enumerates six cases on seven gates with three selectors, including unequal cell sizes, different masks, rejections and zero proposal weights. Across 1,260 states it checks 35,076 weighted transitions including holding entries, 23,736 accepted changes, symmetry, incoming weights, preservation of all specified digits and the variance bound. The all-even choice with parity specified at all three selectors cannot reach four of the seven gates.

The symmetry proof for the particular kernel, variance, asymptotic averaging and the read and block implications are handwritten. This lemma assumes the completed observation tests. It gives no conclusion about a separator allowed to compute arbitrary functions of the source.
