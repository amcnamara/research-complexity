# The same transfer with zero second fields

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The [whole-grid implication](routing.md) at `80dcc5e8a65493cba6c17a979340119d3ab755b9` also holds with **every target second field fixed to zero**, if literal copies and complements of source bits are allowed. Use the same
```math
 D=4+6\nu(s)+\nu(s(s-1)),\quad d=\lceil\sqrt{D}\rceil,\quad
 R=512sd,\quad b\le W-64\lceil\log_2(3R)\rceil .
```
Every bit appears $`4D`$ times up to complement. All images have the fixed positive mass and singleton vector of the two-layer base. Distinct names of the same source array now give **distinct decoded** images with the same common readings. This retains the whole signed problem after removing target cancellations.

Use separate copies of the routing addresses for the two unsigned sides of each source word, negating the trade on the second. For the same side reuse each endpoint across the same occurrences as in [routing](routing.md#routing). Add one separate twin of every endpoint including every companion filler. A twin has the same cut membership on the common cube. Allocate the balanced halves after reserving all these endpoints. In detail there are at most $`264sd`$ nonfiller addresses after both duplications. Enlarging the positive axis classes to even sizes at least four and supplying negative copies takes at most $`528sd+8(3s+2)`$ nonfillers including the original markers, plus two spare markers if needed. This leaves enough of the $`3R`$ labels for all $`264sd`$ companion fillers and a core of at least $`R+2`$, with the companions inside it. Use the same normalized counts for the actual core size. Cross the halves as before. The twins need agree only on the common cube.

On a physical edge $`a c`$ of the original routing for one side, let $`B_{ac}`$ be the new base entry. Its low bits are zero through the entire copied field. Write $`t=2^b`$, $y$ for the unsigned source side and $`d_0=2^j`$ for its shift. Increasing by $`y d_0`$ uses ordinary copies. A decrease uses
```math
           (B_{ac}-t d_0)+(t-1-y)d_0=B_{ac}-y d_0-d_0 .
```
The first summand is a positive constant with zeros in the copied range, and the second uses only complements. To pay the fixed extra decrease, write $`a',c'`$ for the twins. Make constant changes $`-d_0`$ on $`a'c'`$ and $`+d_0`$ on each of $`ac',a'c`$. Together with the extra decrease this gives
```math
            -d_0(e_{ac}+e_{a'c'}-e_{ac'}-e_{a'c}).
```
This fixed adjustment has zero row sums. Its loss on the common cube is zero because the endpoint indicators agree with their twins. Each extra edge identifies its original edge by forgetting the twin flags. There are no conflicting writes. All resulting pair changes including the offset have magnitude at most $`s^2 2^b`$, so the same radius and width bounds apply. In particular every physical pair stays positive and every other cut has strictly positive loss.

The common polynomial is unchanged for **every** source name. Thus the same genuine inverse, free-gap equivalence, common winner and strict comparisons apply. Each source bit is copied or complemented on exactly four edges per power occurrence. A source difference in any bit therefore changes some unsigned target value and Hamming distances multiply by exactly $`4D`$. The same positive-shift rescaling and substitution by equations apply, including arbitrary real lifts. Both variants generate the substitution in polynomial time with mask size $`O(s\sqrt{\log s})`$ in general and $`O(s)`$ for powers of two.

The [canonical four-cycle construction](../../reports/2027-01-02-canonical.md#scope-and-parameters) at `d0926c5c4ef42eeb1013500c97093287f53984a5` has vertex-disjoint varying cycles at a larger mask size. Here varying cycles can share vertices. No full-support higher marginal guarantee is needed or claimed.

Run `python3 -B twins.py`. [The integer checks](twins.py) use the disjoint address check of [routing.py](routing.py). Over five sizes they check both sides and all fixed offsets on 12,168 power occurrences, including exact zero row sums and Hamming dilation. [Twins.lean](Twins.lean) checks the complement identity, the twin cancellation and scalar shift distributivity at trust zero. The arrangement, resource bounds and full implication remain hand proofs.
