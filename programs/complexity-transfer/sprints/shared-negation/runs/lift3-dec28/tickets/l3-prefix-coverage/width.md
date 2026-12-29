# Price the full width with one shared part of each label

**STRESS · gadget · candidate.** For every instance of [exactly (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), with $`M=16P`$, $`m=M+2g`$, $`16\le g\le\ell=\log_2P`$, I get a deterministic positive binary circuit of size
```math
                    s=M^4\,2^{g+O(\sqrt\ell)}.                       \qquad (A)
```
This is $`P^{5+o(1)}`$ or smaller even at $`g=\lfloor\ell\rfloor`$. The matrix is fixed and satisfies all three global promises, the input is only its ordinary mask, and both answers are required at weights $M$ through $`M+g-1`$ and nullities $g$ through $`7g`$. The upper nullity and the interval suffice. The proof uses the following published ingredients.

* [WINDOW's joined tables](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md) and the [two one-sided coverage arguments](coverage.md).
* [WINDOW's packed guards](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md) and the related [PRIOR slot calculation](https://github.com/amcnamara/research-complexity/blob/3ed9605477ede542e173055fe981a94f85afb7f0/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/slots.md).
* [MERGE's affine table addition, equation (2)](https://github.com/amcnamara/research-complexity/blob/e2488cde874f5f95b55186d63201a9a51e646cd2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nullity-guards/labels.md#affine-addition-by-linear-projections).
* The complementary one-target guard in [the middle-mask reduction](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#one-right-side-instead-of-a-list).

The changes here are to allow the upper nullity to grow **with the actual count surplus**, trim by a guess specific to each anchor, and keep a common $g$-bit part of the labels. This removes the pair scan across those bits during redistribution. The sum calculation still needs the affine projection argument. The construction does not ask that a compressed row table reveal which auxiliary list or which label map is good.

## One trial at one anchor

Let $`n=2M`$, $`u=\lceil\log_2(n+2)\rceil`$, $`r=\lceil\sqrt{32u}\rceil`$, $`p=16u+1`$, $`H=4r`$. Take any fixed binary system with $n$ columns, $`O(n)`$ rows and one target. At anchor $a$ require only these two implications, with error at most $`2^{-8u}`$ per fixed required input for large orders.

1. At weight $a$ with nullity at most $H$, a positive must pass.
2. At weight $`y=a+e`$, $`0\le e\lt g`$, with nullity at most $`e+H`$, a negative must fail.

Below weight $a$ always give zero. All other answers are free. This trial costs $`M^3 2^{g+O(\sqrt\ell)}`$. Use $a$ random projected rows of the given system, and $p$ independent auxiliary lists with
```math
                 d=H+r+6
```
columns each. All random arrays have independent fair entries except for specified sharing. Take a common random linear map $J$ on the $`n+d`$ coordinates with $g$ output bits. Append to it each of $p$ independent linear maps $`Q_l`$ of $`v_0=d+2r+6`$ bits, forming labels $`(J,Q_l)`$ of length $`q=g+v_0`$.

For a given required mask, at a live prefix use $s$ for the actual count and $w$ for the guessed count as in [the coverage argument](coverage.md#exact-masks-need-no-good-labeling-for-inclusion). Its real rank $R$ before projection satisfies $`R\ge s-e-H`$. In the first $w$ equations, the images of a basis of those real columns together with the auxiliary columns are a uniform rectangle of size $`w\times(R+d)`$. With error at most $`4\cdot2^{-r^2}`$ its rank is at least $`\min(w,R+d)-r`$. Thus the kernel dimension is at most
```math
     s+d-\min(w,R+d)+r=\max(s-w+d,s-R)+r\le e+d+r.                \qquad (B)
```
The two deficits enter as a maximum. Adding them would lose another factor exponential in $g$. On an exact positive, the projected reals alone have rank at least $`w-H-r`$ outside the same rectangle error. Given that event, the probability that no auxiliary list is onto at that pair is at most $`2^{-6p}`$. There is no need for onto at an underestimated negative.

Condition on the column choices. For each kernel satisfying (B) the uniform map $J$ on that kernel has nullity at most $`d+2r`$ outside the same rectangle error, since $`e\lt g`$. A union bound covers all kernels, even though $J$ is shared. Now condition on $J$. At a given pair and list, each new suffix misses separation on the remaining kernel with probability at most $`2^{-6}`$ by union over nonzero vectors. The chance that all fail is at most $`2^{-6p}`$. These estimates use the marginal law of each rectangle before conditioning on its own rank. There are fewer than $`2^{2u}`$ pairs and $p$ lists. For example the union of errors is at most
```math
  2^{2u}(2p+2)\left(4\cdot 2^{-r^2}+2^{-6p}\right)\lt 2^{-8u}.
```
The same argument works for any fixed target. No trial needs to recognize its own success event.

## Positive implementation

Apply the update in [coverage](coverage.md) with AND over old label maps for each old list and AND over map decisions at the final test. Keep OR over old lists, source labels and choices of the new real and auxiliary coordinates in the prescribed order. More precisely, for each fixed old list and map OR the routed contributions to each destination bit, then intersect over old maps, then take the union over old lists. Initialize the empty prefix with all auxiliary words and zero real part. Enforce both count guards on every bit and require full source presence on every use. A final candidate for the target must come from a complete row on a fixed list, have zero auxiliary part and pass **all original equations of this call**. For each final map OR over those candidates before taking the AND over maps. This is all binary positive logic by ordinary trees, including the two-sign parity recurrence.

Three implementation details are needed for the stated cost.

**Addition.** For one old map and list, add the old named tables one term at a time. For presence project to labels, for a coordinate project to (label, coordinate value). In either projection of dimension $b$ use the following rule for subsets $X,Y$ represented by their indicators. For every binary linear form $f$ compute the two presence flags of its values on each set. Combine the two pairs of flags by the two-sign sum rule. At point $z$ return the AND over forms of the resulting flag at $`f(z)`$. If either set is empty, the zero form already rejects. Otherwise every true sum passes. For full affine inputs the sum is affine, so a point outside the sum is separated by a form constant there. Hence the output is exact for those inputs. For arbitrary smaller tables monotonicity keeps the output below that exact upper bound. The affine upper sets at successive additions are the full sums of the old named fibers, with the empty case allowed. They lie in their respective partial fibers. On the lower side every actual sum survives, including when extra flags are present.

The transforms cost $`O(b2^b)`$ gates each. Starting with point indicators at sign zero and zero at sign one, convert one index bit at a time from a point bit to a form bit. For new bit $c$ OR the old entries with point bit zero at sign $s$ and point bit one at sign $`s+c`$. Induction gives the two flags of the dot product on the processed coordinates. Reverse the roles with AND starting at the combined pairs and take sign zero after all bits. This tests all forms. Thus all coordinates together cost $`O((n+d)(q+1)2^q)`$ per sum. This reasoning only takes the affine hull inside an actual full affine upper set. Taking arbitrary per-equation closures at the last original check would be unsafe on a colliding label, as [the large negative](extreme.md#two-exact-lower-paths) shows.

**Routing.** For a complete sum requiring zero old auxiliary part, only position $i$ and the auxiliary part change in the inclusion. Both replacements $`\lambda,c`$ are enumerated. The first $g$ bits of the destination label are therefore the source head plus the fixed value $`J(\lambda e_i,c)`$ where $`e_i`$ is the real unit vector. Even if a map collides this rule preserves every true summand with the prescribed values. At a separating old map it is exact. Compute the new tail from the resulting row by two-sign linear forms, test all $`2^{v_0}`$ tail strings, and send each flag only on complete presence and success of the tests. A separating old map supplies the upper bound to every destination map. A true vector goes to all its new labels from every old map at the common list supplied by onto. The resulting cost per choice and pair of label maps is $`O((n+d)(q+1)2^{q+v_0})`$, counting OR trees too.

**Counts.** Keep one table collection per residue modulo $g$ at each prefix for the fixed anchor. The live counts lie in an integer interval of length at most $`g-1`$ by the two guards, so at most one per residue is live. For skip require the OR over $w$ of the destination residue of the conjunction of the two guards for current $w$ and previous $w$. For include require the mask bit and the analogous conjunction for current $`w\ge1`$ and previous $`w-1`$. Thus even across wraparound a dead source cannot be confused with another live count. The positive OR of the eligible count guards having a specified row bit gives both possible flags for each indexed coefficient or right side, one flag per value. At a live inclusion they are exact. This pays $`O(n^2)`$ per prefix across all residues for selecting the equation, with free fan-out to every use. On a dead branch gate all emitted flags. A final gate for total weight at least $a$ also suppresses smaller weights.

The $`O(gn)`$ collections have $`O(n)`$ names each, $`2^{d+1}`$ choices of $`\lambda,c`$, and at most a polynomial in $u$ for all other factors beside the label and coordinate counts. With $`q+v_0+d=g+O(\sqrt u)`$, this gives the claimed trial cost. Prefix thresholds, table initialization, count selects, all votes and $`O(n^2 2^q p)`$ final checks fit the bound. The two coverage arguments justify every gate on the required inputs even if earlier stored flags on a live undercount are incomplete.

## Trim by rank at the anchor

Return to $`[B\mid t]`$ and write $`R_*= \mathrm{rank}(B)`$. For a fixed mask of weight $y$ let $`\rho=\mathrm{rank}(B_T)`$, $`d_0=y-\rho`$ and $`d_1=R_*-\rho`$. This last number is the dimension of the row space of $B$ supported on the complementary mask. These are analytical variables. For each anchor $`M\le a\lt M+g`$ try every integer
```math
              M-7g\le b\le\min(a,R_*).
```
In particular $`b=\rho`$ is available at the true anchor. Use one complete trial including all the following internal choices, before amplification.

**Guard.** On the complementary mask the new weight lies in $`[M-g+1,M]`$. Use a fixed matrix whose kernel is the row space of $B$. Append $j$ independent fair rows with the target zero on the fixed part and $`e_1`$ on the appended rows. For each $b$ use all
```math
        R_*-b+r\le j\le R_*-(M-7g)+r .
```
There are $`O(g+r)`$ indices and the rows can be shared as prefixes. At each index take the OR of the one-anchor trials over the complementary weight interval. OR over these indices, then dualize the entire positive circuit onto $T$ by interchanging AND and OR and exchanging Boolean constants. This gives the complement of the OR on the complementary mask with no input negations.

* If $`\rho\ge b`$, then $`d_1\le j-r`$ throughout. At each $j$ a nonzero kernel vector survives with probability at most $`2^{-r}`$, and hitting the nonzero right side also costs at most $`2^{-r}`$ by union over the original space. Thus these are negative calls of nullity zero except for the stated errors and the guard passes with high probability.
* If $`\rho\le b-2r`$, then $`j=d_1-r`$ lies in the index range. Surjectivity there holds except with probability at most $`2^{-r}`$ by counting functionals. This gives a complementary positive of nullity $r$ at its true anchor. The guard fails with high probability regardless of all other calls.

**Target.** Append $`l=\max(0,a-b-r)`$ independent fair rows with zero right side to the original target problem. Take its one-anchor trial at $a$. At $`a=y`$, $`b=\rho`$, feasibility survives with probability at least $`1-2^{-r}`$. If $`l\gt0`$, the rows are onto on the homogeneous space of dimension $`d_0=l+r`$ except for this error, so a witness can be adjusted. With no rows nothing changes. In either successful case the resulting nullity is at most $r$.

On a negative, an anchor above the true weight gives zero unconditionally. At every lower or equal anchor whose guard is not required to fail, $`\rho\gt b-2r`$ gives
```math
                d_0-l\le y-a+3r .
```
The expected number of homogeneous solutions after the append is $`1+(2^{d_0}-1)2^{-l}`$. By Markov the chance that nullity exceeds $`y-a+4r`$ is at most $`2^{1-r}`$. Infeasibility persists. This is exactly the underestimated negative covered by (B). The indeterminate strip of the guard needs no other assumption.

Take the OR over anchor and guess of the AND of guard and target. There are only polynomially many choices in $u$ including all internal anchors. Conditional on an append reaching its required range, give the one-anchor trial fresh randomness. Equivalently sample every circuit in advance independently given the matrices. No step of the wiring observes the input for that choice. Union over the required events bounds the failure per fixed mask by $`u^{O(1)}(2^{1-r}+2^{-8u})=o(1)`$, eventually below $`1/16`$. This calculation never conditions a circuit on discovering that a guard really passed. Nor does it require independence among related guesses.

Finally take $`2n+1`$ independent copies of the whole decision and their positive majority. The error for any fixed required input is at most $`2^{-2n-1}`$. Union over all $`2^n`$ masks fixes one deterministic circuit. Including the $`O(n^2)`$ majority gates gives (A). This proves the supplier result on both signs for all sufficiently large orders, uniformly in the width. Any bounded initial orders can use the positive OR of upward cones of feasible masks, absorbed into the constant. No time bound for finding a good bank is assumed.
