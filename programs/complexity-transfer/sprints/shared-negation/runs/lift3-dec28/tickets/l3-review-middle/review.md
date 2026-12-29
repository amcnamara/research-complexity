# Independent check of the middle weights and the full decision

**All four upper bounds are confirmed.** The decisive point is that a table on a higher weight need only exclude false individual flags. A complete row at an injective label then gives a single genuine solution. On the true weight, positive gates preserve a genuine contribution even at a colliding label.

I checked the seven files of `l3-joined-weights` at `adc74c64a55af2b82e0eced3c945867b1d66b938`. There was no parent result file at this pin. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`m=M+2g`$ and $`D=1+\lfloor P/g\rfloor`$. In the table put $`E(z)=2^{37g+O(\sqrt{\log_2 z})}`$, allowing different absolute constants. All bounds hold uniformly for all sufficiently large orders and all integers $`16\le g\le\ell`$.

| Assigned assertion | Verdict | Total physical gates |
|---|---|---|
| [Positive decision](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md) | Confirmed | $`M^5 E(M)`$ |
| [Full decision](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/transfer.md) | Confirmed | $`P^7 E(P)/g^2+O(P^3)`$ |
| [Positive decision with shared counts](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-table-per-live-residue) | Confirmed | $`M^4 E(M)`$ |
| [Full decision with joint repetitions](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-amplification-after-composition) | Confirmed | $`P^5 E(P)/g^2+O(P^3)`$ |

The first and third circuits use only binary AND and OR. They see just a mask $T$ of the ordinary columns of **any** binary $`m\times 2M`$ matrix $B$ with fixed marked column $t$. They decide both signs of $`t\in\mathrm{span}(B_T)`$ on

```math
 M\le |T|\lt M+g,\qquad 0\le |T|-\mathrm{rank}(B_T)\le 7g.
```

Thus the further restriction to nullity at least $g$ and [the three global conditions](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) is included. Neither a lower nullity bound nor a distance or subset rank assumption is needed.

The two full decisions each use at most $`\lceil\log_2 D\rceil`$ unary NOT gates. They work on both complete Lift2 closures, without any other inputs. All four constructions are deterministic nonuniform, exact on promise with unrestricted answers elsewhere. Each physical gate, including shared producers and input complements, is counted once. Inputs, constants, wires, fan-out and depth are free.

## What must be true of the stored flags

Follow the [prefix construction](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md#the-true-sets-for-the-analysis). Set $`n=2M`$, $`A=M+g-1`$, $`u=\lceil\log_2(n+2)\rceil`$ and

```math
 r=\lceil\sqrt{20u}\rceil,\quad b=7g+r,\quad d=b+6,\quad
 q=g+b+d+6,\quad p=16u+1.
```

A trial fixes a projection $`C`$ to $A$ rows, $p$ auxiliary lists $`E_j`$ of $d$ columns of height $A$, and $p$ linear labels $`H_l`$ from $`n+d`$ bits to $q$ bits. Put $`F=CB`$. Give names to zero, $`Ct`$, the $`F_i`$ and all auxiliary columns. All names are available at each list. Write $`[w]`$ for the first $w$ rows.

Fix an anchor weight $`M\le a\le A`$. At prefix $i$ of the input the positive guard for $`0\le w\le a`$ asks for at least $w$ enabled positions in the prefix and at least $`a-w`$ beyond it. If the prefix has $s$ enabled positions then a live count has $`w\le s\lt w+g`$. At total weight $a$ only $`w=s`$ is live. At smaller weights no count is live.

For each live pair, list $j$ and name $R$, consider all vectors $`(x,z)`$ supported on the actual enabled prefix in the real coordinates, with arbitrary $d$ auxiliary coordinates, satisfying

```math
       (Fx+E_j z)_{[w]}=R_{[w]} .
```

Their exact table for a label map has one row per label, a presence bit, and two flags per coordinate for the values occurring among vectors with that label. There can be more than one vector per row. The circuit maintains the following two implications whenever the trial conditions proved below hold.

1. At every promised weight the stored bits are bounded above, bit by bit, by the exact table. Dead counts give zero.
2. At weight $a$ every true bit is stored.

Call a row complete if present with at least one sign at every position. All tests on rows require completeness. If a label map is injective on the homogeneous kernel of the displayed map, then any two points in any one fibre with the same label coincide by subtraction. By the first implication a complete stored row at such a label describes a unique actual vector. We never infer this for an arbitrary label.

At prefix zero initialize the live count zero with $`x=0`$ and all $`2^d`$ auxiliary values. Guard each destination and OR the skip and include contributions. A skip copies the old count $w$, regardless of whether position $i$ was enabled. This is safe because it uses only earlier real positions. Inclusion requires the raw permission and $`w\ge1`$, using old count $`w-1`$. A dead source cannot supply a complete row. At the exact weight, skipping a disabled position and including an enabled one always have the required live predecessor.

### An inclusion at one old list

Fix destination list $j$, name $R$, old list $k$ and old label map $`H_l`$. Try both new real values $`\lambda`$ and every new auxiliary vector $c$. The old real coordinates must solve the first $`w-1`$ equations at right side

```math
                       R+\lambda F_i+E_j c
```

with old auxiliary vector zero. Sum the corresponding old tables, starting with the name $R$ even when it denotes zero. Include each additional term with coefficient one. A pair of complete rows contributes to the sum of its labels by linearity. For each coordinate and desired value, OR the two sign products giving that sum over the binary field, requiring both complete presences. This is a chain of binary table additions.

An independent way to audit the chain is to follow **one coordinate at a time**. Each asserted flag at a sum has two witnessing input flags at that coordinate. Add their actual witnesses. The resulting vector witnesses just the requested flag, with the correct total label and right side. This proves the upper bound for arbitrarily long partial sums, including unnamed sums and repeated terms, even without injectivity. Presence follows by the same addition. In the other direction, whenever the old list maps onto the first $`w-1`$ rows, any desired total is a sum of preimages of the named terms. Choose the extra preimages freely and use the first term to absorb their difference from the desired total. On the exact layer each partial vector therefore contributes all its signs and presence, even through collisions.

Now require every old auxiliary zero sign. Replace the auxiliary vector by $c$ and write $`\lambda`$ at the previously unused position $i$. Check equation $w$ and route to each new label table. At a good old label the complete row describes one actual point, so the first $`w-1`$ equations follow from the displayed sum and the last one from the check. Linear forms can be evaluated on both signs using the same binary sign rule as for addition. Compare labels by conjunctions of the requested signs. All sent bits are gated by the source completeness test, even for constant forms.

For each individual destination bit, take the strict majority over old maps **within each old list**, then OR over those lists. At each list, if a strict majority of maps are injective on its kernel, a false destination bit cannot win. A different majority may work for another list. For the reverse implication at the exact weight, choose one onto old list. Given a destination vector, erase its new coordinate and set the old auxiliary coordinates to zero. Its residual vector solves the displayed sum. The preceding decomposition delivers this point at every old map. All tests and routing are positive in the signs, so extra flags cannot suppress the desired contribution. Thus completeness holds even before discarding the votes of colliding maps. [Transition.lean](Transition.lean) checks this distinction for a general chain and one outgoing bit, building on the [pinned row lemmas](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/Rows.lean).

At the end only count $a$ can be live. For one fixed list and name $`Ct`$, check complete rows for zero auxiliary coordinates and **all original equations** $`Bx=t`$. OR within each map, take a majority over maps, then OR over anchors. A good map cannot accept a negative at any live anchor. Every positive survives its own anchor. The last check needs no invertibility of $C$ and also works for a zero target, duplicate columns and nullity zero.

### One trial on one fixed mask

Sample all trial matrices with independent fair entries. For each relevant prefix the original rank is at least $`s-7g`$ because prefix dependences extend by zeros. Restricting the first $w$ rows of $C$ to a basis of this span gives a uniform rectangle. The probability that the projected rank is below $`w-b`$ is at most $`4\cdot 2^{-r^2}`$. To check this, write the smaller dimension as $h$ and the larger as $k$ and transpose if necessary. The smaller one is at least $`w-7g`$. A loss of at least $r$ needs an $r$-space in the left kernel. For $`r\le h`$ there are at most $`4\cdot2^{r(h-r)}`$ choices by counting ordered bases, since $`\prod_{i=1}^r(1-2^{-i})\ge1/4`$ by separating the first factor and using the sum bound on the rest. Each space is killed with probability $`2^{-kr}`$. Larger loss than the smaller dimension is impossible.

Given the rank estimate, at most $b$ dimensions remain in the quotient. A fixed list fails to fill it with probability at most $`2^{b-d}=1/64`$ by testing nonzero functionals. Failure of every list costs at most $`2^{-6p}`$. Even for a list that fails to fill it, the homogeneous kernel dimension is at most $`s+d-w+b\le q-7`$. For fixed preceding matrices a random label misses injectivity with probability at most $`2^{-7}`$ by testing nonzero kernel vectors. Failure of a good majority costs at most $`2^p(2^{-6})^{p/2}=2^{-2p}`$ per list.

There are at most $`2^{2u}`$ pairs of prefix and count over all anchors. The union bound is

```math
 2^{2u}\big(4\cdot2^{-20u}+2^{-6p}+p\,2^{-2p}\big)\lt 2^{-g}
```

eventually, uniformly since $`g\le u`$. No union over the right sides or the histories entering a state is needed. In particular this is below $`1/16`$. For $`2n+1`$ independent trials the chance of a wrong majority on one promised mask is at most $`2^{-(2n+1)}`$ by a union over subsets of the trials. A union over at most $`2^n`$ masks fixes a deterministic circuit for each matrix and target. All choices are fixed before the input.

## Packing the live counts and paying for the gates

Two live counts at prefix $i$ differ by at most $`g-1`$. For each anchor use one collection per residue modulo $g$ and prefix. Let $`G_{i,w}`$ be the two-threshold guard. For drop $`\delta=0`$ on a skip and $`\delta=1`$ on an inclusion, enable the transition into residue $`\rho`$ by

```math
 \bigvee_{\substack{\delta\le w\le a\\ w\bmod g=\rho}}
                 (G_{i,w}\land G_{i-1,w-\delta}).
```

An inclusion also requires the permission. With an enabled transition the unique live destination and source have the required counts. For each coefficient of the newly tested row, including the named right side, use two ORs of live guards at that residue, separated by the fixed coefficient value. They select the true signs whenever needed. A skip ignores the row. Gate every outgoing bit, including presence. At the last prefix the only possible live count is the anchor. All other data are indexed by the prefix position and fixed names. Therefore packing commutes with every update on the weight interval, even for bad random choices. [Slots.lean](Slots.lean) proves the equality for arbitrary updates given uniqueness, which is checked by [Residues.lean](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/Residues.lean).

Here is my count, allowing any fixed polynomial in $u$ as a multiplier.

* There are $`O(M)`$ names because $`pd=O(u^2)`$. Per name and state try list pairs, maps, the two real signs and $`2^d`$ auxiliary choices. For each choice, addition uses at most $`d+1`$ stages with $`2^{2q}`$ label pairs each. Each pair enters a single fixed sum label and costs $`O(M)`$ gates for its flags. Binary OR trees cost at most the number of terms.
* For routing, charge all $`2^q`$ old rows against all $`2^q`$ new labels in each new map. Each comparison, equation check and redistribution costs $`O((q+1)M)`$ gates per pair, including the two-sign products with selected coefficients. There is no third independent label loop. Threshold tables on $p$ votes use $`O(p^2)`$ gates per bit. This gives $`M u^{O(1)}2^{d+2q}`$ gates per name and state.
* Unpacked, there are $`O(gM^2)`$ states. Packed, there are $`O(g^2 M)`$. Shared positive count thresholds cost $`O(M^2)`$. For each anchor and prefix, row selection across **all** residues costs $`O(M^2)`$, as each count-name pair enters only one residue and value. The two transition guards cost $`O(M)`$ there. Initialization fits the table charges. Final equation checks cost $`O(gp2^q M^2)`$ per trial.
* Since $`d+2q=37g+5r+30`$ and $`\log_2 u=O(\sqrt{\log_2 M})`$, one trial costs $`M^4 E(M)`$ unpacked and $`M^3 E(M)`$ packed. The linear repetition count and a quadratic positive threshold table give the two standalone positive bounds. A threshold table uses the old threshold OR the conjunction of the next bit with the preceding lower threshold, starting from constant boundaries.

## From the raw mask to one output

Use the [fixed labelled Lift2 host](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), with constants, split trees, matching, requests and first-core singleton charge fixed before circuit choices. In this section $n=P$. At a star $z$ of vertex $i$ take the [port column](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector) $`c_i e_*+\sum_{e\ni i} e_{e,z_e}`$ and target $`\tau=e_*`$. Write $A_0$ for this matrix and $R$ for its rank.

A coherent binary edge-address row sums to the target by cancellation and odd charge. Every superset still spans it. The functional with the common two-entry binary edge tables as coefficients and one on the target kills all permitted columns by local parity. It still does so on every subset and takes one on the target. Hence span on the whole cube suffices for the two closures.

### A single selector

For raw weight $x$, select index $`\lfloor x/g\rfloor`$ among $D$ leaves padded on the right to the next power of two. Use all raw thresholds from a quadratic table. At each depth OR the products of parent flags and their respective upper-half thresholds. With one live parent this gives the true branch bit. Complement it once and conjoin each of the two signs with each corresponding parent flag. Induction gives one live leaf, including at $`x=n`$ and a last singleton interval. A level of $u$ parents costs $`u+(u-1)+1+2u=4u`$ gates.

Use shared prefix ORs of these leaf flags to enable the first $`p_0=n-g\lfloor x/g\rfloor`$ of $n$ identity columns. This costs $`O(D+n)`$ and requires no further inversion. With the original permissions this gives a mask $S$ on $`A_*=\mathrm{diag}(A_0,I_n)`$ at target $`(\tau,0)`$. The answer is unchanged. Put $`y=|S|`$, $`r=\mathrm{rank}((A_*)_S)`$. Then

```math
 n\le y\lt n+g,\qquad n-g+1\le 2n-y\le n,\qquad
 d=y-r,\qquad e=R+n-r.
```

Here $d$ is the supported kernel dimension and $e$ the dimension of the full row space supported on the complement, by restricting rows to $S$. Both include the effect of the identity block. These ranks and dimensions are used only in the proof.

### The two grids

I checked the [original reduction](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) at its assigned scale by the following argument. Let $`q=0,g,\ldots,(D-1)g`$ now denote a guess. Set $`T_q=R+q+2g`$. Each test below first asks for span on $`2n`$ columns with enabled nullity at most $`6g`$. All appended random rows are independent uniform binary rows in a draw. On a fixed space of dimension $z$, $j$ such rows fail injectivity with probability at most $`2^{z-j}`$ and fail surjectivity with probability at most $`2^{j-z}`$. These follow by testing nonzero vectors and nonzero row combinations respectively.

**Guard.** Use a fixed matrix whose kernel equals the row space of $`A_*`$. On the complementary mask append $`j=T_q\le2n`$ random rows, asking for zero on the fixed equations and the first unit on the new rows. Make one amplified answer per such $j$. The guard for a guess is the complement of the OR over indices $`j\ge T_q`$, with an empty suffix passing.

* If $`e+g\le T_q`$, every such index should reject. At a fixed index failure of injectivity and a hit on the nonzero right side each cost probability at most $`2^{-g}`$. Otherwise the nullity is zero and rejection is required.
* If $`e\ge T_q+g`$, take the last grid point $`j\le e-g`$. Concretely add $`g\lfloor(e-g-T_q)/g\rfloor`$ to $`T_q`$. This stays on the grid because $`e\le R+n`$, and $`j\le2n`$. The gap lies in $`[g,2g)`$. Except with probability at most $`2^{-g}`$, surjectivity supplies a hit at that nullity. This one amplified answer must block the guard.

Dualize the whole positive computation of complementary answers and suffix ORs, swapping AND and OR and also all its internal constants. Feed $S$ directly. This implements the guards without any new NOT, even for arbitrary off-promise behavior of individual draws. The argument does not dualize the circuit producing $S$.

**Target.** At guess $q$ append $`l=\max(0,q-g)`$ random rows to $`A_*`$ with new right side zero. Use $S$. Return the OR of the ANDs of corresponding guards and amplified target answers.

* For feasibility take $`q=g\lfloor\max(0,n-r)/g\rfloor`$. Then $`e+g\le T_q`$ and $`q\le d\lt q+2g`$. Either $`l=0`$ or $`d\ge l+g`$. Except with probability at most $`2^{-g}`$, the appended map on the kernel is onto, so an original solution can be adjusted to zero on those rows. The remaining nullity is $`d-l\lt3g`$.
* For infeasibility every potentially passing guess has $`e\lt T_q+g`$. Thus $`d\lt q+4g`$ and $`d\lt l+5g`$. Infeasibility persists. The expected number of surviving kernel words is $`1+(2^d-1)2^{-l}`$, including zero. The probability of nullity above $`6g`$ is at most $`2^{1-g}`$ by Markov's inequality. This covers the entire indeterminate range of the guard.

[Grid.lean](Grid.lean) checks the padding arithmetic and the two-grid implication with no assumption on the other answers.

### A direct reduction to the exact dimensions

Since the positive proof works for arbitrary matrices, the following padding avoids needing the three global properties in this direction. For either type of test let the interval start be $`a=n`$ or $`a=n-g+1`$. Map the columns and target together by a fresh uniform linear map to $`a+3g`$ rows. For the current mask, the span of the enabled columns and target has dimension at most $`a+g`$. Its projection is injective except with probability at most $`2^{-2g}`$, preserving the answer and rank. In a separate summand add $`K=M-a-g`$ always enabled unit columns with zero target there. Add $g$ enabled zero columns and fill the remaining $`2M-2n-K-g`$ positions with disabled zeros.

The height is $`a+3g+K=m`$, and the enabled weight increases by $`M-a`$. The nullity increases by exactly $g$ on the injective event. Thus $`[0,6g]`$ goes into $`[g,7g]`$. Only constants and individual permissions enter the middle circuit. This independent route checks the full conclusion without needing a verdict on a regularization theorem for other parameters.

### Paying once for the repetitions

For each required answer of each index the outer error fraction is at most $`2\cdot2^{-g}+2^{-2g}\le 3\cdot2^{-g}`$. There are two ways to finish.

1. Use an exact positive circuit for each resulting middle instance. The unpacked price per call is $`s=M^5 E(M)`$.
2. Instead, conditional on the outer draw choose **one** packed trial, using fresh randomness. On a successful outer draw the current matrix and induced mask are fixed and meet the promise. The trial failure fraction is at most $`2^{-g}`$ on this mask. Thus the joint error is at most $`4\cdot2^{-g}`$. The price per joint call is $`s=M^3 E(M)`$. This retains the votes inside each transition and the final vote over label maps.

For either method one can fix $`4D+1`$ draws per index. Give each raw mask initial potential one. Multiply by $`2^{g-2}`$ for a bad draw at that mask, by one otherwise. Designate no bad event when the index has no required answer. On average the new total is at most twice the old total, so fix a draw meeting that bound at each step. After $`N=4D+1`$ steps the total is at most $`2^{n+N}`$. A mask bad on at least half the steps would alone exceed this because $`(g-4)N\gt2n`$. [Amplify.lean](Amplify.lean) proves the joint count and list conclusion using the [earlier averaging lemma](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-independent/Fixing.lean). A separate list may be fixed per index. The final circuit works on all masks simultaneously. The [parent's larger repetition count](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-amplification-after-composition) is also sufficient since $`2^N(9\cdot2^{-g})^{N/2}\le2^{-Ng/4}`$ for $`g\ge16`$, before union over words and indices.

Both grids together have at most $`2D`$ indices. Per index $`O(D)`$ trials and one $`O(D^2)`$ majority suffice. The shared suffix ORs and final output use $`O(D)`$ gates. With raw thresholds and the sole selector this totals

```math
 O(D^2(s+1)+D^3+P^2).
```

Since $`M=16P`$ and $`D=O(P/g)`$, these are the two full prices in the table. The saving of a power of $P$ from joint repetitions is additional to the one from count sharing.

For the original bound take $`g=\lfloor\ell/128\rfloor`$. Then $`7+37/128\lt8`$, so the literal eighth-power cap holds eventually. For the stronger bound and fixed $`a\gt5`$, take $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ fixed and $`37c\lt a-5`$. Both leading terms then fit the respective caps with room for the lower-order terms. The selector costs $`\ell-L+O_a(1)`$ NOTs. Consequently $`K_8(P)\le\ell-L+O(1)`$ and $`K_a(P)\le\ell-L+O_a(1)`$ at every sufficiently large order for each fixed $`a\gt5`$. The [matching lower comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) separately retains induced packing, fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree. None is used for either upper construction.

## Adverse controls and verification

My frozen test targeted hidden ranks, dependent columns, incorrect lower-weight guesses and the different repetition costs. I had already checked the independent-mask reduction, weight windows, projections, shared selectors and related claims. The published freeze records this exposure before the parent was opened.

[Independent checks](controls.py) give two useful failure cases.

* Give two old real columns the first two unit vectors. The three lists have a single auxiliary column $`k\in\{01,10,11\}`$. On right side zero the old points are $`(0,0),(k,1)`$. Label $j$ by $`x+jz`$. Exactly the diagonal pair $`j=k`$ merges these points. Require the old auxiliary value zero and add a row asking for real parity one, with both new values zero. The merged signs permit both that parity and destination label zero. At the destination one can take auxiliary column $`(01,1)`$ and a zero new real column, making this target impossible even with the auxiliary bit free. The false ballots form the three by three identity matrix. Voting at each list rejects. OR across lists before voting accepts.
* At width two and anchor two, enable the first three positions only. At prefix two the destination count two is live. At prefix one count zero is live in the same residue but count two is dead. A skip using just the destination residue could copy stale data. Testing both endpoints prevents this. The controls checked 123,616 guarded arcs including 6,992 wraps, plus 6,100 exact rank tail counts and 366,059 dimension guesses with 20,169 indeterminate guards.

Run `python3 -B verify.py` from this directory in the checkout with the adjacent math workspace. The [driver](verify.py) checks the pin against the published record, runs the controls, compiles the proof files and replays the pinned [toy circuit](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/toy.py). The latter checked 6,930 intermediate tables. On the largest failing mask its lower anchor has two false votes among five, consistent with the [stress example](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/stress.md#where-each-internal-check-matters). Small cases test the operations only.

Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed at trust zero with warnings fatal. The 28 axiom reports used subsets of `propext`, `Classical.choice` and `Quot.sound`. Eleven are from this review, thirteen from the parent and four from the earlier fixing and [selector files](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-independent/Wires.lean), all dependencies read at the designated revision. The linear interpretation of each step, sign-gate semantics, assembly of the induction, probabilistic estimates and gate prices are hand proofs. The formal lemmas check the indicated implications given their local premises.

## Attribution and limits

The [earlier boundary calculation](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/boundary.md) requires structure on a grouping. The [previous window review](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#recounting-the-shared-gates) accounts for a shared NOT per selector level. The [independent-mask conversion](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-independent/review.md) assumes positive decision bits and uses a different set of right sides. The [middle-mask report](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md) supplies the two grids. Count that transfer once. The change checked here is an actual positive implementation on bounded-nullity middle weights and its composition with these grids.

Kardeş [v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives a width-dependent polynomial exponent for general interval simulation and fixed savings in NOT gates. [SparseWindow](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.html) shares work through masks near an endpoint. Forbes and Guruswami [Lemma C.1](https://arxiv.org/pdf/1411.7455#page=39) gives uniformity after restricting a random matrix to independent columns ([conference record](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX-RANDOM.2015.800)). The present exponent uses the small homogeneous spaces at live prefix counts and does not assume a sparse endpoint.

After freezing I searched program and local records lexically and semantically for affine span tests, prefix solutions, shared negations and weight windows. The local index was marked stale. I checked both citation directions in the partial S2AG CS snapshot of 10 November 2026, arXiv metadata through 25 December, Crossref-to-arXiv from July and the Kardeş update of 26 December. Both preprint and DOI spellings were tried. The rank condenser conference DOI had no local match. Backward references and early citing work are incomplete. The preprint and conference editions were not compared line by line. Priority remains open.

The verdict concerns the four displayed prices and their upper consequences on the stated promises. It supplies no smaller-degree endpoint, lower-bound proof or class separation.
