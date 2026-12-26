# How many repairs would a counterexample need?

There is a further necessary condition even when the [grouping argument](selection.md) cannot see any dispersed pivots. A deletion can have many zero certificates. Here we instead ask how easy it is to **restore** a broken requirement by adding a few other bits. The orientation of these additions matters.

Write $`P=\Theta(k^2)`$, $`s=\sqrt k`$, $`R=P/k`$ and suppose the degrees of both partitions are between $`as`$ and $`Bs`$ for constants $`0\lt a\le B`$. The incidence is simple. Each required output depends on at most $k$ labels covered by lists of at most $`Cs`$ rows and columns in total. Lists are fixed. For one fixed conjunction write $E$ for acceptance with at least $`P/8`$ distinct present pivotal labels. As in [the selection theorem](selection.md), the inputs are fair and independent. The conserved model assumes an increasing output vector of weight $`c+2|x|`$ throughout the cube. We identify a word with its set of ones.

## Necessary repairs

Take fixed $`0\lt\epsilon\lt1/4`$, $`M=k^\epsilon`$ and any fixed $`H\ge1`$. Suppose $`D(E)=o(R\ln k)`$. On all but a vanishing fraction of the words in $E$, all but $`o(P)`$ pivotal labels $i$ satisfy the following conclusions. These are uniform over the broken requirements $g$ at $i$.

* For a row experiment, forbid up to $`Hs`$ further rows in addition to **every listed row of** $g$. There are $`\Omega_{C,H}(k/M^2)`$ pairwise disjoint sets of at most $`O_{C,H}(M)`$ original zeros apiece, each restoring $g$ at $`x-\{i\}`$. Each set avoids every forbidden row, and in particular the row of $i$, and uses at most one label from each listed column, with no other labels. The same assertion holds with the sides interchanged. This part needs no conservation.
* In the conserved model, if the row of $i$ is listed by $g$, these repairs can even be made for a common **simultaneous** deletion of $i$ and at least $`M^{1/8}/3`$ other present labels in that row, each individually breaking $g$ at the original word. The deletion can be chosen before the forbidden rows. Likewise for a listed column.

Disjointness is within each family of repairs, with each set alone restoring the given output. There is no assertion that applying just that set restores every other requirement. In a complete grid one can forbid all rows of any bounded number of components, including the component of $i$, by increasing $H$. On a general simple graph one can still exclude any additional $`O(s)`$ rows. These are statements about the original labels with no charge for choosing the forbidden rows **even after** seeing the word. The uniform estimates below are why this is possible.

## A random experiment independent of the lists

Fix the row orientation. This step needs only an increasing conjunction $f$. For each row independently mark it with probability $`p=1/s`$. Within marked rows retain each label independently with probability $`q=M/s`$. Reveal the unretained bits. For a marked row $v$, put every retained bit outside it high and test $f$ on the retained bits of $v$ at their actual values. Also test after deleting each retained one of $v$ independently with probability $`d=M^{-3/4}`$. Use independent deletion coins across rows. Count one failure if the first test is high and the second low.

Equivalently at any accepted word $x$, conditional on marking $v$, the failure probability is
```math
b_v(x)=\Pr[f((x\setminus D_v)\cup Z_v)=0].
```
Here $`D_v`$ is an independent thinning of **all** labels of $v$ at rate $`\tau=qd=M^{1/4}/s`$, and $`Z_v`$ consists of the retained labels of all other rows with their original two-stage sampling. The test puts $`Z_v`$ high regardless of its values. These two random sets are independent. For $`i\in v`$ let $`b_i^*(x)`$ use $`D_v\cup\{i\}`$ in place of $`D_v`$.

For any nonempty acceptance subfamily $F$, writing $Q$ for its uniform law, we have
```math
D(F)\ge \tfrac14 p\ln M \sum_v \mathbb E_Q b_v(X)-O_{a,B}(R). \qquad (13)
```
To prove this, fix marks, retentions and the revealed values. In the fair comparison experiment the failures are independent across marked rows, since each test fixes the other retained labels high. For a marked row with $n$ retained bits, the fair failure probability is the difference of the means of an increasing Boolean test at biases $`1/2`$ and $`(1-d)/2`$. At bias $z$ its derivative is the covariance of the test and the sum of the $n$ bits divided by $`z(1-z)`$, by differentiating the finite sum. Cauchy on $`1/4\le z\le 1/2`$ gives derivative at most $`3\sqrt n`$. Thus the probability is at most $`2d\sqrt n`$.

For $`t=(\ln M)/4`$, the log fair moment of the exponential of $t$ times the total number of failures is therefore at most
```math
\sum_{v\ {\rm marked}} 2 M^{1/4}d\sqrt{n_v}.
```
Conditional on marking $v$, the mean of $`n_v`$ is at most $`BM`$, and the mean number of marked rows is at most $`R/a`$. Thus this upper bound averages to $`O_{a,B}(R)`$ even using the $Q$ law on revealed values. Apply the [same entropy comparison](selection.md#entropy-cost-without-assuming-independent-successes) to the retained bits and independent deletion coins. The coins contribute zero relative entropy. Under $Q$ the expected total failures are $`p\sum_v\mathbb E_Q b_v(X)`$, giving (13).

For each row at a fixed accepted word, conditioning on a particular bit being in $`D_v`$ is equivalent to forcing its inclusion. Hence
```math
\frac1{|v|}\sum_{i\in v} b_i^*(x)
=\frac{\mathbb E[|D_v|\,{\bf1}_{\rm failure}]}{\tau |v|}
\le b_v(x)+(\tau |v|)^{-1/2}. \qquad (14)
```
The inequality uses the binomial variance bound. It avoids an extra loss of $`1/\tau`$ for targeting a specified bit. Consequently if $`\xi,\rho\gt0`$ are fixed, the event of acceptance with $`b_i^*(x)\ge\xi`$ at $`\rho P`$ or more labels costs $`\Omega(R\ln k)`$ in deficit. Indeed the error in (14) tends uniformly to zero, so on such an event $`\sum_v b_v(x)\ge \xi\rho P/(2Bs)`$ eventually. Apply (13) on that event. This conclusion holds separately in **each orientation**. Thus under the putative little-oh deficit, for a typical word of $E$ only $`o(P)`$ labels can fail either bound. In detail, for each fixed fraction the conditional exceptional probability tends to zero, and one may decrease that fraction along a diagonal sequence.

## From a likely repair to many disjoint repairs

Fix $`\alpha=\exp(-2(C+H+1))`$ and $`\xi=\alpha/32`$. At a label with $`b_i^*(x)\lt\xi`$ choose a deletion set $`D=D_v\cup\{i\}`$ so that, conditional on this set, the probability of failure over $`Z_v`$ is below $`\alpha/4`$. In fact this holds with probability at least $`7/8`$ over $`D_v`$. Any such choice is enough for the single-deletion assertion by monotonicity.

For the simultaneous assertion write $`r_g`$ for the number of present labels breaking $g$ individually at $x$. In the conserved model the [deletion estimate (7)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) with divisor $`M^{1/16}`$ rules out any fixed positive fraction of the labels breaking positions with $`r_g\le k/M^{1/16}`$, except on a vanishing conditional fraction of $E$. There are at most $`2PM^{1/16}/k`$ larger positions by conservation. Among them the total number of incidences of pivots with listed rows containing fewer than $`s/M^{1/8}`$ pivots of that same position is at most
```math
(2PM^{1/16}/k)\,Cs\,(s/M^{1/8})=o(P).
```
Do the same count for columns. Thus for a remaining $i$ in a listed row of a broken $g$, a random $`D_v`$ hits a mean of at least $`(s/M^{1/8}-1)\tau=(1-o(1))M^{1/8}`$ other pivots of $g$ in that row. By the binomial variance bound, with probability tending to one at least $`M^{1/8}/3`$ such other pivots are hit. We may impose this while choosing $D$. The extra pivots and $i$ are fixed from now on. Deleting just these present bits instead of all of $D$ only helps the repairs below.

For the chosen $g$ let $`S_g`$ denote its support. Forbid its listed rows and any $`Hs`$ further rows. Also take an arbitrary set $A$ of at most $`\alpha k/(8M)`$ labels. The following estimates are uniform over all these choices, conditional on the fixed word and deletion set.

1. The probability that no forbidden row outside $v$ is marked is at least $`(1-1/s)^{(C+H)s}\ge\alpha`$ eventually.
2. Every label outside $v$ is retained with probability $`M/k`$. The probability of hitting $A$ is at most $`\alpha/8`$, and the probability of retaining more than $`8M/\alpha`$ members of $`S_g`$ outside $v$ is at most $`\alpha/8`$ by Markov.
3. Within any column the labels outside $v$ belong to distinct rows, so their retentions are independent. Over the listed columns, the chance of even one pair retained is at most
```math
Cs(Bs)^2(M/k)^2=O_{B,C}(M^2/s)=o(1).
```
The upper bound on $`\epsilon`$ gives this last limit. The conditional failure probability of $f$ was below $`\alpha/4`$. By subtraction, some outcome satisfies all the avoidances and restores $f$. Intersect the newly high original zeros with $`S_g`$. This restores $g$ and gives a set of size at most $`8M/\alpha`$ outside $v$ avoiding $A$, supported entirely on listed columns, with at most one bit per column. This set is nonempty, as the deletion includes $i$. Repeat, taking $A$ to be all previously used labels until its size exceeds $`\alpha k/(8M)`$. This gives at least $`\alpha^2 k/(64M^2)`$ disjoint repairs. All restrictions on the forbidden rows were imposed **after** the probability bound for $D$, with no attempt to predict their identities.

## Test on the array

For the complete grids use one bundle per component. For the sparse incidence use the given bundle of rows. At almost every regular pivotal deletion in [the example](array.md#actual-deficit), a row experiment cannot supply the indicated number of disjoint repairs. Forbid the listed rows of (1), which include all bundle rows, the horizontal probes and rows containing all the private bits. Only column probes can now restore the broken output. In every regular column its count is more than one below the export rank, so one addition cannot help. For the indicated number of repairs, a variant therefore needs at least $`c_0 s/M^2`$ irregular columns, for a fixed $`c_0\gt0`$, because an irregular column can supply at most $s$ distinct labels. Here the example uses $`s=\sqrt k/2`$, which changes constants only.

If $`cb`$ active variants for fixed $`c\gt0`$ have this many irregular columns then at least $`cc_0bs/(uM^2)`$ distinct columns must be irregular, since a column occurs on only $u$ lists. As in [the certificate estimate](covers.md#from-probes-to-deletion-certificates) the probability is at most $`\exp(-\Omega(bs/M^2))`$, using $`\sqrt{s}=u`$ and a choice cost $`O(\ln k)`$ per irregular column. This is $`\exp(-\omega(b\ln b))`$ since $`M^2=o(s/\ln b)`$. Divide by (2) and note that a regular pivotal deletion breaks only its own active variant, with at most $b$ such labels per variant. Thus failure of the repair condition independently certifies the logarithmic order for this example, even though it defeats several partition arguments.

## Scope

The test (13) applies to every increasing conjunction. If the support-cover assumption is replaced by a cover only of a zero certificate at deletion, we may still use (13) and (14). Restricting the restoring set to the covered part of the support is then unjustified. A formerly sufficient set of zeros need no longer witness failure when one of its bits is changed. The new high value may still depend on bits outside the certificate. For example at $`x=(1,0,0)`$ the function $`x_1\lor(x_2\land x_3)`$ has deletion certificate $`\{1,2\}`$ for the first bit, but a repair avoiding that bit requires both remaining labels. The support hypothesis in the disjoint repair conclusion is substantive.
