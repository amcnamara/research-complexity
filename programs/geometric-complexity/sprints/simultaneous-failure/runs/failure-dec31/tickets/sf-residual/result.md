# The same residual minor and the two lists of payments

**PARTITION · [faces](../../../../../../OBLIGATIONS.md) · candidate.** The [pinned inequality](proof.md) is confirmed by [independent review](../sf-check-04/review.md). The [arbitrary reference test](reference.md), [calibrated price test](boundary.md) and their coupling here are hand arguments with local checks. The [unrestricted cubic question](../../../../SPRINT.md) remains open.

**Main finding.** On a putative subcubic sequence, almost $`tm`$ independent positive payments survive fitting the proposed small row spaces. At one common terminal translation **each diagonal payment in this minor has its own distinct paying position on each of two fixed anchor columns**. The positive anchor positions are disjoint from the diagonal rows. Each pairing uses a single incompatible price from the actual tree. The combined opposing prices for a diagonal force a unit surplus on the whole negative root. The individually matched terms need only be strictly positive. The missing factor is the number of labels.

## 1. Exact scope

Use the paired lifts and the selector root of [the boundary argument, section 1](boundary.md#1-prices-and-columns) at `a5ef706aa2fa3de309419e3c5e91d522335ef311`. Thus $Q$ is any nonempty real polytope in the display space of binary singles and distinct pair products, $`R=C_n+Q`$, and the fixed lifts cost $`a,b`$ physical inequalities respectively. Equations are free. Affine outputs, unbounded fibers and full replacement of both lifts are allowed. Take $`p=t=m=N=\lfloor n/3\rfloor`$, reserve one of the $p$ selectors as an all-zero control anchor, and suppose $`s=a+b=o(N^3)`$. Draw independent fair masks on the other $`p-1`$ labels and all $t$ named controls.

Fix in advance $K$ experiments with $`\log_2 K=o(pt)`$. Each specifies a control order, an entire exposure tree with all its coefficients as below, and one menu per positive physical index. This includes every control order if desired. Menu $i$ has $`L_i`$ real linear spaces of functions of $`(j,x,k)`$ of dimension at most $`d_i`$ each, as in [the reviewed statement](proof.md#statement). Assume
```math
     P=\max_{\text{experiments}}\sum_i(d_i+\log_2 L_i)=o(ptm).
```
In particular this allows $`O(a+b)`$ total cost in every experiment. Within an experiment choose one of the spaces for each row **after** seeing the whole history. The choices may change with the translation. Allow at most $g$ exclusions as in [the boundary test](boundary.md#2-statement), with $`g\log_2(s+2)=o(pt)`$.

At control $h$, let $`v_h`$ be a majority bit among the nonanchor labels, breaking ties deterministically. Test $`G_k`$ successively if $`v_h=0`$, and $`M-G_k`$ successively if $`v_h=1`$. As before $`M=(x_h-\sigma_{hj})^2`$ and $`G_k=(x_h-\sigma_{hj})(y_k-\sigma_{hj})`$ at label $j$. The second price is the other calibrated endpoint $`(x_h-\sigma_{hj})(1-y_k-\sigma_{hj})`$. Finish each control by the mismatch and generic refinement. On an eligible label with $`\sigma_{hj}=v_h`$, a mismatch has cost **exactly** $`y_k`$ at substep $k$. Thus at any control word matching earlier steps and opposite here, the original zero payload wins throughout the payload tests, while $`e_k`$ first loses at substep $k$. Both price choices are nonnegative on all target words and vanish on all matches. These are precisely the mark and survival properties used in [the boundary proof](boundary.md#3-one-disclosure-for-both-lists). The literal $`M\pm d_k`$ test with other payloads remains as proved there.

At a terminal negative point $q$, take the actual positive slack differences $`F(q)`$ for $`e_k`$ minus zero payload, using the same fixed preimages for every price. The comparison $`G(q)`$ is a matrix, distinct from the endpoint notation $`G_k`$. Its row $i$ belongs to its selected space. For a positive index first used at a payload substep of control $h$ require only that this row of $`G(q)`$ vanish on the full matching block through $h$. This is implied by the original double-zero condition, since the price using $i$ is tight on both translated endpoints of every such column. Write $`H(q)=F(q)-G(q)`$.

With probability tending to one the following holds simultaneously for all experiments on the same array of named mask bits. For each experiment take a common relative interior terminal negative point $`q_*`$ as in section 3. For **every** admissible exclusion, every selection of spaces and comparisons, and every choice of preimages, there are $`(1-o(1))tm`$ substeps $`z=(h,k)`$ with the following properties.

1. Use a single eligible label and a single opposite control word per retained control. Choose one physical row first used at each retained substep and paying on that mark. In chronological order the resulting square minor of $`H(q_*)`$ is lower triangular with strictly positive diagonal. The same rank conclusion applies separately to **any** terminal point, including a vertex.
2. For each diagonal row take one rival price covering it from [the simultaneous domination](boundary.md#4-from-support-to-the-surplus-on-every-column). This price has target zero at the marked word. It uses that same positive row and it pays strictly at a selected position on $`S(q_*)`$ and a selected position on $`T(q_*,c_0)`$. Here $`S,T`$ are the two physical slack lists and $`c_0`$ is the single anchor word, with both control and payload zero. The selected positions are distinct within each list across all retained substeps. They avoid the exclusions. All positive anchor positions are outside the terminal tight set containing the diagonal rows.
3. At every retained substep the combination in [the boundary argument, (2)–(4)](boundary.md#2-statement) still dominates both coefficient lists, including earlier uses. It has negative loss at least one plus the tested loss on **every** negative point of the root. This is a sum with multiplicities and separate loss normalizations. It does not assert that an individually paired position pays one.

The selected labels and rows may depend on the comparison. There is no need for a single minor common to every choice from the menus. The density statement for the two anchor columns uses the selected interior point # The same residual minor and the two lists of payments

**PARTITION · [faces](../../../../../../OBLIGATIONS.md) · candidate.** The [pinned inequality](proof.md) is confirmed by [independent review](../sf-check-04/review.md). The [arbitrary reference test](reference.md), [calibrated price test](boundary.md) and their coupling here are hand arguments with local checks. The [unrestricted cubic question](../../../../SPRINT.md) remains open.

**Main finding.** On a putative subcubic sequence, almost $`tm`$ independent positive payments survive fitting the proposed small row spaces. At one common terminal translation **each diagonal payment in this minor has its own distinct paying position on each of two fixed anchor columns**. The positive anchor positions are disjoint from the diagonal rows. Each pairing uses a single incompatible price from the actual tree. The combined opposing prices for a diagonal force a unit surplus on the whole negative root. The individually matched terms need only be strictly positive. The missing factor is the number of labels.

## 1. Exact scope

Use the paired lifts and the selector root of [the boundary argument, section 1](boundary.md#1-prices-and-columns) at `a5ef706aa2fa3de309419e3c5e91d522335ef311`. Thus $Q$ is any nonempty real polytope in the display space of binary singles and distinct pair products, $`R=C_n+Q`$, and the fixed lifts cost $`a,b`$ physical inequalities respectively. Equations are free. Affine outputs, unbounded fibers and full replacement of both lifts are allowed. Take $`p=t=m=N=\lfloor n/3\rfloor`$, reserve one of the $p$ selectors as an all-zero control anchor, and suppose $`s=a+b=o(N^3)`$. Draw independent fair masks on the other $`p-1`$ labels and all $t$ named controls.

Fix in advance $K$ experiments with $`\log_2 K=o(pt)`$. Each specifies a control order, an entire exposure tree with all its coefficients as below, and one menu per positive physical index. This includes every control order if desired. Menu $i$ has $`L_i`$ real linear spaces of functions of $`(j,x,k)`$ of dimension at most $`d_i`$ each, as in [the reviewed statement](proof.md#statement). Assume
```math
     P=\max_{\text{experiments}}\sum_i(d_i+\log_2 L_i)=o(ptm).
```
In particular this allows $`O(a+b)`$ total cost in every experiment. Within an experiment choose one of the spaces for each row **after** seeing the whole history. The choices may change with the translation. Allow at most $g$ exclusions as in [the boundary test](boundary.md#2-statement), with $`g\log_2(s+2)=o(pt)`$.

At control $h$, let $`v_h`$ be a majority bit among the nonanchor labels, breaking ties deterministically. Test $`G_k`$ successively if $`v_h=0`$, and $`M-G_k`$ successively if $`v_h=1`$. As before $`M=(x_h-\sigma_{hj})^2`$ and $`G_k=(x_h-\sigma_{hj})(y_k-\sigma_{hj})`$ at label $j$. The second price is the other calibrated endpoint $`(x_h-\sigma_{hj})(1-y_k-\sigma_{hj})`$. Finish each control by the mismatch and generic refinement. On an eligible label with $`\sigma_{hj}=v_h`$, a mismatch has cost **exactly** $`y_k`$ at substep $k$. Thus at any control word matching earlier steps and opposite here, the original zero payload wins throughout the payload tests, while $`e_k`$ first loses at substep $k$. Both price choices are nonnegative on all target words and vanish on all matches. These are precisely the mark and survival properties used in [the boundary proof](boundary.md#3-one-disclosure-for-both-lists). The literal $`M\pm d_k`$ test with other payloads remains as proved there.

At a terminal negative point $q$, take the actual positive slack differences $`F(q)`$ for $`e_k`$ minus zero payload, using the same fixed preimages for every price. The comparison $`G(q)`$ is a matrix, distinct from the endpoint notation $`G_k`$. Its row $i$ belongs to its selected space. For a positive index first used at a payload substep of control $h$ require only that this row of $`G(q)`$ vanish on the full matching block through $h$. This is implied by the original double-zero condition, since the price using $i$ is tight on both translated endpoints of every such column. Write $`H(q)=F(q)-G(q)`$.

With probability tending to one the following holds simultaneously for all experiments on the same array of named mask bits. For each experiment take a common relative interior terminal negative point $`q_*`$ as in section 3. For **every** admissible exclusion, every selection of spaces and comparisons, and every choice of preimages, there are $`(1-o(1))tm`$ substeps $`z=(h,k)`$ with the following properties.

1. Use a single eligible label and a single opposite control word per retained control. Choose one physical row first used at each retained substep and paying on that mark. In chronological order the resulting square minor of $`H(q_*)`$ is lower triangular with strictly positive diagonal. The same rank conclusion applies separately to **any** terminal point, including a vertex.
2. For each diagonal row take one rival price covering it from [the simultaneous domination](boundary.md#4-from-support-to-the-surplus-on-every-column). This price has target zero at the marked word. It uses that same positive row and it pays strictly at a selected position on $`S(q_*)`$ and a selected position on $`T(q_*,c_0)`$. Here $`S,T`$ are the two physical slack lists and $`c_0`$ is the single anchor word, with both control and payload zero. The selected positions are distinct within each list across all retained substeps. They avoid the exclusions. All positive anchor positions are outside the terminal tight set containing the diagonal rows.
3. At every retained substep the combination in [the boundary argument, (2)–(4)](boundary.md#2-statement) still dominates both coefficient lists, including earlier uses. It has negative loss at least one plus the tested loss on **every** negative point of the root. This is a sum with multiplicities and separate loss normalizations. It does not assert that an individually paired position pays one.

The selected labels and rows may depend on the comparison. There is no need for a single minor common to every choice from the menus. q_*`$.

## 2. A common disclosure for arbitrary row spaces

We give the counting detail needed to make the residual test uniform over orders and experiments. The [reviewed probability lemma](proof.md#the-probability-estimate) already suffices for the small-menu conclusion with a single fixed order and experiment.

For a selected row space $`E_i`$ use its dual, writing $`B_j(h)`$ for the span of evaluations on all columns of label $j$ matching through $h$, including every payload index and control suffix. This notation is specific to $i$. Write $`W_T(h)=\sum_{j\in T}B_j(h)`$ and $`W(h)`$ for the sum over all random labels. Count a triple $`(h,k,j)`$ if some positive row $i$ first used at the payload substep $`(h,k)`$ has
```math
                        B_j(h-1)\not\subseteq W(h).                   \qquad (1)
```
Let $Z$ be the maximum count over experiments and one space per row. Then
```math
                  \mathbb E Z\le b+16m\lceil\log_2 K\rceil+40P.        \qquad (2)
```

Choose maximizers and a witness per counted triple before any auxiliary randomness. Each row has a single first time. As in [the boundary proof, (5)](boundary.md#3-one-disclosure-for-both-lists), discard at most $b$ singleton assignments, designate another assigned label at each remaining row, and make an independent fair training split of the labels. Retain a triple if held out with its designated label in training. Its chance is $`1/4`$. At such a row the training space $`W_T`$ drops in dimension at $h$ since the designated label's parent escapes even the full new span. Sample each physical row independently with probability $`1/m`$. At a held-out bit with $w$ retained triples from different substeps, their rows are distinct, and some witness is sampled with probability at least $`w/(2m)`$. Thus the expected count of held-out bits hit is at least $`(\mathbb E Z-b)/(8m)`$.

Give the reader the split, training words and sample. Send the experiment in $`\lceil\log_2 K\rceil`$ bits. For each sampled row send the space index in $`\lceil\log_2 L_i\rceil`$ bits and the ordinal of its training drop at first use, with zero if no such drop occurs. At most $`d_i`$ drops occur, so the ordinal needs at most $`d_i`$ bits. The reader can locate the indicated time from training alone. The length $A$ of this message has mean bounded by
```math
      \mathbb E A\le\lceil\log_2 K\rceil+
                 \frac1m\mathbb E\sum_i(d_i+2\log_2 L_i).
```
This uses $`\lceil\log_2 L_i\rceil\le2\log_2 L_i`$ including $`L_i=1`$. The maximizing experiment is chosen independently of the row sample.

At its indicated time each sampled row starts with the training span and successively adds the actual matching blocks of the held-out labels in order. Before each reveal, if exactly one of the two candidate blocks would leave the current dimension unchanged, predict that answer. Use the first available prediction among the rows, abstaining if none exists. An error strictly increases the used row's dimension. At a sampled retained witness the wrong block necessarily increases dimension by (1), since the correct block is in the final span and the two blocks sum to the parent. Thus an abstention on a hit also increases the dimension of a witnessing row. Writing $E$ for errors and $J$ for hits missed by abstention, we obtain
```math
                   E+J\le\sum_{i\ {\rm sampled}}d_i .
```
Each sampled row is used at just one time. A wrong prediction counts once even if several witnesses were sampled.

Let $C$ be the number of correct issued predictions. Condition on the given data alone, leaving $`D'`$ independent fair bits. Give each initial message mass $`2^{-A}`$, whose sum is at most one by parsing the experiment first. During decoding assign probability $`3/4`$ to an issued prediction and $`1/4`$ to its alternative, using equal probabilities at abstention. For each message this defines total probability one on all continuations. The actual messages and words have total mass at most one. Their mass divided by $`2^{-D'}`$ equals $`2^{-A}(3/2)^C 2^{-E}`$. Taking logarithms and using concavity gives $`\mathbb E C\le2\mathbb E(A+E)`$ since $`\log_2(3/2)\ge1/2`$. The expected hits are at most
```math
 \mathbb E(C+E+J)\le2\mathbb E A+3\mathbb E(E+J).
```
Combining these estimates gives (2). In particular $`Z=o(ptm)`$ with probability tending to one. For an uncounted triple, every selected comparison function on every first positive row annihilates **all** columns of every eligible opposite word at that label, since $`W(h)`$ annihilates the function and contains the parent. This is simultaneous within the chosen space.

## 3. A distinct position for each diagonal on both anchor columns

For any threshold $l$ between one and $t$, apply [the boundary argument, sections 3–5](boundary.md#3-one-disclosure-for-both-lists) to eligible substeps $`h\ge l`$. The proof through (5) is unchanged with this threshold. For the joint choice of experiment and exclusion use $`L=K(s+1)^g`$ in that formula. As in [the argument for all orders](boundary.md#6-simultaneity-distinct-rows-and-the-unresolved-cost), disclose the experiment first in the same initial message. The upper bound
```math
                  B=9s+8m\lceil\log_2 L\rceil=o(ptm)
```
applies to the expected worst number of failures at any one threshold. Choose an integer $w$ tending to infinity with $`w\le t`$ and $`wB=o(ptm)`$, for example the smaller of $t$ and $`\lfloor\sqrt{ptm/(B+1)}\rfloor`$ for large $N$. Partition the control times into $w$ consecutive intervals of sizes differing by at most one. On each use its first time as the threshold. The total worst failures across the intervals is $`o(ptm)`$ with probability tending to one, by summing expectations and applying Markov's inequality.

Use the same preselection of one rival per tested index, control word, label and exclusion for each experiment and threshold, before the draw. Across the intervals the list size is at most $`wLs(p-1)2^t=2^{o(N^2)}`$. At any threshold $l$ the [shifted matrix count](boundary.md#5-many-actual-payments-per-chosen-rival) puts probability at most $`2^{p-1-(l-d)(p-1-d)}`$ on rank at most $`d=\lfloor l-\epsilon N\rfloor`$ for a fixed rival and fixed $`\epsilon\gt0`$. For $`d\lt0`$ the event is empty. Otherwise both factors in the product are at least $`\epsilon N-1`$ since $`l\le t=N`$ and $`p=N`$. Thus simultaneously the rank deficits are $`o(N)`$ with probability tending to one. The same finite union of proper subspaces argument gives a common $`q_*`$ per experiment. Specifically, the two full-support readings of the first $l$ controls on the terminal negative face have dimension at least $`(l-o(N))(m-O(\log^2 n))`$, using [the projection input](../../reports/2026-12-31-083034-mask-faces.md) and [REPLACE](../sf-erasures/payments.md). The preimages are unrestricted. Since $`h-l\lt\lceil t/w\rceil=o(t)`$, every selected rival for a new position has at least
```math
                               hm-o(tm)                                \qquad (3)
```
strictly paying positions on **each** anchor column, uniformly. Here a new position means a first use at the tested substep of the true path. The rival need not use it for the first time.

Take histories satisfying these conclusions and (2)'s small count. At each control choose the eligible label with fewest failed substeps under the two tests combined. There are at least $`(p-1)/2`$ eligible labels. Therefore only $`o(ptm)\cdot2/(p-1)=o(tm)`$ substeps need be discarded in total. Fix one opposite word at that label, for example with zero control suffix. Both tests apply at every surviving substep with this **same** word.

At a retained $`(h,k)`$ the true positive multiplier gives total one on the marked column at every terminal translation, and zero on the corresponding zero payload. All earlier multipliers vanish on the marked column in the sense that every position they use has zero slack there. Thus some first positive row $i$ pays strictly. Its difference entry in $`F(q)`$ is strictly positive. Its comparison entry is zero by section 2. At a later retained column of this control, both endpoints survived the current substep, so both slacks are zero on $i$. The comparison entry there is also zero by section 2 at the same label and control word. At every later control both endpoints match this control, and the matching-zero premise applies. These rows are distinct by first use. This proves the claimed triangular minor with one choice of row per substep, even if each paying row is chosen afresh among the contributors. The row and column spaces of the residual can change at every translation.

Use the preselected rival $r$ covering each such $i$. For the marked target $c$ its actual reading at $`q_*`$ satisfies
```math
   U_r T(q_*,c_0)=V_r S(q_*)=U_r T(q_*,c)
                     \ge U_{ri}T_i(q_*,c)\gt0 .
```
Here take the diagonal row at $`q_*`$ itself. Keep $`q_*`$ fixed from now on. The identities follow from (1) of [the boundary argument](boundary.md#1-prices-and-columns) because both target words win at the rival. At the entire negative root the weighted sum of this and the other required rivals gives the unit surplus, by the coefficientwise calculation there. That calculation uses the same priced column for every payment at a mark, including the components which are zero at $`q_*`$.

Choose an integer $`d_*=o(t)`$ so the lower bound in (3) is at least $`(h-d_*)m`$ throughout, rounding the uniform deficit up in units of $m$. Discard the first $`d_*`$ controls. Process remaining substeps in increasing order. At a retained substep of control $h$ fewer than $`(h-d_*)m`$ pairs have been selected. There is a previously unselected strictly paying index on each list for this very rival. Select both. They automatically avoid the exclusions, and a strictly paying positive anchor index cannot be any of the diagonal indices because those are tight on the terminal anchor. This proves the assignment with only $`o(tm)`$ further substeps discarded.

The generic columns can be tied to the original vertex choices. Write $`q_*`$ as a convex combination of vertices of its terminal negative face. Use the **identical** coefficients on the fixed negative preimages and on the fixed positive preimages for each translated word. Affinity gives precisely columns of the required type. There is no inference that a rank bound on a collection of different residuals would persist under this averaging. The triangular argument applies at each vertex separately.

## 4. What follows for the decision

The [original parent](proof.md) at `f06d6b72acf956fde53a312a6ce743da235c142e` answers the assigned inequality **yes**. Its preceding [prefix estimate](../../reports/2026-12-31-100034-prefix-rank.md) is at `39d8537d8d6a9158e7d3f7506e22ab493a554678` and [the earlier selector pivots](../sf-partition/flag.md) at `d4c9a3ce842877664036ec14304cceef430820ff`. The triangular residual at a single vertex is the additional step of the parent. With $`r\le tm/2`$ and $`\sum_i(d_i+\log_2 L_i)\le C(a+2b)`$ on the ordinary padded pair, its inequality gives
```math
                a+b\ge ptm/(100C)\ge D^{3/2}/(6400C)
```
for sufficiently large $n$, with $`D=n(n+1)/2`$. This uses $`N\ge n/4`$ and $`a+2b\le2(a+b)`$. For an arbitrary redesign use the new two full counts, with no correspondence of rows required. All the tests above apply afresh under the same operations. On the hypothetical subcubic sequence the row menus may cost a constant multiple of the full padded budget. The joint experiment index has its separate $`o(pt)`$ bit budget.

The [fixed-reference proof](reference.md) at `647679395e3a06f53597b9b57ec2cfb7db8360ec` forces mean rank $`\Omega(n^2/\log n)`$ from any single comparison table, even without endpoint zeros. [SYNTH](../sf-common/portfolio.md) at `aff4fa8556139a68f1046e1dc7d5dd6f8b253cc1` gives an entropy version for a list of entire tables. Section 2 here allows per-row choices of subspaces and real coefficients with matching zeros. The combined argument locates an almost full residual minor on actual disjoint first payments and matches them to distinct off-winner payments under the same fixed multipliers.

**Coverage gap.** The test does not construct a small motion on genuine lifts. It does not exclude a different large residual at each terminal point, or show a subcubic pair exists. The [signed diagnostic](../sf-mask-test/tree.md) and [ordered cones](../sf-annihilator/closed.md) explain why the fixed parent equations alone are insufficient. The new surplus uses both nonnegative identities over the whole root and the projection over actual faces. Nothing proved above excludes assigning the same pool of order $`tm`$ anchor positions again for other labels. In particular the matched terms may be small and other terms in their sums may overlap. An improvement requires a physical charge for those remaining uses, or a proof that the full equations force small simultaneous corrections. There is no improvement here on the [reviewed unrestricted bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). No separate construction direction was pursued.

## 5. Reproduction and status

The [independent check](../sf-check-04/review.md) at `aa1f828e18dc9c4b36485966978e1d32f8fda000` confirms only the one-file parent. Its SHA-256 remains `594de735cbb40ea5077e528ad757831d279a89e0c9fdcfa40c859946839b1648`. [Coupling.lean](Coupling.lean) checks the endpoint orientation, positivity of the triangular determinant, distinct assignment from growing sets, the numerical size condition and the prediction accounting. It prints only subsets of `propext`, `Classical.choice` and `Quot.sound` at trust zero. [coupling.py](coupling.py) checks 262,144 choices of three labels, two coordinate directions, branches and training split, including actual mistakes and missed hits. It verifies the mass calculation for all 2,187 three-bit prediction trees with abstention. The other fourteen local Lean statements and the two finite checks are described in [the reference note](reference.md#checks-and-attribution) and [the boundary note](boundary.md#7-verification-and-priority). The entropy proof, simultaneous geometry, probabilistic selection and asymptotics remain hand proofs. Those notes give the source searches, versions and coverage limits. The counting argument here uses the same prefix inequality with a biased distribution at predictions. Priority and independent review of the extensions remain open.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-residual
shasum -a 256 "$d/proof.md"
python3 -B "$d/reference.py"
python3 -B "$d/boundary.py"
python3 -B "$d/coupling.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 for name in Reference Boundary Coupling
 do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean" || exit 1
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
