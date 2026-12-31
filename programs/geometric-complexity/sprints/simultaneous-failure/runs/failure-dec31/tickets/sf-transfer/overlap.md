# Disjoint charges on complete mixed tests

**TRANSFER · [faces](../../../../../../OBLIGATIONS.md) · author result.** Can incomparable winning faces replace the [chain of tight prices](chain.md) if every positive rectangle can still pay in at most one block? At balanced sizes this rule allows only linearly many full prefix blocks. The proof permits all prices, changes of optimizer and translations satisfying the readings below. No order of exposure or common winning point is required.

## Claim

Use $`n=p+2m`$ bits with $p$ one-hot selector positions and two banks of $m$ bits. The full body $`C_n`$ has all singles and unordered pairs. As in [the chain test](chain.md#1-the-proposed-charge-on-physical-inequalities), $`R=C_n+Q`$, the two real lifts have $a,b$ physical inequalities, and the actual slack at a translated column is $T=H+S$. Here $H$ is the nonnegative gap from the correlation atom and $S$ is the nonnegative loss on its translation in $Q$. Fix the decomposition of each column across every row. Repeated points and different copies of an atom are allowed.

Each block $t$ has a target $`(X,Y)=(X_{a_t},Y_{b_t})`$, a parity $`e_t`$ and a prefix in each bank per label, stopping just before the corresponding target bit. Prefixes may change arbitrarily from block to block. All suffixes and both target bits remain free. Include at least one translated column per eligible atom and use only eligible translations for the local charge. The rows are prices, each with a mask $`u\in\{0,1\}^p`$. For every eligible word of label $j$, require the following raw reading after positive row scaling.

```math
 H_{t,u}=[X=u_j,\ Y=u_j\mathbin{\mathrm{xor}} e_t]. \qquad (9)
```

Off the eligible set allow **any** values coming from the price. In each block the masks realize every trace on a set $`J_t`$ of $`k_t`$ labels, with $`k_t\ge k`$ and $`2^{k-1}\gt2m`$. Having both parities available in a block also works if one parity gives this family. We can restrict to that parity for counting, provided all rows used for charging obey (9) with their own parity and the same target bits and prefixes.

**Exclusion.** In the full table, including all cross entries, no positive rectangle of $T$ meets two different own blocks at an entry of positive $H$ in each. An own block is the product of that block's price set with its own column set. This condition tests precisely whether support alone rules out a common dominated product on the specified cells. A positive rectangle of a finite matrix supports a sufficiently small positive constant product.

Then the number $B$ of blocks satisfies

```math
 Bk\le\sum_t k_t\le 6mn . \qquad (10)
```

If exclusion holds for **all** positive entries of the own blocks of $T$, the sum of signed local charges satisfying [the unit test (7)](chain.md#1-the-proposed-charge-on-physical-inequalities) obeys

```math
 \sum_t\langle W_t,T_t\rangle\le a+4pB\le a+24pmn/k . \qquad (11)
```

For $`p=m=k`$ the excess is at most $`24mn`$. Even counting the negative lift separately, this cannot force a cubic contradiction when $`a=o(n^3)`$. The result bounds a particular lower-bound certificate. The actual positive lift size $b$ is unrestricted.

## 1. Cross entries of actual prices

For the count, select one row per trace in each block. A row $v$ of block $s$ **hits** a row $u$ of block $t$ if the raw gap of $v$ is positive somewhere among the eligible atoms of $t$ with positive gap for $u$. If there are hits in both directions, take a witness atom in each block with any of its translations. These two columns and rows give four positive entries of $T$ because $`S\ge0`$. Exclusion therefore implies

```math
 v\text{ hits }u\quad\Longrightarrow\quad
 H_{t,u}=0\text{ on all eligible positives for }v\text{ in }s . \qquad (12)
```

We use only this implication. It allows the direction to depend on the two individual prices.

Group blocks by first target bit $X$ and parity $e$. For any row the function $H$ on binary words is a nonnegative polynomial of degree at most two. Its mixed difference on two bits is independent of all remaining bits, even on a different prefix. On its own two bits (9) gives the coefficient $`(-1)^e`$. In particular on *any* square of these bits the sum on the two corners of parity $e$ exceeds the sum on the other two by one.

**A second target cannot repeat within a group.** Suppose two blocks $t,s$ have the same second target. A fixed row of $s$ misses at most one selected row of $t$. Indeed at each label of $`J_t`$ choose a background in $t$ and consider the square. At least one parity-$e$ corner has positive gap for the fixed row. A missed trace must choose the other corner at every such label. Pick two rows of $s$ complementary on $`J_s`$. Since $`2^{k_t}\gt2`$, some selected row of $t$ is hit by both. By (12) it vanishes on both corners of parity $e$ on a square of $s$, contradicting its own coefficient. Thus there are at most $m$ blocks in the group.

## 2. At most two exceptional predecessors

Order this group by increasing second target index. For $t$ earlier than $s$, write $`Y=Y_{b_t}`$ and $`Z=Y_{b_s}`$. Fix a row $v$ of $s$. Write $`c_{UZ}`$ for the coefficient of the interaction of any other bit $U$ with $Z$ in its raw gap. In particular $`c_{XZ}=(-1)^e`$.

If $`c_{YZ}=0`$, this row misses at most one selected row of $t$. At a missed row, varying $Z$ on the matched corner of $t$ leaves the gap of $v$ zero. At a fixed label and other background bits the first difference in $Z$ changes by $`c_{XZ}\ne0`$ when the matched corner changes from $`(0,e)`$ to $`(1,1-e)`$. Thus at most one bit choice is possible at each label in $`J_t`$.

If some intervening block $h$ has $`c_{Y_{b_h} Z}\ne0`$, the row misses **no** selected row of $t$. Indeed both $`Y_{b_h}`$ and $Z$ remain free on every matched corner of $t$. Vanishing on that square contradicts the nonzero mixed difference.

Consequently only the **last** earlier block with a nonzero second-bit interaction with $Z$ can be exceptional for this row. Choose two fixed rows complementary on $`J_s`$ for each $s$. In order, color each block with one of three colors avoiding its two possible exceptional predecessors. This uses only the order of bits in the second bank. The argument still works whenever the indicated later second bits are simultaneously free at earlier blocks.

## 3. Rank of one first difference

Within each color, for every $t$ discard the selected rows missed by either chosen row of any later block of this color. This costs at most $2m$ rows per block. For each surviving row of $t$ and each such later $s$, (12) gives zero at both corners of parity $e$ in the $X,Z$ square of $s$ at every label in $`J_s`$.

The raw gap of that surviving row has zero $XZ$ coefficient. Indeed $X,Z$ are free at $t$ and (9) is independent of $Z$ there. Hence the two sums on opposite corners of the later square agree. Nonnegativity makes all four gaps zero. This last step would fail for arbitrary signed scores.

Form a matrix of first differences in $X$ for this color. The rows are the surviving prices. For each block $s$ and label in $`J_s`$ use one background eligible there with its second target set to $e$, and subtract the value at $X=0$ from the value at $X=1$. The matrix has rank at most $n$ since each difference is affine in the other $n-1$ bits. All earlier by later blocks vanish. The own rows of $t$ on its own columns read

```math
 (u_j-1)_{j\in J_t}.
```

This sign is for the gap, the negative of the price slope in [the translation test](loss.md). More than $`2^{k_t-1}`$ different traces remain because $`2^{k_t}-2m\gt2^{k_t-1}`$. They span dimension $`k_t`$. Projection onto independent coordinates is injective on a subspace, so a proper subspace contains at most half this cube. Selecting an invertible minor in each own block now gives a block triangular minor. Thus $`\sum k_t\le n`$ per color. Summing over three colors, two parities and $m$ choices of $X$ proves (10). Testing both bank orientations separately costs at most another factor of two.

## 4. Accounting

Fix any preimage for each point in each lift and any dual optimum per price. Each physical inequality contributes one nonnegative product to the corresponding table of slacks. This holds with affine outputs, equations and unbounded fibers by the [same duality argument](chain.md#1-the-proposed-charge-on-physical-inequalities). A product of the negative lift contributing in two own blocks would give a positive rectangle of $T$ hitting both. Under full exclusion its total local charge is therefore at most one. For the raw contribution each own block has at most $4p$ column types by label and the two target bits. One type, with all other types zeroed out, gives a single product dominated by $T$ on the block. Applying (7) to each type proves (11).

With only the weaker exclusion on raw positive entries, (11) still bounds a **single global** unit charge on $`[S\mid T]`$ if the own row sets and column sets are respectively disjoint and the other weights on the translated part are nonpositive. Repeat each negative-lift column function on the translations. Each resulting product on the full table pays at most one globally. The raw products extend by zero and the remaining raw terms can only reduce the charge. One cannot simply add local charges on overlapping translated losses in this case.

The argument survives arbitrary replacement of the lifts and padding to $`(Q+R,2R)`$ with the new negative size at most $a+b$ under the subcubic hypothesis. Even $Q$ a point gives the same obstruction. The [reviewed mixed argument](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-motion/review.md) allows one rectangle to hit many histories. It bounds their combined mass, so its hypothesis is different. Nothing here excludes a charge on overlapping histories or a proof imposing extra relations on the actual individual factors.

## 5. Arbitrary backgrounds with whole cross blocks zero

There is a second version without any common order of free bits. Take only the four target toggles per label at an arbitrary background per block and label. Keep (9) and the full traces. Require for each pair of blocks that all the rows of one have zero gap on all the columns of the other, in at least one direction. This suffices on $H$ and follows from the same condition on $T$. The direction may vary from pair to pair.

Fix one first bit $X$, allowing parity to change between blocks and permitting repetitions of the second target. The first-difference matrix of Section 3, now using the second bit at the block's own parity, still has rank at most $n$. Each diagonal block has rank $`k_t`$ without deletions, and one cross block vanishes per pair. Consequently

```math
 \sum_{t:\,X_{a_t}=X} k_t^2\le n^2 . \qquad (13)
```

Indeed let the rows be forms on $`\mathbb R^n`$ and the columns their evaluation vectors. Choose an invertible minor of order $`k_t`$ in each block. Change row basis within each selected minor, preserving cross zeros, so the resulting forms and vectors satisfy $`f_{t,i}(v_{t,j})=\delta_{ij}`$. Consider all matrices $`v_{t,i}f_{t,j}`$. Under the bilinear pairing given by the trace of the product, matrices across distinct blocks pair to zero, since one entire direction of evaluation vanishes. Within a block the dual element for $`v_{t,i}f_{t,j}`$ is $`v_{t,j}f_{t,i}`$. Thus these matrices are independent in a space of dimension $`n^2`$, proving (13). This gives $`B\le mn^2/k^2`$ and at most $`a+4pmn^2/k^2`$ under the corresponding charge assumptions. No lower threshold on $k$ other than positivity is needed in this version.

## Sources, checks and limits

The [first comparison](checks.md) pins the mask and previous review. [The nested test](chain.md) at `11dbf37d67f4f7ebf813a75540c38477d47e8a4f` uses a total order of tightness. The argument here uses degree two on the actual words. It neither needs nor tests the external vector theorem of [the signed numerical argument](weights.md). For the scalar comparison to (13), Friesen, Hamed, Lee and Theis, [v3, 16 January 2014, page 1, (1)–(2)](https://arxiv.org/pdf/1208.2920v3#page=1), [journal](https://doi.org/10.1016/j.ejc.2015.02.016), recall the rank-squared bound of Dietzfelbinger, Hromkovič and Schnitger for ordinary fooling sets. The proof of (13) above includes the full contribution of each diagonal minor. The row-dependent exclusions in (10) need a separate argument.

Both identifiers returned the same item in the [offline snapshot](checks.md). Sampling both directions showed one citing paper and zero references in S2AG, two citing papers and one reference in Crossref. The broad local full-text search for fooling sets and rank only partially completed because of its temporary storage cap. I inspected the preprint directly and searched publicly for block and trace versions. Coverage of later papers and equivalences is incomplete. Priority is open.

[Overlap.lean](Overlap.lean) checks positivity after translation, the repeated-target and affine-square implications, the two obstructions to missing a mask, and aggregation of the color budgets. Its six axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The choice of exceptional predecessors, rank arguments, physical interpretation and final theorems are hand proofs.

[overlap.py](overlap.py) exhausts four-bit linear and bilinear coefficients in $`\{-1,0,1\}`$ with nonzero $XZ$ coefficient, subtracting the minimum over the cube. The 78,732 parity tests include 386 unique misses outside the exception and four genuine double misses inside it. The script checks 157,464 repeated-target squares, 85 nonnegative affine squares, 11,440 deletions from the four-dimensional cube by binary rank and 9,856 possible six-block systems with up to two exceptional predecessors per block. These finite checks exercise the proof steps. They make no assertion about arbitrary lifts on their own.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-transfer
python3 -B "$t/overlap.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Overlap.lean")
node graph/github_math.cjs "$t/overlap.md"
node --test graph/test_markdown_math.cjs
```
