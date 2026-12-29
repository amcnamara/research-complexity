# A linear pooled packing and a small minimum packing on the same decision

**Candidate · circuit.** On the fixed family at $`P^8`$ there is a single full separator in a fixed order with **both** properties below.

* Across **all** hard products, disjoint full positive drops with the minimum rule number only $`O(P/\ell)`$.
* Across long hard products even in $Z'$, disjoint full drops with the highest winning rule number $`\Omega(P)`$. The negative maximum equals the preceding positive label at every step, so the certified intervals coincide with the full ones.

Both counts are sharp up to constants by the ordinary product bound and the size of the word space for this circuit. The linear example is a special case of a width parameter giving $`\Theta(P/w)`$ pooled drops. A second full circuit on the same products confines the union to $`O(PG/\ell)`$ by [the projected construction](products.md#consequence). Thus pooling can improve the count of one path on an actual separator, yet this improvement is sensitive to redesign.

## The circuit

Use the [single projected branch](groups.md#size-with-one-actual-selector) of [the product example](products.md), the all-symbol release mark and the exact selector vector there. Use all unordered row pairs on outside links, each counted once, including pairs at the same end. Live bits are computed by OR and have no extra weight. There are $`N=\Theta(P)`$ fields. Use width $`w=4u\le w_0`$ with integer $`u\ge2`$. Take $`H=1+\lfloor N/w\rfloor`$ with leading zero padding. Choose $`c_0`$ sufficiently small in $`w_0`$ for the allocations below. In particular $w=8$ is available eventually.

First apply [the minimum obstruction](minima.md#transforming-an-arbitrary-source) to a full source, using no change in its small-capacity case. Let $`k_s,s_s`$ be the resulting count and size. Then route with that transformed source. For

```math
 f=\max(k_s,\lceil\log_2 H\rceil),\qquad
 k'=2+f,\qquad s'=s_s+O(P^{17/4}+k_s)
```

we get the full decision and the actual positive words on the branch are

```math
                           2^f+\lfloor R/w\rfloor                 \qquad (13)
```

where $R$ counts just the fields. There is no final unreported shift of (13). The [reviewed source](../l3-review-windows/review.md) costs $`O(P^6)`$ before transformation, so everything fits the literal cap eventually. Any source with (10) leaving $`P^5`$ room suffices too. At a saturated initial cap the conditional statement holds at every fixed degree above eight. A source with $`2^k=o(P)`$ still gives $`2^{k'}=o(P)`$ for growing $w$.

## Why the same circuit resists all full minima

The first two bits are $00,01,10$ in order. A disjoint packing can cross their two boundaries at most twice. With top and minimum in the same branch **every** positive of the comparison is in that branch. On each of $00,10$ the fallback uses precisely its own order with fixed padding. Thus [the transformed bound](minima.md) applies twice, even if there are negatives in earlier branches.

For $01$ use the projected analogue of the support-sampling proof. Within the guard the whole feasibility test is a fixed affine system with variables allowed by the selector fields. Use one variable per pair on each outside link, one per contact row and digit, one per unlinked tuple, the cycle and odd equations and (11). In particular the release marks and chosen grouping are unnecessary **in this system**. They were needed to compute it cheaply. Supported solutions are exactly what the positive and negative guard implications require.

At a positive top with $R$ enabled fields there is a nonempty solution space. Each positive below it in this branch missing at most $`d=\lfloor5\ell\rfloor`$ of its fields keeps at least $`2^{-d}`$ of the space, by at most $d$ consistent equations. Use a common list of $`P2^d`$ solutions as in the raw-port cover. The union bound still uses only $`2^P`$ raw words. OR their support tests on **positive** fields, and AND with the positive support guard. No negative below the top violates the upper mask. A negative failing the support guard is rejected directly, and the rest cannot contain any of these solutions. Including the support tests and the guard, cost is $`O(P^2 2^d+P^{17/4})\lt P^8`$ eventually. A hard comparison must therefore have some positive missing more than $d$ fields. Its minimum loses at least $`\lfloor(d+1)/w\rfloor=\Omega(\ell/w)`$ levels in (13). All such full intervals use the same $H-1$ integers, giving $`O(P/\ell)`$ disjoint drops. This proof grants arbitrary products with arbitrary probe placement and does not require the particular products below.

## Many consequential repair permissions

In each extra packed set take a skeleton cycle of length at least $`\rho t`$ for a fixed $`\rho\gt0`$, longer than the maximum old catalogue set. This follows by [the depth first tree argument](../l3-coupled-marginals/scores.md#the-product-its-probes-and-the-law), taking $`\rho\lt h/(h+\Delta)`$ sufficiently small and $C$ sufficiently large. Join its two incident links by an arc around each owner's socket cycle. Use two symbols along this ring. At each skeleton link distinguish one end. Use a swap of the two carried symbols at that socket and equality at the other, except that one swap is replaced by equality if needed for an odd number of swaps. Use equality on the rest of the ring. Each swap independently has one optional tuple carrying the zero pair instead. The other cycle coordinate at that socket is fixed to zero. Off the ring fix retained labels to zero and use the usual repetitions across omitted links outside $U$, zero at contacts.

Without any repair, odd coefficients on the two pairs force transmission of a unit symbol, swapped an odd number of times. With **any** single repair, taking it and propagating zero from it through all other constraints returns zero. Other enabled repairs may be ignored. Thus every repair is decisive when the others are absent. No old catalogue set sees the whole ring, and the paths it does see are soluble even with every repair absent. No use of exterior filler stars is needed.

At its skeleton link the two rows per end are the two different cycle pairs used by the ring. With no repair there are two disjoint two-row components, one for each symbol. With the repair one incidence joins the two components. Thus exactly $`\binom42-2=4`$ **new** positive pair coordinates appear. Only one end per link has an optional repair. No other field changes. The all-symbol marker stays false since there are unused symbols. The quartet survives the [positive projection](projection.md) even though the irrelevant aliases there disappear. All other outgoing links are handled by repetition or fixed contacts. Components on these extra pieces remain inside their respective catalogue sets, even on failure. All the guarded and old residual membership arguments continue to apply.

## Several paths using different overlapping products

Set aside $M$ hard factors, $M$ rings with just one possible repair each, and $M$ further rings with many repairs each, reducing the constant of $M$ if needed. The same owners and trial permissions can be used throughout. On each many-repair ring designate one permanent backup for the **path**, and
$`B=\lfloor c_2 t/u\rfloor=\Theta(t/u)`$
batches of $u$ other repairs each. Ensure $`B\ge1`$. Choose small fixed $`c_2`$ and then $`c_0`$ so every ring has room, including $u$ spare repairs for calibration on the first ring. By toggling zero through $u-1$ spare repairs before fixing substitutions, arrange

```math
                             R\bmod 4u\ \ge 4 .
```

Indeed the residues of the form $R+4i$ visit every multiple of four with the same remainder modulo four added. This choice is made once at the first all-high trial setting. It persists through deleting whole batches.

For each $`b=1,\ldots,B`$ fix one product. Batches of earlier numbers are off. At index $i$ of this product use the fresh hard trial $`F_i`$, its single-repair ring with wire $`a_i`$, and on its many-repair ring batch $b$ with wire $`z_i`$. Tie **every** later batch there, the backup and any active calibration repairs there to a common wire $`v_i`$. Absent repairs are constants. The block demands

```math
                     F_i\ \land\ a_i\ \land\ (v_i\lor z_i).
```

Both alternatives are consequential on this product. The all-high setting is positive, and all promised comparisons remain hard by fixing all three controls high. The entire Cartesian domain of designated trial rows, tops and retained columns with all control settings stays in $Z'$ by the ring and old free-boundary arguments. In particular the failure of a ring is a true physical negative, even if old local tests cannot see it.

Process $`i=1,\ldots,M`$. Leave trials at top, both $`a_i,v_i`$ high and save $`z_i=0`$. At that step the negative with only $`a_i`$ set low loses exactly four fields. By the residue condition it attains the **top label**, necessarily the negative maximum. Saving the batch loses $4u=w$ fields. Its label is exactly one smaller and is therefore a highest winning positive, however many other ways of winning there are. The tie rule favors this save. The raw positive after the last save of product $b$ is the raw starting positive of product $b+1$. All $BM$ intervals are consecutive singletons in the **same physical order**. Only the product wiring changes between paths.

One can permute which trial accompanies each ring on a path, and can instead associate a different subset of $M$ trials from a larger reserve, keeping every unused trial at the same top. Neither the weight calculation nor the hard comparison uses the identity of the accompanying trial. It is precisely the cheap witnesses inside different hard comparisons that do the work.

## Conditioning and scaling

For each of the $B$ deterministic paths,
$m=M$, $j=0$, $k=k'$, $`W=\alpha=1`$. The combined number of distinct charged integers is

```math
                  BM=\Theta(P/w),\qquad B=\Theta(X\ell/w).
```

No independent extraction probability is multiplied across paths. Use **one** law as in [the reserve calculation](products.md#distinct-paths-and-common-laws). Fix the single repair and the backup solution on each ring, ignoring even the calibration repairs. Use the same trial labels, contact completions and other touched symbols on all paths. The initial cost $`d_*\le a`$ includes all those choices and every ring. Every reached positive retains them. All $B$ prescribed products are evaluated, without selecting a random path, so all additional conditioning costs are zero. If instead selecting one particular path from a uniform random index, the price would be $`\log_2 B`$ bits. A negative probe carries no charge to the positive law.

For comparison within a single path, use $`j_*=k'-\lfloor\log_2 M\rfloor`$. Its $M+1$ consecutive words meet at most three bins of that depth. Pre-pin the ends to use a largest consecutive part. Then $`m+1\ge(M+1)/3`$, $`W=2^{-j_*}`$, $`\alpha=1`$, giving $`\Theta(2^{k'})`$ at that depth. This last observation can be due to leading zeros. The pooled count above uses no prefix weights.

* With the known full source, $w=8$ demonstrates the linear pooled count. This tests the whole family $`\Theta(P/w)`$, including $`w=\Theta(\sqrt\ell)`$ for the midpoint when allowed. At bounded $X$ every growing factor $`g=o(\ell)`$ over $`P/\ell`$ is realized in order by $`w=\Theta(\ell/g)`$ rounded to a multiple of four. These are implementation examples and do not raise the unrestricted lower bound.
* With a hypothetical growing-saving source and the stated size allowance, growing $`w\le w_0`$ still permits the indicated packing with sublinear word space. This includes the midpoint for bounded $X$. A linear packing cannot occur with $`2^{k'}=o(P)`$.
* On exactly these products switch the local width to $`w_0`$. All the numerical unions are now bounded **together** by $`O(PG/\ell)`$ even if the products are reselected within the class. When $G=o(g)$ this excludes the proposed factor $g$. At bounded $X$ there is no growing gain. Both widths use full deterministic decisions with their true gates, and the statements apply on every sufficiently large order and any subsequence satisfying the hypotheses.

The first failed premise for a universal lower bound from pooling is persistence of the **separation of labels**, even when the changes of projected permissions are genuine. The law, the probes and the ability to vary which tasks stay hard all persist. No conclusion about a different family of products outside the covered branch follows.
