# Uniform estimates of mixed counts and single deadlines

DECIDE · [Exact identity](isolate.md) · [Tests and dependencies](checks.md) · candidate, pending independent review

**Conclusion.** The two estimates in the question are equivalent with one common exponential time bound. In the mixed statement, convergence can even be made uniform over **all** descriptions. In the single deadline statement the guarantee is for each fixed description, uniformly on each compact interval of positive deadline ratios. The last section gives explicit limits of subtraction outside those quantifiers.

## Precise statements

Use the [CLOCK grammar and word-count convention](isolate.md#the-two-observations), $`k=|e|`$ and $`S(\ell)=2^{\ell/2}/\sqrt{\ell}`$ for $`\ell\ge1`$. Restrict to syntactically valid descriptions. Normalize estimates to binary integers. Rounding a sufficiently specified numerical estimate to the nearest integer would add at most one unit and leave both limits unchanged.

* **Mixed.** There is one deterministic procedure $F$ with one time bound $`2^{C(\ell+1)}`$ such that for every fixed $e$,
```math
 \frac{|F(e,\ell)-T_e(\ell)|}{S(\ell)}\longrightarrow0
 \quad(\ell\to\infty).
 \qquad (\mathrm M)
```

* **Single deadline.** There is one deterministic procedure $G$ with one time bound $`2^{C'(r+1)}`$ such that for every fixed $e$ and every pair of real constants $`0\lt c_0\le c_1\lt\infty`$,
```math
 \max_{\substack{a\ge0\\[0pt] c_0\le 2^a/(r+1)\le c_1}}
 \frac{|G(e,r,a)-A_e(r,a)|}{2^r}\longrightarrow0
 \quad(r\to\infty).
 \qquad (\mathrm D)
```

An empty maximum is zero. The term $`r+1`$ includes the empty word and gives the same asymptotic condition as $r$ in the ratio. Equivalently require the limit for each fixed integer $z$ on $`2^z\le 2^a/(r+1)\lt2^{z+1}`$. Only finitely many of those bands meet one compact interval. No rate of convergence is assumed, and neither $z$ nor an interval is extra input.

* **Uniform mixed.** In (M) take the supremum over valid $e$ **inside** the limit. Call this $`(\mathrm M_u)`$.

Then $`(\mathrm M_u)\Rightarrow(\mathrm M)\Rightarrow(\mathrm D)\Rightarrow(\mathrm M_u)`$. For each arrow the resulting procedure is uniform. Constants in the time bounds are independent of descriptions and ratio intervals. The thresholds in the limits of (M) and (D) may depend on them. Allowing a separate exponential time constant for every description and ratio would lose the common resource. Even the crude number of histories of a fixed finite table at a fixed linear time cap has a single exponential bound with those dependencies.

For definiteness give numeric arguments in unary, followed by the bit string $e$, with separators. Charge reading, construction, calls and binary output. Early termination outside the eventually required region is allowed, so a long extraneous field need not be read in full. With standard binary numeric arguments the in-range conversions also fit. One can equally start with a bound exponential in the sum of these field lengths, with a common constant, and impose the caps below. There is no advice.

## From mixed to single deadline

Use [equations (1)–(4)](isolate.md). For a fixed $e$ and each fixed ratio band, subtract the estimates on two different delayed tables, adjusting each bin length by twice the corresponding table length. The triangle inequality and (4) give (D) simultaneously on every fixed compact interval.

The following choices enforce a common clock even on unpromised inputs. Return zero if $`a\gt r`$ or $`k\gt r`$, testing each with a bounded scan. Otherwise $`z=a-\lceil\log_2(r+1)\rceil`$ is computed by integer arithmetic. In the exact construction $`D=2^b`$ is at most $`8(r+1)`$, and $`q\le2^r`$. Listing the two explicit tables costs polynomial in $`k+D+q+1`$, thus $`2^{O(r+1)}`$. If either required length exceeds $`4(r+1)`$, return zero. Otherwise charge both calls to $F$, subtract the integer answers and clip to $`[0,2^r]`$. Even output strings as long as the time bound can be processed in single exponential time.

For fixed $e$ on a fixed compact interval the tables belong to a finite family. The two lengths are $`2r+O_{e,c_0,c_1}(\log(r+2))`$. Every cap is eventually inactive. Small exceptional lengths need no advice. This proves (M) implies (D).

## From single deadlines to mixed counts

Given (D), use the same fixed $G$ everywhere. Return zero immediately if $`2k+2\gt\ell`$. Otherwise the possible pairs satisfy $`2j+c=\ell-2k-2`$. Separate the pairs by the following inequality.

```math
 (k+1)2^c\le\ell. \qquad (5)
```

On the side satisfying (5) the [previous short-history bound](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) gives exact contributions at total cost $`2^{O(\ell+1)}`$. Indeed there are at most $`2^j`$ words and at most $`2^\ell`$ padded row histories per word, using the stop choice and the table length bound. Checking a specified history in this range costs polynomial in $`\ell+1`$. A word contributes just its nonemptiness bit, also for an initially accepting table.

On **every** remaining pair use $`G(e,j,c)`$, clipped to $`[0,2^j]`$. Add all the contributions. There are at most $`\ell+1`$ pairs, and each numeric parameter and the table length are bounded by $`\ell+1`$. Thus the same single exponential clock covers all terms, clipping, summation and output. No cutoff on approximation quality is chosen by the procedure.

### Which deadlines matter

If no pair remains, the result is exact. Otherwise the remaining word lengths are $`0,\ldots,m`$ for some largest $m$. Put $`a_*=\ell-2k-2-2m`$, $`H_*=2^{a_*}`$. The very last length of the full bin has deadline one or two. It satisfies (5) because $`2(k+1)\le\ell`$. Thus $`m+1`$ is in the full bin and satisfies (5). This gives

```math
 \ell\lt(k+1)H_*\le4\ell,\qquad
 j=m-i,\qquad c=a_*+2i,\qquad 0\le i\le m . \qquad (6)
```

For fixed $e$ and large $`\ell`$ there are remaining pairs, $`a_*=\log_2\ell+O_e(1)`$ and $`m=\ell/2-O_e(\log(\ell+2))`$. At each fixed offset $i$ the length $`m-i`$ tends to infinity while the ratio $`4^iH_* /(m-i+1)`$ remains in a fixed compact positive interval. Indeed eventually $`\ell/4\le m-i+1\le\ell/2`$, so the ratio lies between $`2\cdot4^i/(k+1)`$ and $`16\cdot4^i/(k+1)`$. Hence (D) applies at that offset.

Write $`f_j`$ for the absolute error after clipping at remaining length $j$ and $`\eta_i=f_{m-i}/2^{m-i}`$. Each $`\eta_i\le1`$, and along each fixed offset it tends to zero. The normalized total error is at most

```math
 \frac{2^m}{S(\ell)}\sum_{i=0}^m 2^{-i}\eta_i ,
 \qquad
 \frac{2^m}{S(\ell)}=2^{-k-1}\sqrt{\ell/H_*}
 \lt 2^{-k-1}\sqrt{k+1}. \qquad (7)
```

For any fixed positive integers $I,V$, eventually the first $I$ offsets all have $`\eta_i\le1/V`$. The remaining offsets have total weight at most $`2^{1-I}`$. Equivalently the finite inequality, also checked in [Tail.lean](Tail.lean), is

```math
 V2^I\sum_{j=0}^m f_j \le (2^I+V)2^{m+1}.
```

Taking $I,V$ arbitrarily large proves convergence for this $e$. These are proof parameters only. Keeping a fixed number $I$ of offsets and setting every later one to zero would fail even on a table accepting immediately. Its single omitted term at offset $I$ contributes at least $`2^{-k-2-I}\sqrt{k+1}`$ after normalization by (6).

### Uniformity of the conclusion

By (7) the normalized error is bounded by $`2^{-k}\sqrt{k+1}`$ for **all** descriptions, even if the approximation guarantee for large $k$ has not begun. For any tolerance, all sufficiently large $k$ are therefore covered and only finitely many shorter bit strings remain. Apply fixed-description convergence to those. This proves $`(\mathrm M_u)`$. Here the supremum is over descriptions for a **single bin**. There is no sum of errors across descriptions.

## Why the direct subtraction has narrower uniformity

The following tests are about the guarantee of this reduction. They establish no impossibility for other methods. Suppose any estimator satisfying $`(\mathrm M_u)`$ is available. We may change its outputs on a sparse set of queries while preserving that very guarantee.

Consider an immediately accepting table with one tape, one state and no rows. For the two delayed versions every shorter word is accepted at the aligned deadlines. The target words are accepted only by the first. Longer words do not contribute. Hence at the two queries of (3) the true answers are $`2^{r+1}-1`$ and $`2^r-1`$. Return $`2^r-1`$ on **both** instead. Subtraction now misses the whole target count. The change in the first answer divided by the mixed scale is

```math
 2^{-k_- -1}\sqrt{\frac{\ell_-}{D2^a}} . \qquad (8)
```

Use the prescribed compilation retaining all original alphabet symbols. Two separate examples with integer index $`n\ge2`$ have $`r=2^{n^2}-1`$.

1. **Growing descriptions at a fixed ratio.** Take alphabet size $`n+3`$ and $`a=n^2`$. Now $`z=0`$, $`D=4`$ and $`k_-\to\infty`$ because of the unary alphabet header. Both table lengths are polynomial in $n$, hence $`o(r)`$. Expression (8) tends to zero.
2. **Growing ratios at a fixed source.** Use alphabet size three and $`a=n^2+n`$. Then $`z=n`$, $`D=4`$ and $`q=2^n`$. Both table lengths are at most $`2^{O(n)}=o(r)`$. Expression (8) is $`O(2^{-n/2})`$.

In either family the replacement is uniform. After the usual check on $k$, the value $`\ell-2k-2`$ on the mixed input determines the possible index by the strictly increasing expression $`2r+a+b`$. Check for equality and compare the actual table with the corresponding compiled pair. The two codes at the same index differ since they have different answers there. All generation costs fit $`2^{O(\ell+1)}`$. Each fixed index gives only two queries, and (8) tends to zero, so the uniform mixed limit is preserved. Both lengths are eventually below $`4(r+1)`$ and the source passes the bounded scans. These failures cannot be attributed to those time caps. They concern unweighted error relative to $`2^r`$ outside (D).

[Arithmetic replay](bounds.py) · [Related sources and verification](checks.md)
