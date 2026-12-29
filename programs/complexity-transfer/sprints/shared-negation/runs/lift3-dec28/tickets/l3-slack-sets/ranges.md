# A limit on spreading uncertainty among the groups

The reservation step has a tempting further objective. Arrange that at most a few groups can have large uncertainty, then use narrow weight tests in each of the others. The following obstruction allows **unlimited numbers** of probes and arbitrary early NOT producers. It concerns certified ranges on the actual branches.

## Guard restriction

Use [the actual raw intervals](branches.md) at width $u$ with the vertex ordering of [the reserve construction](reserve.md), so $`g=Cu`$. For each live color keep a list of probes, for example conjuncts still required after some positive disqualifications. Assume the following for positives in $`Z^\dagger`$.

1. On increasing inputs with the same NOT record, rank and live vector, any probe still required at the end was required at the start. Each probe keeps the same group labels. A fixed menu with removal by actual acceptance OR wires has this property. New probes activated by a positive membership flag need not have it.
2. There is a required probe on every such positive for every live color. An alternative using only negative coverage is given below.
3. For each required probe call some groups exterior and give it both exact input signs there through the actual circuit. At fixed record the exterior labels are fixed. For the hidden groups, with at most $`r_0`$ exceptions, the probe is certified on a range of at most $`h+1`$ possible consecutive weights per group. More precisely, on two comparable positives with the data in part 1 fixed and that probe required on both, at most $`r_0`$ hidden groups may have a weight difference exceeding $h$. The exceptional groups may depend on the two words. This condition holds, for example, with a fixed reassigned cap and slack in $`[0,h]`$ off the exceptional groups. A cap decoded one-hot by positive gates cannot change between the two valid calls. A bound on the size of a set of possible values with arbitrarily large gaps is a different condition.

For

```math
 D_0=(r_0+1)(h+1)\le u/2
```

every implementation with $k$ NOTs satisfies

```math
 k\ge\ell-\log_2 D_0-O_C(1).                                    \qquad (19)
```

The conclusion also holds with just the negative sign in all three premises. In particular the bound is independent of the degree, of the duplication or sharing of probes, and of the number of literals a probe reads.

## Two signs with the same count data

Use [the placement](host.md) for two columns $`1,0`$ with target one in one dimension. Request both switches in the same eligible group. Use settings $`(1,0)`$ and $`(0,1)`$ for opposite signs. For every common choice of padding the two words have identical raw counts in every group, all live vectors and choices, and identical earlier ranks by (4). All are in $`Z^\dagger`$. Even actual inputs outside the one chosen group agree between the paired signs.

Here take the tree of size equal to the component cutoff plus three, and keep the protected zero neighbors. Apart from $`O(P/\ell)`$ sites, all vertices are unused with zero star mandatory and the other fifteen optional. By choosing the constant in $`u\le c_C\ell`$ small enough, **each** group has at least $`P/(2g)`$ such optional ports. Indeed by the vertex ordering at most $`n_i/16+2`$ mandatory zeros occur in it, and even all the excluded sites taken together use at most $`n_i/4`$ of its ports. Reserve $`\lfloor P/(4g)\rfloor`$ optional ports per group. Use other optional ports first to raise the common weight to the least multiple of $u$ at least $`P/4`$.

Take $`\lfloor P/(32u)\rfloor`$ successive buckets. In each keep the live vector equal to the missing counts at its bottom. Use $`\lfloor (u-1)/D_0\rfloor`$ consecutive segments of $`D_0`$ additions. Each segment makes $`h+1`$ additions in each of $`r_0+1`$ distinct groups. Cycle through the groups, continuing across segments and buckets. At most $`P/(32g)+h+1`$ reserved ports per group are needed since the chunks of $`h+1`$ additions are balanced to within one chunk. Fill any gaps to the next bottom with unreserved optional ports. Their total capacity after the initial raise exceeds $`P/32`$ for large orders. The two resulting chains have the same group counts at every step. Every segment is entirely within one live vector's original short interval, starting with the bottom vector or a word at which it remains live.

At the end of a positive segment take any required probe for that vector. If the NOT record has not dropped, this probe was also required at the start. No raised port can be exterior. Indeed its complementary output would have decreased, impossible for a gate at equal record on comparable inputs. Thus all $`r_0+1`$ changed groups are hidden and all exceed the certified variation. This contradiction forces a strict lexicographic drop. Counting the segments by [the record argument](masks.md#a-menu-fixed-by-the-record) gives (19). The negative-chain proof is identical.

If positive coverage in part 2 is omitted, it suffices that some probe is required for each negative at each live color, and that **nonemptiness** for this color depends only on the shared counts and earlier ranks listed above. Then the matched positive has a probe too. This allows completely different actual NOT records on the two signs. Without either nonemptiness on positives or a condition transferring it, the argument fails. For example, on these paired words the first switch itself could disqualify everything on positives. When the ranges are certified on negatives directly no such transfer is needed.

## Consequences

The class cannot attain $`\ell-\log_2 u+O(1)`$ when $`D_0=o(u)`$, even on a subsequence. The additional loss is at least $`\log_2(u/D_0)-O_C(1)`$. At $`u=\Theta(\ell)`$, $`D_0=O(\sqrt\ell)`$ forces the halfway lower bound. Bounded $`D_0`$ forces the rival lower endpoint. This also applies if the hoped-for gain grows arbitrarily slowly and the uncertainty stays bounded. The reserve construction itself leaves enough room for all fine slack to accumulate in one hidden group, or to spread across many groups. Its coarse shift alone does not certify the narrow ranges.

One can reduce its **number of guessed supports** separately. In [the good blocks](reserve.md#reassign-slack-without-moving-a-port) use fine length $`b\le\lfloor u/16\rfloor`$ and the same $`j=\lfloor W/8\rfloor`$. Split the $g$ groups into batches of size at most $`\lfloor j/b\rfloor`$, with only the last possibly shorter. There are $`O_C(b)`$ batches. Try every union of at most $b$ batches, padded in fixed order to $j$ groups. There are at most $`2^{O_C(b)}`$ such guesses, covering every fine support since it meets fewer than $b$ batches. Formula (14) works unchanged with these guesses, at $`\ell-\log_2 b+O_C(1)`$ NOTs. The color count still uses the coarse width, and all gates are charged. For $`b\to\infty`$, any such predetermined cover must use exponentially many supports in $b$ containing a specified group. Count the subsets of size $`b-1`$ containing it and divide by the number covered per guess, obtaining $`\binom{g-1}{b-2}/\binom{j-1}{b-2}`$. Thus the concentrated test of [the reverse implication](transfer.md) persists even with this pruning. Fewer support names have not narrowed the remaining weight interval.

## A deterministic strengthening of the menu test

The finite step of [the exact-set bound](masks.md#positive-disqualification) can also be applied adaptively. Whenever $`B\lt\binom{g-u+1+d}{d}`$, choose an addition of $d$ groups whose resulting exact set is missing from the current menu. Each choice is possible no matter what happened on the earlier segments. The required endpoint guess and backwards persistence of survivors force a drop every time. Thus the factor in parentheses in (9) can be replaced by one under this strict inequality. Likewise in the superset test it suffices that $`B\lt C^d`$. Joint membership signs alone never imply persistence of a named survivor. The finite injection and the segment argument for (19) are formalized in [Probes.lean](Probes.lean).
