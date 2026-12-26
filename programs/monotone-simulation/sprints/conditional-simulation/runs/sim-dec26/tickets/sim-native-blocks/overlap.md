# A logarithmic deficit from several overlapping partitions

Here is a positive result for the strict question. It allows a requirement to touch unboundedly many parts, and a bit to participate in several unrelated groupings. A random choice of parts leaves enough independent tests even if no one grouping gives short certificates.

## Statement

Use the conserved model of [the pivotal event](exposure.md). Thus there are $`P=\Theta(k^2)`$ independent fair input bits, $`R=P/k`$, increasing outputs of support at most $k$, and mass $`c+2|x|`$ on the whole cube. Fix a conjunction of these outputs. Take a fixed positive integer $d$ and constants $`C\ge1`$, $`0\lt\epsilon\lt1`$, $`\rho\gt0`$.

Give $d$ partitions of the labels, treating parts in different partitions as distinct objects. Each part has size at most $Ck$. For each requirement $g$ fix a collection $`\mathcal L_g`$ of parts from these partitions whose union contains its support, with
```math
\sum_{B\in\mathcal L_g}|B|\le Ck .
```
There is no bound on the number of parts in a collection. The parts may overlap. For now both the cover and the partitions are fixed independently of the word. The extension below only fixes the partitions. Write $`K=4Ck`$, $`p_B=|B|/K`$, and $`B_j(i)`$ for the part of label $i$ in partition $j$. Call $i$ eligible if
```math
\pi_i=\prod_{j=1}^d p_{B_j(i)}\ge\lambda,\qquad \lambda=k^{-1+\epsilon}. \qquad (7)
```

**Theorem.** The event of acceptance with at least $`\rho P`$ distinct eligible pivotal labels has
```math
D\ge c_{\rho,C,d,\epsilon} R\ln k \qquad (8)
```
for a positive constant and all sufficiently large sizes. No restriction on the other labels is needed. In particular this proves the desired order for $E$ if fewer than $`P/16`$ labels are ineligible.

* For one partition, sizes at least $`k^\alpha`$ for a fixed $`\alpha\gt0`$ suffice. A requirement can touch $`k^{1-\alpha}`$ such parts.
* For two, sizes at least $`k^a`$ in the first and $`k^b`$ in the second suffice whenever $`a+b\gt1`$. More generally the product can be checked **label by label**. The two partitions can intersect arbitrarily and $g$ can be any increasing function on its support.
* For fixed $d$, parts of size $`\Theta(k)`$ always satisfy (7) eventually. The proof also allows smaller parts down to product $`k^{d-1+\alpha}`$ for any fixed $`\alpha\gt0`$ by taking $`\epsilon`$ smaller.

In these examples the stated cover budget is still required. In the first two, the sizes may refer only to labels being counted as pivotal. The proof never assumes that a test on a group of bits can be implemented at low circuit cost.

## Merge large intersections

Use induction on $d$. For a set $L$ of at least two partition indices write
```math
I_L(i)=\bigcap_{j\in L} B_j(i),\qquad
p_L(i)=\prod_{j\in L}p_{B_j(i)} .
```
Call this intersection large at $i$ if
```math
|I_L(i)|\ge p_L(i) k^{1-\epsilon/2}. \qquad (9)
```

For any fixed $L$, replace its partitions by the single partition into their nonempty intersections. For a requirement, replace all its listed parts in $L$ by the cells contained in their union. They partition that union, so the cost does not increase. At every eligible $i$ with (9) the new product is at least
```math
\lambda \frac{k^{1-\epsilon/2}}K
=\frac{k^{-1+\epsilon/2}}{4C}\ge k^{-1+\epsilon/3}
```
eventually. Thus (8) for the smaller number of partitions, with exponent $`\epsilon/3`$, bounds the event of at least $`\rho P/2^{d+1}`$ such pivotal labels for this $L$. Sum over fewer than $`2^d`$ choices.

It remains to bound acceptance with at least $`\rho P/2`$ eligible pivotal labels for which (9) fails for **every** $L$. Call these eligible labels sparse, regardless of whether they are pivotal. For $`d=1`$ all eligible labels are sparse and this case proves the base.

## Discard deletions covered twice in one requirement

For a given $g$, the number of sparse labels covered by two or more of its listed parts is at most
```math
k^{1-\epsilon/2}
\sum_{\{B,B'\}\subseteq\mathcal L_g}p_B p_{B'}
\le k^{1-\epsilon/2}.
```
Indeed such a pair must come from different partitions, and its whole intersection has the stated upper bound if it contains a sparse label. The sum of the listed probabilities is at most $`1/4`$.

At a high word let $`r_g`$ count present labels whose deletion breaks $g$. By monotonicity and conservation each deletion changes just two outputs, so $`\sum_g r_g\le 2P`$. By [the deletion estimate (7)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md), the event of at least $`\rho P/8`$ distinct pivotal labels breaking some $g$ with $`r_g\le k^{1-\epsilon/4}`$ already has deficit $`\Omega(R\ln k)`$. In that estimate use $`L=k^{\epsilon/4}`$ and the uniform law on this event. All its assumptions concern the full vector and the fixed conjunction and are unchanged here.

There are at most $`2P/k^{1-\epsilon/4}`$ remaining positions with larger $`r_g`$ at any word. Thus the number of sparse labels covered twice in even one of these positions is at most $`2P k^{-\epsilon/4}`$. Outside the discarded event and for sufficiently large $k$, at least $`\rho P/4`$ sparse pivotal labels can each be assigned to a broken requirement listing **exactly one** part containing that label. When $`d=1`$ this conclusion holds without the deletion estimate or conservation.

By summing over the $d$ choices it suffices to bound the event where at least $`\gamma P`$ such assignments use a given partition, say partition one, with $`\gamma=\rho/(4d)`$. All assignments may depend on the word. Fix them before the next random experiment.

## Random restriction

Independently select each part $B$ with probability $`p_B`$. Retain a sparse label $i$ if all its parts are selected and an additional independent coin succeeds with probability $`\lambda/\pi_i`$. Retain no other labels. Expose every unretained bit. All selections, including the extra coins, are independent of the word. For a selected part $B$ of partition one, take the conjunction of **all** requirements $g$ for which the selected members of $`\mathcal L_g`$ are exactly $`\{B\}`$. On this restriction that conjunction uses only retained labels in $B$. This holds even if the original supports overlap. The group test is specified by the selections and the exposed bits, with no reference to the unknown assignments.

Put $`M=K\lambda=4Ck^\epsilon`$. For any fixed word of the event, let $`\beta=\gamma/2`$. Call $B$ rich if at least $`\beta |B|`$ labels are assigned to it. The total size of rich parts is at least $`\beta P`$, since the others together account for at most $`\beta P`$ assignments.

Fix a rich part $B$ and condition only on its selection. Let $`T_B`$ count all retained labels in $B$. Let $`Y_B`$ count the assigned ones retained with their assigned requirement included in the group test. Every sparse $i$ in $B$ survives with conditional probability $`\lambda/p_B`$. For an assigned label, none of the other parts of its assigned requirement contain $i$. Conditional on retention their selections are still independent of the coins used for $i$. The chance none is selected is at least $`3/4`$ by the cover budget. Consequently
```math
\mathbb E T_B\le M,\qquad
\mathbb E Y_B\ge 3\beta M/4 . \qquad (10)
```

For two distinct sparse labels $`i,i'`$ of $B$ let $L$ be the set of indices on which their parts coincide, including index one. Conditional on selection of $B$ their joint retention probability is
```math
(\lambda/p_B)^2\frac{p_B}{p_L(i)}.
```
The common part coins are paid only once and the two extra coins are independent. Pairs sharing only $B$ therefore contribute at most $`M^2`$ to the second moment. For each other $L$ and each first label $i$, fewer than $`p_L(i) k^{1-\epsilon/2}`$ labels can serve as second label, by failure of (9). Counting ordered pairs and the diagonal yields
```math
\mathbb E T_B^2
\le M^2+M+2^{d-1}|B|(\lambda/p_B)^2 p_B k^{1-\epsilon/2}
=M^2+M+2^{d-1}M k^{\epsilon/2}
\le 2M^2 . \qquad (11)
```
This is where a test using expected retention alone could fail.

Set $`A=16/\beta`$. Truncating (10) to $`T_B\le AM`$ loses at most $`2M/A`$ in the expectation of $`Y_B`$ by (11) and $`Y_B\le T_B`$. Discarding $`Y_B\lt \beta M/4`$ costs at most another $`\beta M/4`$. The probability of both $`T_B\le AM`$ and $`Y_B\ge \beta M/4`$ is thus at least $`\beta/(4A)`$. On this outcome the group test is high with at least $`\beta M/4`$ pivotal labels, because the assigned broken requirements are included.

## Charge the selected groups

Call a part successful if selected, with $`T_B\le AM`$ and its test high with at least $`\beta M/4`$ pivotal retained labels. This definition does not use richness or assignments. For each fixed word under consideration, the expected number of successes over all first-partition parts is at least
```math
\frac{\beta}{4A}\sum_{B\ {\rm rich}}p_B
\ge \frac{\beta^2 P}{4AK}.
```
For $`j=\lfloor \beta^2 P/(8AK)\rfloor=\Theta(R)`$ there are at least $j$ successes with probability at least $`j/P`$ since there are at most $P$ parts.

Under the original fair law, condition on the selection, the extra coins and the exposed labels. The tests on distinct selected parts of partition one are now independent because they use disjoint retained bits. For any increasing Boolean function on $m$ fair bits the expected number of present pivots counted at high inputs is at most $`\sqrt m`$. Indeed it equals the expectation of the function times the sum of the $m$ independent input signs, by taking the two values of each bit separately. Apply Cauchy. Therefore the chance of success per selected part with $`T_B\le AM`$ is at most $`4\sqrt A/(\beta\sqrt M)`$.

For any specified $j$ parts first charge their selection probabilities. A union bound over the sets of parts costs at most
```math
\left(\frac{4\sqrt A}{\beta\sqrt M}\right)^j
\sum_{|\mathcal J|=j}\prod_{B\in\mathcal J}p_B
\le
\left(\frac{4\sqrt A}{\beta\sqrt M}\frac{\mathrm e P}{jK}\right)^j .
\qquad (12)
```
Here the sum uses parts in partition one, so their total selection mass is $`P/K`$. Raise this sum to power $j$, expand and keep the $`j!`$ ordered copies of each distinct set. The factor $`P/(jK)`$ stays bounded. Multiplying (12) by $`P/j`$ for the lower success probability at each word still gives $`\exp(-\Omega(R\ln k))`$ since $`M=4Ck^\epsilon`$. This completes the induction including the finite unions.

## Covers of certificates chosen after the word

One can drop the support covers altogether. Keep the $d$ partitions fixed. At a high word, for each requirement $g$ choose a collection $`\mathcal L_g`$ of cost at most $Ck$ **for this word**. Count an eligible pivotal label $i$ if some $g$ breaks at its deletion and has a zero certificate there contained in the union of its chosen parts. The event that some such choices count at least $`\rho P`$ distinct labels still obeys (8). The choices need only be common to the counted deletions assigned to the same $g$ at this one word. They need not explain every pivotal label.

Indeed the merge and the bound for doubly covered labels apply to these choices made before the experiment. At a selected $B$ of the first partition replace the group test by the entire conjunction with all **other retained labels** set to one, keeping the exposed bits as observed. This is a fixed increasing test of the retained bits of $B$. It is high at the actual bits of any accepted word. For $`Y_B`$ count assigned retained labels whose chosen cover has exactly $B$ selected. Such a label remains pivotal at this new test. Every retained label of its deletion certificate must lie in $B$ since a retained label needs all its parts selected. Thus setting other retained labels high cannot remove the forced failure at deletion. This is all that (10) through (12) need. In particular the fair comparison charges no unknown choices of covers.

For $`d=1`$, where double coverage is impossible, even the common choice per requirement can be dropped. The bound uses only monotonicity. The substantially different case of partitions themselves chosen after the word still needs a charge, as [the incompatible examples](separation.md) demonstrate for short certificates.

## How far the hypothesis goes

The theorem can also be applied to a fixed collection of overlapping sets of size at most $Ck$ where each label belongs to at most $d$ sets. Suppose the supports are covered with cost at most $Ck$ per requirement as before. Consider labels whose product of normalized sizes of **all** containing sets is at least $`k^{-1+\epsilon}`$. At each label independently of its value, give its incidences distinct colors from one to $d$. Split each set by these colors. The pieces of each color are disjoint. Complete each color to a partition by grouping the unused labels into blocks of size $k$ and one possible shorter block. The short blocks cost at most $`dk=o(P)`$ exceptional labels. The cover cost does not increase since the pieces of each listed set partition it.

Discard also labels in a piece smaller than $`k^{-\epsilon/(2d)}`$ times its original set. There are at most $`d^2 P k^{-\epsilon/(2d)}=o(P)`$ of them by summing the original sizes. Every remaining label under consideration meets (7) with exponent $`\epsilon/3`$ for large sizes. This proves (8) for a fixed positive fraction of such pivotal labels as well.

In all versions one may union bound over $N$ choices of covers and partitions whenever $`\ln N=o(R\ln k)`$, with common constants. The random selections within the proof already have their full cost in (12). No such list or cover of the required quality has been deduced from conservation alone. For instance, taking only singleton parts covers every support cheaply but does not meet (7).
