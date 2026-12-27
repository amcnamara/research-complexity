# Arbitrary right readers against threshold and residue information on the left

Use [the square threshold and two fixed partitions](residues.md). On the right allow any four-valued reports. On each left part allow a report computed from the following information, with arbitrary dependence among its components.

* Up to $`H^\alpha`$ fixed tests of the form $`\sum_i w_i z_i\ge\theta`$ for arbitrary real weights and thresholds on the part, with $`0\le\alpha\lt 1/3`$ fixed.
* One weighted sum in a finite abelian group of bounded order on the part. The groups and weights may differ among parts.

We can even refine to the full vector of these tests and sums on the left. Write $`D=\max_{x\in Y} I_A(x)`$. Then
```math
 D=\Omega(L\log H). \qquad (22)
```
Without the group sums, for every constant $`0\lt\gamma\lt(1-3\alpha)/2`$,
```math
 D=\Omega(LH^\gamma). \qquad (23)
```
The raw threshold weights need no bit cost because the claim concerns information, and the positive input itself still uses only the paid Boolean basis. This includes varying signed tests whose coefficients are unrelated to the group weights. A function of one bounded sum alone is [the earlier hybrid case](hybrid.md). The pure threshold assertion needs no sign or scale assumption of [the example after (19)](entropy.md#a-use-and-two-limits).

## Positions private on both sides

Let $`t=\lceil H^\alpha\rceil`$ and $`M=H^\gamma`$. For (22) take $`\gamma=(1-3\alpha)/4`$. For (23) take the indicated exponent. Use [the affine lookup](hybrid.md#exposing-many-bits-within-parts) with $`k=2^{\lfloor\log_2(H/8)\rfloor}`$ active labels, increasing the label space to $`r=2^{\lceil\log_2(4B)\rceil}`$. This still costs at most $`(1/8+o(1))s`$ including the address map. A raw position is a hit when it gets an active label occurring nowhere else in **either** incident part. By pairwise independence and a union bound over fewer than $`2B`$ other positions, its probability is at least $`k/(2r)`$.

Fix a map giving $`\Omega(LH)`$ hits. Each part has at most $`k\le H`$ hits. Keep only hits belonging to left parts with $`j\ge cH`$ hits, for a sufficiently small constant $`c\gt0`$. Only $`O(cLH)`$ are lost. In each such left part $U$, for each of its threshold forms reserve the $`r_U=\lfloor j/(2t)\rfloor`$ hits with largest absolute coefficient, breaking ties in advance. Keep the reserved positions fixed when changing the input. Removing their union leaves at least $`j/2`$ eligible hits.

Choose a set $T$ of eligible hits with $`|T|=\Omega(LM)`$ and at most $`2M+1`$ in any part on **either** side. Indeed sample each eligible hit independently with probability $`M/H`$. Given a sampled hit, the expected number of other samples at either endpoint is at most $M$ and the chance of exceeding $`2M`$ there is $`\exp(-\Omega(M))`$ by a binomial tail. Discard every hit at an overfull endpoint and take a realization with at least the resulting expected size. This fixes $T$ before the lookup bits are drawn.

## The cost of unstable left parts

Now choose independent fair bits on the active labels. The resulting table $X$ is positive. Say a left part is unstable if at least one of its threshold tests is nonconstant when varying **all** its positions of $T$ with the rest fixed at $X$.

Fix such a test with a nonzero coefficient on $T$ and let $b$ be the largest absolute value there. Its own $`r_U`$ reserved hits have absolute coefficients at least $b$. Conditional on every other lookup bit, their bits are independent and fair, and they affect no other position of this left part. This conditioning is only for the one test. Its value can vary on the specified cube only if the sum over its reserved positions falls in an interval of length at most $`(2M+1)b`$.

By [Erdős, On a Lemma of Littlewood and Offord, Theorem 1, p. 898](https://www.renyi.hu/~p_erdos/1945-04.pdf#page=1), or the following argument, the probability is $`O(M/\sqrt{r_U})`$. Complement negative coefficients and shift the interval. Cover it by $`O(M)`$ intervals of length strictly below $b$. The subsets hitting each such interval form an antichain. A uniformly random maximal chain hits at most one, and it visits each particular set of size $i$ with probability $`1/\binom{r_U}i`$. Thus the fraction of subsets in the antichain is at most $`2^{-r_U}\binom{r_U}{\lfloor r_U/2\rfloor}=O(1/\sqrt{r_U})`$. This handles ties at the threshold. A test with zero coefficients on $T$ needs no estimate.

Let $Z$ count positions of $T$ in unstable left parts. By a union bound over tests and $`r_U=\Omega(H/t)`$,
```math
 \mathbb E Z=O\!\left(L M^2 t^{3/2}/\sqrt H\right).
 \qquad (24)
```
This is $`O(L)`$ for (22) and $`o(LM)`$ for (23). The event defining instability may be correlated with the data on the right.

## Preserving right answers before paying for instability

In each right part $V$ the bits on $`T\cap V`$ are independent and fair conditional on all other labels, which fix the rest of this part. This uses privacy at the **right** endpoint. Different parts may have repeated labels. We work with the full set $T$ in this argument.

For (22), $`\Omega(L)`$ right parts each see $`\Omega(M)`$ hits in $T$ by the cap and total size. In these parts [the disjoint cube construction](hybrid.md#a-growing-number-of-disjoint-changes) supplies in expectation $`\Omega(L\log M)`$ switches in total preserving all right reports under every combination. Discard any switch meeting an unstable left part. Disjointness loses at most $Z$ switches. By (24) some single positive retains $`\Omega(L\log H)`$ switches. Every combination preserves all left thresholds. Each left sum changes by a fixed increment per switch, additively over switches, since no two touch the same position. The [finite abelian bound (5)](residues.md#finite-abelian-sums) on this switch cube with $`O(L)`$ constraints gives (22).

For (23), restrict a joint isolator to the cube on $T$. Multiply by the $Z$ binary agreements fixing the selected bits at unstable left parts. The result isolates the point on the product of the right fibers, since the remaining left tests are constant. Thus its original degree plus $Z$ is at least the sum of the right isolation degrees. Their expectation is $`\Omega(LM)`$ by [the uniform word bound](faces.md#from-a-random-face-to-a-product-of-fibers), conditional separately within each right part. Subtract (24) to obtain (23).

In both arguments the lookup supplies one common positive and we discard the loss **after** the right estimate. Conditioning the right bits on which left parts are stable would require a different proof. Arbitrary four-valued functions have no guaranteed bound on instability. For example a parity bit changes as soon as any one selected bit changes, although it can be included as a group sum.
