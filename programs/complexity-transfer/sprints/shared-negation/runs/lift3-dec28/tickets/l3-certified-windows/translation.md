# One hard bin would force a whole linear range of hard bins

**Stronger alternative at the reviewed order.** Keep [the fixed comparison](plateaus.md#fixed-decision-and-quantifiers) and $`p=\lfloor R/7\rfloor`$ of [the reviewed full circuit](cuts.md). Keep the whole [changing-control installation](controls.md), with its common fixed positive and zero pins, independent permission ports and arbitrary exterior padding containing the zero star at every unused vertex. Include its two generated closures $`U_*,V_*`$. Assume the used vertex fraction is a sufficiently small **fixed** constant as allowed in [the core construction](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) and [the three-control placement](../l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep). Constants may depend on the fixed grouping bound $b$. Apply the three lower premises only as in [the original comparison](plateaus.md#fixed-decision-and-quantifiers).

Let $`K_0=P^8`$. Suppose a bin $[l,h]$ of $w=h-l+1=o(P)$ labels needs more than $`K_0`$ positive gates to separate the indicated tails on $`U_*,V_*`$. This also follows if it does so on any subsets, including just residual tasks. Then the following statements hold on the **same physical host and order**.

1. Every bin of length $w$ in one fixed interval of $`\Omega(P)`$ labels is hard at $`K_0-O(P^2)`$. This already holds on residual words using **only prefix padding**. If the original hard comparison itself used only canonical prefix words, take the exact threshold $`K_0`$.
2. If $w$ is at most [the small-trial width](cuts.md#clipping-local-affine-tests-with-varying-exterior-rank), every bin of length $w+1$ in that interval is hard at $`K_0/4`$ on the very same **one large task** selected from $`C_R,C_L,Q`$, with all other tasks fixed to select it. This replaces an $O(P)$-fold loss for separate tests of the [isolated projections](controls.md#pricing-two-ways-of-replacing-a-factor) by a variable padding prefix. The new receiving task includes that prefix and uses actual direct permissions.
3. Consequently the respective certified packings in the full residual have size $`\Omega(P/w)`$ at the indicated thresholds, by taking consecutive bins. The same conclusions hold with any larger fixed exponent replacing eight. At eight there is a difference between a lower bound against circuits of size at most $`P^8-O(P^2)`$ and one at the literal cap. Here all packings are for this **specific order** and the original decision size is $`O(P^6)`$, far below all three comparison prices.

## Restoring a fixed template

Use a positive test $D$ detecting any forbidden one and an AND $A$ of all compulsory ones. On the two generated closures, return $`D\lor(A\land B)`$ where $B$ is the in-template calculation. A covered positive has all compulsory ones, and a covered negative has no forbidden one. When $D=0$ and $A=1$ the word is exactly a member of the installation cube. In particular no density or representativeness of canonical inputs is needed. For a test needed only on a bin one can use the two raw rank cuts to force zero below and one above. This costs $`O(P^2)`$ in all.

Split vertices into active and exterior. All incidences from active vertices to the exterior are fixed zero on the active side. In any group, the active and exterior lists therefore factor. At internal edges between them the exterior simply imposes zero at its endpoint. The compulsory zero stars permit this. At crossing edges no match between groups has yet been imposed. The active lists are nonempty by the omitted-stem argument, since a group has at most $b$ vertices. Dimensions add on Cartesian products of nonempty lists after affine hull. Thus on these exact words

```math
                 R=r(x)+d(y),\qquad 0\le r(x)\le F ,
                                                                    \qquad (14)
```

where $x$ denotes active permissions and $y$ exterior ports. Take $F=4$ times the number of active vertices. Both counts have positive thresholds in $`O(P^2)`$ including every constant-size group computation. For example $r$ uses just zero-star exterior, and $d$ uses the exterior factors alone. These threshold circuits can take arbitrary increasing extensions outside the template by the same local enumerations.

There are $`N=\Omega(P)`$ independent unit changes available in $d$. Use crossing incidences at exterior vertices, turning on the star with just that incidence one. No active vertex is changed. Every such star can occur with all local internal edges zero. With any subset turned on the affine hull is supported on those incidences and contains zero and their unit vectors, hence has dimension exactly their count. Different incidences at one vertex work too. There are at least $v/b$ crossing incidences by connectivity and bounded group size. Removing the active ends costs at most $F$. Take the active fraction sufficiently small for $`N\ge 4F`$ and $`N-F=\Omega(P)`$. Choose a fixed prefix of these switches as a function of its length. The logical value is independent of this length at every permission setting. All resulting words remain in the reviewed residual by the long stem. The earlier common-vector compensation can still be used on the supplying side. The receiving prefix needs only this one rank.

## Moving a whole comparison

Write $a=7l$ and $z=7(h+1)-1$. For a proposed new start $l'$ put $a'=7l'$ and $z'=a'+z-a$. Take any start with $`a'\ge F`$ and $`z'\le N`$. There are linearly many consecutive such starts, with room also for length $w+1$ by leaving seven further ranks. Keep the active input. Supply the new prefix length

```math
           j=\min\{N,\max\{0,d+a'-a\}\}.                            \qquad (15)
```

Its $i$-th bit for $`1\le i\le N`$ is exactly $`[d\ge i+a-a']`$, with constant answers outside the range. On a word with $`a\le R\le z`$, the unclipped value is $R-r+a'-a$, between $a'-F$ and $z'$. Hence all these words move to the new bin with their required sign unchanged. The cost of (15) including all new ports is $`O(P^2)`$, with just wires after computing $d$. This is one substitution into one proposed positive circuit, even when true and false inputs have very different amounts of slack.

A cheap tail separator at the new location would now give the old one with the stated additive cost by the two guards and the template test. This proves statement 1. On a comparison consisting of canonical prefix words alone, each bit of (15) is just a constant or a single old prefix wire. For $`R\ge a`$ the new rank is still at least $a'$, since upper saturation gives rank at least $N$. For $`R\le z`$ the new rank is at most $z'$, since lower saturation gives rank at most $F$. Thus both tails transfer directly at **zero additional gates**, even if their inputs are far outside the tested band. This gives the literal-price version. It is not inferred for all of $`U_*,V_*`$.

## Keep only one control

For each large task $B$ use the projection and functional of [the unit observation](controls.md#observing-a-unit-even-when-its-wire-is-internal). For each group keep the coordinates on crossing edges internal to the task, excluding its demand edge. At the supplied permissions define $`\rho_B`$ as the sum of dimensions of these images using **only the isolated task equations** in each group, with demand free. At the actual whole installation let $`r_B`$ be the sum using the actual group hulls. All the isolated equations are homogeneous. On exact words,

```math
               0\le \rho_B-r_B\le1.                               \qquad (16)
```

Indeed all constraints outside this task are independent of it except for one demand edge. A crossing demand does not have to match inside any group. An internal demand is in a single group. Its exterior permits a nonempty affine set of bits. Matching that bit removes at most one dimension from the local task solution space before projection, and hence also from its projected image. The coupled space is nonempty by the omitted stem. Extra exterior stars cannot create a second interface because the used incidence pins are unchanged. Taking the affine hull commutes with projection. For each compatible demand the exterior can be completed independently of the other task coordinates. These facts justify the dimension comparison even with nonaffine lists on the unused vertices.

At the receiver, fix the other tasks so that the output is exactly $B$. For $`C_R`$ take $`C_L`$ at bottom. For $`C_L`$ or $Q$ take $`C_R`$ at bottom and every other required left task at top. In the exterior of $B$ a demand of one can be met along the designated branch. A demand of zero can be met **locally** in every group by omitting an equality outside the group, using zeros beyond the omission. Thus even an internal demand leaves both bits free at its group in this receiver. The received rank with padding prefix $j$ is exactly

```math
                        R'=\rho_B+c_B+j,\qquad 0\le c_B\le F .      \qquad (17)
```

For detail, first remove unused exterior vertices by (14). On active groups the lists are affine. The projection onto the task coordinates has dimension given by $`\rho_B`$ since each local demand is available. The remaining dimension counts differences with zero projected coordinates. Such differences have demand zero by the fixed functional proved in [the observation](controls.md#observing-a-unit-even-when-its-wire-is-internal). They therefore produce only differences in the fixed exterior with demand zero. Conversely each such exterior difference extends by all task bits zero. A crossing demand coordinate on the task side adds no dimension since it too is determined. These dimensions are independent of the permissions. This proves (17), and also $`\rho_B+c_B\le F`$ by the active dimension bound.

Return to the original exact input. The thresholds of $`d_B=R-r_B`$ cost $`O(P^2)`$ positively by [the kernel calculation](controls.md#pricing-two-ways-of-replacing-a-factor), with all unused groups contributing their full ranks. To use a proposed new bin of length $w+1$ starting at $l'$ take $`F\le a'`$ and $`z'+7\le N`$. Supply the unchanged permissions of $B$ to the isolated receiver and use

```math
            j=\min\{N,\max\{0,d_B+a'-a-c_B\}\}.
```

On the old bin the unclipped value is $`R-r_B+a'-a-c_B`$, at least $`a'-(\rho_B+c_B)\ge0`$ and at most $z'$. By (16) and (17), $`R'=R+a'-a+(\rho_B-r_B)`$ lies in $[a',z'+1]$. Thus one new tail test recovers the actual success bit of $B$ throughout the old bin. Off the old bin it is masked.

If **each** of the three tasks has even one such bin at cost at most $`K_0/4`$, choose the starts separately. Evaluate all three corresponding circuits and use the [paid small-trial tests](controls.md#pricing-two-ways-of-replacing-a-factor) in the conjunction and disjunction (8). On a positive there is a witnessing term, on a negative each term has a failed task. This uses $`3K_0/4+O(P^3)\lt K_0`$ including all guards. The contradiction proves statement 2 with a common task for **every** such start.

## The converse price

Use the same application with one such cheap bin per large task. At every original short bin $[l,h]$ the substitution changes only the thresholds for $j$. For one decision select the actual old bin $`\lfloor p/w\rfloor`$ by the raw rank cuts, using $`\ell-\log_2 w+O(1)`$ NOTs. For each position of each prefix, OR the conjunction of each bin flag with the appropriate shifted threshold for that bin. This costs $`O(P^2)`$ total for the three prefixes. Each of the three receiving circuits is bought **once**, even if the bin starts differ. The small tests cost $`O(P^3)`$ jointly, gated by the same flags. The template guards complete both generated closures with literal total price at most $`3K_0/4+O(P^3)`$. The same one-copy use of (15) works at a single supplying price $`K_0-O(P^2)`$ with enough slack for the specified overhead and no small tests.

Thus in this fixed placement a single cheap bin on each large task can solve every bin. Otherwise a single task has a linear range of hard bins at the stated price. At $w$ of order $`\sqrt\ell`$ this exchanges the two midpoint scales. At $w$ of order $`\ell`$ the upper reaches the endpoint, and a fixed $w$ tests linear packing. Sublogarithmic diverging $w$ give gains $`\log_2 w-O(1)`$ above and $`\log_2(\ell/w)-O(1)`$ below on their respective alternatives. All prices use a fixed degree independent of the saving. These are restrictions and implications, including along subsequences. An arbitrary positive raw test of one such bin has not been constructed. Nor must a new circuit preserve the reviewed order.
