# Paying for the folded readers when their signals differ

**Supervisor observation · tape2-dec27 · [source](../../../../../OBLIGATIONS.md).** The [independent review](../tickets/tape2-check-families/review.md) at `e90f2e3edd0f805007baaaa913fed958606c1247` establishes (5) and the separate pools at `9052aef181ea0b6a82273c66452fa5a5f94412b2`. Keep the obstruction. The following hand argument charges a particular mandatory part of those readers directly. It has no bearing on the soundness of a changed crossing state as a certificate of rejection. It adds no verdict to CHECK.

## Leave the calibration input alone

Use the exact [list and common progression](../tickets/tape2-source-folds/separation.md#choosing-the-progression) at the pin. Put $`B=N/2`$, $`Z=S\lceil\log_2 S\rceil`$, $`Q=2^{\lfloor(\log_2 Z)/2\rfloor-8}`$ and $`D=Q^2`$. Fix a selected reader with its own fixed fresh parameter $`g`$ and track count $`a`$. On the indicated sufficiently large lengths, take **any** planted $`Fy`$ and any $`Fz`$ agreeing with it on the first $`Q`$ logical slabs of the suffix. This fixes $`Q^3`$ suffix bits. Each reader uses the same logical sample, even with different packing. The [calibration](../tickets/tape2-source-folds/ports.md#the-fresh-strip-machine) succeeds on a planting and depends only on this sample. Thus the short failure branch cannot suppress the fresh transmissions on either run.

The [fixed-length field for each slab](../tickets/tape2-source-folds/sums.md) supplies exactly $`D/g^2`$ bits regardless of their values. The [implementation](../tickets/tape2-source-folds/separation.md#each-reader-can-also-add-a-fresh-test) packs $`ag`$ logical slabs into a block of $`gD`$ cells. Each bit, **including zero**, incurs a leftward crossing of each of its $`gD-1`$ internal edges. A step sends one such bit across one edge, so these are distinct post-marker moves. On each execution separately the count is

```math
\frac{B}{agD}\cdot ag\cdot\frac{D}{g^2}\cdot(gD-1)
=\frac{BD}{g}\left(1-\frac1{gD}\right)
\ge\frac{BZ}{2^{19}g}.
```

This uses $`2^{16}D\le Z\lt2^{18}D`$. Every run still pays its real preparation and $`2B`$ suffix read moves. The calculation needs neither agreement of the bit strings nor equality of return times. It concerns complete transmissions. It does not place the **first** disagreement late. The coefficient depends on $`g`$, which was chosen after the assigned budget. In particular this charge need not reach $`\lfloor c_T BZ\rfloor`$. It gives order $`BZ`$ for each member on this fixed progression. It gives no such constant uniformly over the countable family or the varying parameters on other lengths.

## A common choice of negatives

For a stand-alone comparison allow changes within the last $`33Z`$ suffix positions. These avoid the sample for large $`n`$ since $`Q^3+33Z=o(B)`$. There are at least $`2^{33Z}-2^{8Z}`$ genuine NO choices per seed by the original gate catalogue. Pick any one by a fixed rule. On the progression for radius $`33Z`$, all selected readers incur the charge above on both inputs, yet at most one passes the crossing test. This is compatible with pairwise disjoint passing pools.

The restriction can also be imposed in the [MOTION density construction](../tickets/tape2-motion-density/density.md#surviving-intervals) at `e9efbae3f45845c6f8d7b61633a777e0dafa87e2`. Before selecting intervals, delete every length-$`H`$ interval meeting the sample. This removes at most $`\lceil Q^3/H\rceil`$ intervals. Starting with at least $`B/(2H)`$ leaves at least $`B/(3H)`$ eventually. The conflict bound per pick is still $`O(t)`$, and $`m=\lceil32Z/H\rceil`$ picks remain possible since $`B/(Zt)\to\infty`$. The surviving patterns and all side conditions are unchanged. In the exceptional case use the last $`33Z`$ positions as above. Thus the direct charge can coexist with the original density conclusions **conditional on that argument**, with a new choice of partner and no change to the seed law. There is no need to condition the planting on a successful observation.

This resolves the cost of the mandatory broadcasts for this example only. Any use beyond it must exhibit the paid transitions even when the answers to the intermediate tests change. In particular the [separate input-position obstruction](../tickets/tape2-source-balance/balance.md) at `b415faa927c32b52cf0daea514b0f783e55312d8` does not assume these broadcasts. The general shared-pair question stays open.
