# One list over all doubled comparison laws

Use the [signed reading construction](bits.md) on a full real triple witness of costs $`a,b`$. The test is whether any entry forced to zero by winning star columns at all endpoints can have a positive coefficient at their mixture and also **distinguish words at some vertex**. This note covers the simultaneous comparison colors, their arbitrary positive mixtures and changes on unknown sparse supports, at all scales. We may pay on a different law representing the identical pairs.

## A fixed part in every comparison

Use [the actual comparison lists](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/cells.md#5-a-slack-table-close-in-mean-to-monochromatic-triples), [the repair](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/packing-correction.md) and [the review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-packing/review.md) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf`. Keep the two reserved triples $`t_0,t_1`$, the test banks and chain $J$ fixed. Use every coloring $x$ of the remaining bank labels, with the prescribed mixed padding on the reserved triples. Write $B$ for the six reserved labels in this note, $`F=[m]\setminus B`$ and $`\bar t`$ for the uniform law on the bank test triples. The doubled backgrounds are
```math
                            Z_x=2J+t_0+\mu_x .
```
All equalities of laws below are equalities of **pair readings**. For every $x$ one has
```math
             Z_x=Z+R_x,\qquad Z=2J+\tfrac1{12}\bar t,                 \qquad (1)
```
where $`R_x`$ is nonnegative and every atom of it uses at most one label of $F$.

Indeed for each bank test triple $e$ put one $`t_0`$ alongside its length-twelve list, then average with divisor twelve times the number of test triples. When $e$ is mixed it is already present. For an all-one $e$ the list contains the six inner corners between $`t_0`$ and $e$. Add the available $`t_0`$. Replace the four even corners by the four odd corners. Both collections have identical pairs because any two choices of endpoints determine the parity completion uniquely. This leaves $e$ once and two copies of each of the three corners with one label from $e$. When $e$ is all zero, first do this between $`t_0`$ and $`t_1`$, then use the resulting $`t_1`$ between $`t_1`$ and $e$. All leftover terms and padding have at most one free label. This proves (1).

This exchange uses the extra $`t_0`$ in the comparison. The two copies of $J$ are kept intact. The identity does not replace the doubled test by a single-background residual estimate. That estimate misses a background deficit.

## Simultaneous scope

Cover all genuine targets
```math
          Y=\sum_x \beta_x Z_x+V,\qquad \beta_x\ge0 ,
```
where $V$ is any nonnegative triple law using at most $s$ positive labels anywhere, including the reserved labels. In fact one can allow arbitrary additional mass on triples meeting $B$ when it has at most **one** free label per atom. When $s$ is fixed this includes all segments from any mixture of corrected comparison laws to any triple and every positive scaling of those segments. Both parity descriptions at the same pair readings are included.

Use as fixed nonnegative word functions the loss of $Z$, and the losses of **all** triples touching $B$. There are at most $`1+6\binom{m-1}{2}`$ of them. They pay the whole background by (1), with $`\beta=\sum_x\beta_x`$, as well as the moving atoms meeting $B$. It remains to pay the part of $V$ on $F$. The issue is to read its incidences despite the absence of $x$, the laws and the scales in the observations.

Write $`p^F_j`$ for half the incident sum using pairs wholly in $F$, zero at other labels. Let $`I=\{i:p^F_i(Z)\gt0\}`$. If $`|I|\gt2s`$, use the family in [the fixed-anchor proof](bits.md#all-mixtures-of-an-arbitrary-fixed-anchor-with-sparse-laws), selecting measuring labels from $I$, and use the linear readings
```math
       P_{hj}(Y)=p^F_j(Y)-
                   \frac{p^F_{i_h}(Y)}{p^F_{i_h}(Z)}p^F_j(Z).
```
A measuring label outside the support of $V$ gives the exact scalar $`\beta`$, since every $`R_x`$ has zero free-pair entries. Consequently $`P_{hj}=p^F_j(V)`$. These are nonnegative and supported on the at most $s$ moving labels. They dominate all the required incidences, even if a moving triple meeting $B$ also contributes a free pair. For every moving triple on $F$ use a partition with a clean measuring label and isolation from the other moving labels. This proves the bit margins in (1) of [the signed construction](bits.md#a-sufficient-condition-on-the-target-family).

If $`|I|\le 2s`$, use $`P_{hj}=p^F_j(Y)`$ and isolate each required triple from the union of $I$ and the moving support. There are at most $`3s`$ labels in the union and the same bounds on the number of maps and classes suffice. In both cases the costs are at most
```math
      a+O(s^2\log^2 m),\qquad
      2b+O(sm^2\log^2 m+s^4\log m).
```
As before there is **no** increase from compulsory star zeros carrying a word difference at these targets. The list pays the whole table, including prices outside the test. For $`V=0`$ alone the fixed word functions suffice in addition to the old list and its star duplicate, without any new lift inequalities. More generally a sum of a fixed finite set of other comparison families can use separate word lists for their own backgrounds when no moving terms are needed. This does not assert simultaneous control over arbitrary choices of new chains at the same price.

## Checks

[bits.py](bits.py) checks all 64 comparison colorings for two test labels per bank with a one-step chain. There were 47 distinct profiles. The fixed free-pair reading, restored unit per test triple and residual support were exact. It checks bit corrections on all 66,560 columns for three pairs of labels and two bits per class, including invalid codes, a clean measurement with either scale $`10^{40}`$ times the other and a genuine endpoint giving a negative derived incidence. [Bits.lean](Bits.lean) checks the signed endpoint obstruction, unused deficit, first wrong bit accounting and clean measurement. All four reports contain only `propext`, `Classical.choice` and `Quot.sound`. The simultaneous conclusions and counting argument are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words
python3 -B "$d/bits.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Bits.lean")
```
