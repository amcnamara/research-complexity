# Dense backgrounds and sparse changes, at every scale

A stronger form of [the sparse test](buckets.md) handles an arbitrary fixed **dense** anchor at all distances, including the entire cone of changes on unknown sparse supports. It also gives one list for all comparison colorings in [the doubled-background test](doubled.md). The issue is that removing an estimated background gives signed values even at genuine endpoints. A maximum among many signed readings does not give the linear implication used in the sparse proof. Independent binary comparisons will suffice.

Use [the same real price](mass.md) and [the same meaning of compulsory](anchor.md#result-on-the-same-full-table). A representative's star entry must be positive at an actual winner of the endpoint. Throughout, start with any lift of size $a$ and list of width $b$ on the full table. Include every word at every vertex. A target passes our test if each positive coefficient in the selected payment, whose entry has compulsory zeros at every endpoint of some positive mixture giving that target, is constant across words at **every** vertex. Endpoints can vary by coefficient. There is no restriction on the interpolation drop.

## A sufficient condition on the target family

Fix $`p=\lceil\log_2 m\rceil`$ and distinct codes of $p$ signs for the labels. Write $`b_{jt}\in\{-1,1\}`$ for bit $t$ of label $j$. Specify $l$ partitions of the labels, each into at most $d$ classes. For partition $h$ specify arbitrary homogeneous **linear** readings $`P_{hj}(W)`$ for each label. Use the scores
```math
                    S_{hCt}=\sum_{j\in C} b_{jt}P_{hj}(W)
```
for a class $C$ of that partition. Finally fix $r$ nonnegative word functions vanishing at $`\ast`$.

Suppose each target's word loss is a sum of nonnegative multiples of these functions and the word losses of nonnegative triple masses assigned to the partitions. These assignments can vary arbitrarily with the target. Let $`u_{hj}`$ be the incidence of $j$ in the masses assigned to $h$. Require for each used label and every bit, at the target only,
```math
               b_{jt} S_{hCt}\ge u_{hj}\gt0
                          \qquad(j\in C).                             \qquad (1)
```
At most one label per class can be used in a partition since any two distinct labels disagree on a bit. In particular every assigned triple uses three classes.

**Claim.** There is a single refit passing the test for all these targets. The full costs are at most
```math
 \begin{aligned}
      a'&=a+2ldp,\\[0pt]
      b'&=2b+r+l\left(2dp+2p\binom m2+\binom d3\right).
 \end{aligned}                                                       \qquad (2)
```
The full table remains exact even at readings satisfying none of the hypotheses about the targets.

### The products

Add to the original body a segment for each score with endpoints scoring $`\pm S_{hCt}`$. Use product lifts for the Minkowski sum. Keep every decomposition for the proof. In the actual table fix one per serving vertex, the same over words. A choice $`\sigma`$ at a bit has deficit $`|S|-\sigma S`$. At a winning vertex it must satisfy $`\sigma S=|S|`$, with **both signs allowed at zero**.

On untargeted rows pay the old table unchanged and every bit deficit by its own representative indicator. On target rows turn the old list off and pay the old deficit by a duplicate using its star entries at every word. Take any one valid assignment per reading. Use the $r$ fixed word functions as given, and their prescribed nonnegative coefficients. The remaining terms pay the assigned losses plus the bit deficits.

Suppress $h$ in the notation. Decode the selected signs of each class as a label in that class, taking any member if the signs fail to encode such a label. Use $`r_j`$ for the resulting representative of the class of $j$. Pay one product per triple of classes using the total assigned mass on those classes times the monochromatic indicator of their three representatives. Set this indicator to zero at $`\ast`$.

For each physical pair $`j\lt k`$ write $`w_{jk}`$ for its assigned mass. Use the two cut corrections of [the sparse proof](buckets.md#routing-and-correcting-the-words), now split by bit. With $`d_x`$ the cut bit, zero for $`\ast`$, define
```math
       L_j=d_x(r_j,r_k)-d_x(j,r_k),\qquad
       L_k=d_x(j,r_k)-d_x(j,k).
```
For $`v=j,k`$ put $`I_v=\{t:\sigma_{Ct}\ne b_{vt}\}`$ in its class $C$. For each $v$ and each bit $t$ use one product with coefficient $`w_{jk}`$ and column value
```math
 \begin{cases}
   (1+1_{t=\min I_v}L_v)/2,&t\in I_v,\\[0pt]
   0,&t\notin I_v .
 \end{cases}                                                         \qquad (3)
```
This is nonnegative. If $`I_v`$ is empty then $`r_v=v`$ and $`L_v=0`$. Otherwise the signed change has been included exactly once. Summing the cut corrections recovers the true losses. The extra amount is $`\sum_j u_j |I_j|`$ by the factor two in the incidence formula.

Use the two representative indicators at each bit again. For its two possible signs $`\sigma`$ take as their coefficients
```math
                  |S_{Ct}|-\sigma S_{Ct}-
                         \sum_{j\in C:\ b_{jt}\ne\sigma}u_j .
```
At most one positive term is subtracted and then $`|S|-\sigma S=2|S|\ge 2u_j`$. This recovers the deficits at all columns including the zero word and every strict loser.

### Endpoint test

Every word-dependent entry paid on the target with a positive star value somewhere must be of form (3). A compulsory zero for that entry at an endpoint implies that a bit missing $v$ is maximizing there, so $`b_{vt} S_{Ct}\le0`$ at that endpoint. This is the **same linear inequality** at all endpoints for this particular entry. It contradicts (1) at their mixture. This proves (2), including for hidden laws that have different descriptions of identical pairs. The target hypothesis need hold for only one assignment per reading.

## All mixtures of an arbitrary fixed anchor with sparse laws

Fix a genuine unit anchor $z$, and $`3\le s\le m`$. Simultaneously take all
```math
                         Y=\beta z+V,\qquad \beta\ge0,
```
where $V$ is any genuine law on at most $s$ positive labels, of any mass. The pure anchor and zero are included. Use
```math
      d=18s,\qquad l=\lceil 4(s+5)\log_2 m\rceil,\qquad r=1.
```
A single word function $`U_z`$ suffices. The bounds are $`a+O(s^2\log^2 m)`$ and
```math
                 2b+O\left(sm^2\log^2 m+s^4\log m\right).             \qquad (4)
```
Thus for any fixed $`\beta_0\in(0,3/4)`$ the overhead for $`s\le m^{3/4-\beta_0}`$ is below $`m^3/\log^c m`$ for every fixed $c$ at large sizes. No step requires knowing the scale before designing the witness.

If the anchor uses at most $`2s`$ labels, the combined support has at most $`3s`$ labels. Use the original incidences as $`P_{hj}`$ and the isolation argument of [the sparse proof](buckets.md#price), extending the support only to $`\min(3s,m)`$ if needed. For clarity, one can take the identity partition if $`d\ge m`$. Each triple then has a partition in which the score at each used class comes solely from that label, proving (1).

Otherwise, with each independent random assignment to $d$ classes, choose a uniform measuring label $`i_h`$ of positive incidence in $z$. Fix linear readings
```math
              P_{hj}(Y)=p_j(Y)-
                       \frac{p_{i_h}(Y)}{p_{i_h}(z)}p_j(z).
```
For any proposed moving support $S$ of size at most $s$ and any triple therein, the measuring label avoids $S$ with probability at least $`1/2`$. Independently each of the three labels is alone in its class within $S$ simultaneously with probability at least $`1-3s/d\ge1/2`$. There are at most $`m^{s+3}`$ such tests after extending to size $s$. The probability that any test has no successful assignment is at most $`m^{s+3}(3/4)^l\lt1`$. Fix a successful family once. On a partition used for an assigned triple the scalar in the fraction is exactly $`\beta`$, so the readings are $`p_j(V)`$ and (1) follows. On other prices these readings can be negative. The bit proof needs no sign assumption there.

All bounds concern exact real size. No precision or uniform generation bound for this family or the initial witness is claimed. [The doubled test and checks](doubled.md) give a version with a varying dense background.
