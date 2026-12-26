# Where ordinary projected comparisons lose the last part of the error

This is a failure of a system of necessary inequalities. The [six-cell theorem](six.md) excludes a cheap quadratic list in the example.

## The proposed replacement

For the four-bit problem, write $F$ for a component profile and $A$ for its clipped profile in a limit where the cap times the scale vanishes. Ignore word structure and retain the following comparisons.

* Require $`0\le A\le F`$, $`\sum F_i=1`$ and the eighth cutoffs, including ignored subsets, on this pair.
* For each nonzero $d$, require the projection of $A$ along $d$ to be dominated by a probability mixture of planes. Require the restriction of $A$ to every affine hyperplane $H$ to be dominated by a mixture of planes in $H$ of total mass $`F(H)`$. In each affine plane $B$ require $`A_i\le F(B\setminus\{i\})`$ for every $`i\in B`$.
* For **every** difference $d$, form $`a^{(d)}_i=A_i A_{i+d}`$ and $`z_d=\sum_i F_iF_{i+d}`$. Require $`a^{(d)}`$ to be dominated by a mixture of three-dimensional flat laws of total mass $`z_d`$. For $`d\ne0`$ require the flats to contain $d$ in their direction spaces. Equivalently one may compare all nonnegative plane scores in the quotient for each nonzero difference. The comparison at zero grants even the sought hull estimate on the equal-label products.

These are tests on the totals grouped by difference. They do not impose every conditional test at each mask. The example also separates out the effect of omitting the stronger ignored-cell comparisons **on the products**.

## Integer data

Use $`S=\{1,2,3,4,8,12\}`$ in binary notation, $`R=G\setminus S`$. In units of $`1/2399`$ take

| Position | $A$ | $F$ |
|---|---|---|
| Each point of $S$ | 200 | 200 |
| Zero | 0 | 416 |
| Each other point of $R$ | 0 | 87 |

The eighth cutoff follows because trimming each full mass down to at most 200 leaves total $`6\cdot200+200+9\cdot87\ge8\cdot200`$. Removing any $j$ cells leaves at least $`(8-j)200`$ in these units.

Each proper projection along $d$ has one clipped mass 400, four masses 200 and the rest zero. In the three-bit quotient mix all seven affine planes through the heaviest point equally. This gives probabilities $`1/4`$ and $`3/28`$ at that point and every other point respectively, enough to dominate the projection. Lifting uniformly along $d$ also gives a compatible three-flat cover for any coarser projection.

Every affine hyperplane cuts $S$ in two or four points. In the two-point case its full mass is at least $`400+6\cdot87\gt800`$, so a plane through the two suffices. In the four-point case the four points are affinely independent. Mix the four planes on their triples. Each of the four points receives $`3/16`$ of the total, and $`800+4\cdot87\gt3200/3`$. Every affine plane through a positive point has at least $`3\cdot87\gt200`$ full mass elsewhere.

For the products use units $`1/2399^2`$. At zero difference use the symmetric three-flat mixture having half of its mass on $S$, uniform there. This works since

```math
 z_0=6\cdot200^2+416^2+9\cdot87^2=481177\gt12\cdot200^2 .
```

Here and below the displayed product totals are in the stated integer units. Each nonzero difference has exactly one positive pair and it is enough that $`z_d/2\ge4\cdot200^2`$, by taking one three-dimensional flat through the pair. In fact

```math
 z_d/2=
 \begin{cases}
 200^2+416\cdot200+3\cdot200\cdot87+3\cdot87^2 & d\in S,\\[0pt]
 200^2+4\cdot200\cdot87+416\cdot87+2\cdot87^2 & d\in R\setminus\{0\}.
 \end{cases}
```

Both exceed 160000. Thus even with all these tests, $`A(S)=1200/2399\gt1/2`$.

## Why this is a whole-law obstruction to the method

Take the target uniform over the words with labels in $S$. Its profile has $`D_3=1/2`$ by [the six-cell calculation](six.md#two-symmetric-profiles-and-the-sharp-threshold). A hypothetical component with full profile $F$, uniform within $S$ and concentrated on a single word in each cell outside $S$, has precisely $A$ as limiting clipped profile at the target maximum atom. Its whole-word TV from the target is $`1199/2399\lt1/2`$. This is an unrestricted probability table. There is no quadratic representation assertion.

One can also scale this obstruction to any fixed tolerance $`0\lt\epsilon\le1199/2399`$. Mix both target and table with the same lifted symmetric profile at half mass on $S$, using weight $`\epsilon\cdot2399/1199`$ for the original pair. The new whole-word error is exactly $`\epsilon`$, but the new target distance is $`\epsilon\cdot2399/2398\gt\epsilon`$. The common law is a mixture of three-dimensional flats, which have inexpensive finite approximations with error tending to zero by the checked count construction. The obstruction concerns the limiting component comparisons. No exact finite list at tolerance is inferred.

## The lost comparison

For $`d\in S`$, the three pairs wholly in $R$ have combined product $`3\cdot87^2\lt200^2`$. The signed plane restriction used in [the nonzero-difference bound (10)](six.md#make-the-comparison-repeatable) detects the failure. Even an ignored eighth cutoff on the products can detect this particular table. Ignore the other endpoint of the positive pair and both endpoints of the mixed pair containing zero. The six remaining unordered products sum to $`3\cdot200\cdot87+3\cdot87^2\lt2\cdot200^2`$. This falls short of the required ordered comparison after those three exclusions.

Thus ordinary projected plane domination, by itself or together with the other listed aggregate tests, cannot close the error gap. It remains possible that a more extensive system suffices.

Run `python3 -B -W error obstruction.py` here. The [rational check](obstruction.py) verifies domination on all 30 hyperplanes, the comparisons on 140 planes, 15 quotient covers and 16 product covers. It also finds six failed signed comparisons and six failed ignored comparisons of the forms above. The stronger [signed proof](six.md) is at `031ccd1f9bb6fcdb44410e3a69e11e4fa42eed96`.
