# Two-address masks and terminal rectangles

**Confirmed for both assigned statements.** For $`n\ge2`$, $`1\le t\lt n`$ and the independent uniform law on rows, masks of size $t$ and orientations, every nonempty rectangle satisfies

```math
\Pr[R]\le(n+1)\left(1-(t/n)^2\right)^{k-t}.
```

Here $k$ is the least number of fixed bits in a face contained in the decoded image. For the unrestricted two-address product, if every face valid for a single answer has at least $h$ fixed bits, $`1\le h\le n`$, then every zero-error cover with one valid answer per rectangle satisfies

```math
\ln L\ge \frac{4h^3}{27n^2}.
```

Count the $L$ distinct terminal rectangles once each. Overlap, repeated labels and reuse are allowed. There is no external mathematical premise. I give no verdict on other statements in the parent, including optimality.

**Record.** The [reviewed proof](https://github.com/amcnamara/research-complexity/blob/55fb30d1931791936b93a5bb50ffe35de5e3cae6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-masks/proof.md#L7-L111) is at `55fb30d1931791936b93a5bb50ffe35de5e3cae6`. The independent test and exposure were frozen at 08:07:59 UTC on 27 December 2026. I verified the default pin at 08:08:25 UTC, the 15 SHA-256 digests against `git show` and ancestry on `origin/main`.

**Prior exposure.** Earlier CHECK work covered TRACE, SIGNED, two-address hosts, Boolean range, the regular family, the certificate-free estimate, the bare pyramid and literal maps. I had substantial exposure to related Index rectangle, degree, table, address, subcube and shared protocol arguments, the sprint, assignments and commit text. I had not independently audited these two bounds. My frozen test targeted correlated mask sections, parity classes, Hamming balls, fixed outside patterns, rounding and product powers of overlapping covers.

## Layer bound

Write the two ordered table entries as $`(b_i,b_i)`$ for $`i\in C`$ and $`(b_i,1-b_i)`$ otherwise. This is a bijective encoding of unrestricted tables. Keep all positions for now. Draw the constant flags independently with probability $q$ in $`(0,1)`$ and the two words $x,b$ independently and uniformly. Put $`s=1-q^2`$. For Bob sets use the unnormalized weight $`W(B)=\mathbb E[\mathbf 1_B s^{|C|}]`$. For $`R=A\times B`$ let $`P=\alpha W(B)`$ with $`\alpha=\Pr[x\in A]`$.

The key inequality is $`P\le M=s^k`$. Here is my check of the induction, including the case of arbitrary dependence within either set.

* In dimension zero the sole nonempty rectangle has mass one and zero pins. Empty sections cost zero. A nonempty tail rectangle that puts one common fixed head on every decoded word can have mass at most $`M/s`$ by induction. If both heads are available at every tail word the bound is $M$. Indeed a tail face with $d$ pins extends to a face with $`d+1`$ or $d$ pins respectively. A witness pair may vary with the completed word.
* Let $U,I$ be the union and intersection of the two row sections. Their tail densities are $`(1+a)\alpha,(1-a)\alpha`$, $`0\le a\le1`$, by inclusion-exclusion. Let $c,y$ be the averages of the two constant and two mixed Bob section weights respectively, using tail weights only. Thus $`P=qs\alpha c+(1-q)\alpha y`$. This does not condition on the next flag inside $B$.
* Pair $U$ with a heavier constant section. Its head equals that section's first bit for every possible row prefix. Pair a larger row section with a heavier mixed section to fix their XOR. These two extensions give $`s(1+a)\alpha c\le M`$ and $`s\alpha y\le M`$.
* Write $v,j$ for the union and intersection weights of the mixed sections. Pair $I$ with their union, or $U$ with their intersection. For every allowed pair of tails, after choosing a prefix from the union side one can choose either prefix on the other side. Thus each output head works with **the same tail face**. We get $`(1-a)\alpha v\le M`$ and $`(1+a)\alpha j\le M`$. Weight these inequalities by $`(1+a)/2`$ and $`(1-a)/2`$ respectively. Since $`v+j=2y`$, this gives $`(1-a^2)\alpha y\le M`$ even for empty mixed sections.

Together these bounds give

```math
P/M\le \frac q{1+a}+\frac{1-q}{\max(1-a^2,1-q^2)}\le1.
```

For $`a\le q`$ the middle quantity is $`(1-qa)/(1-a^2)`$, at most one. For $`a\ge q`$ it is at most $`q/(1+q)+1/(1+q)`$. Only positive denominators are used.

For the assigned rectangle take $`q=t/n`$ and allow only its original Bob pairs. The mass is exactly $`P=\Pr_q[|C|=t]\,s^t\Pr[R]`$. The layer probability is at least $`1/(n+1)`$ since the successive binomial ratio $`(n-j)t/((j+1)(n-t))`$ exceeds one for $`j\lt t`$ and is below one for $`j\ge t`$ up to $`n-1`$. The input law on this layer is the required uniform law. Dividing by $`s^t`$ is legal. If $`k\le t`$ the bound is already trivial. In particular the exponent is signed.

## Two checks of the terminal bound

A rectangle with a common valid answer has that same answer on its entire decoded image. Every contained face therefore has at least $h$ pins. Discard empty rectangles and choose one valid label for each distinct set. All that is used about the cover is that every input pair is counted at least once.

**Independent product test.** The layer bound alone suffices. First take integer $h$. For any positive integer $r$, concatenate $`3r`$ copies of the unrestricted problem. The products of terminals give at most $`L^{3r}`$ rectangles. Each product image is the Cartesian product of its images since witnesses can be concatenated. Any face in this product projects to a whole face in each block and its pins sum across blocks. Hence it needs at least $`3rh`$ pins.

Now restrict Bob to **one global layer** with $`2rh`$ constants among $`3rn`$ positions. Each intersection is a rectangle with image contained in the original one. A surviving face still needs at least $`3rh`$ pins. There is no restriction to identical counts in each block. The layer is interior even for $`h=1`$ or $`h=n`$. Put $`q=2h/(3n)`$ and $`s=1-q^2`$. Applying the first result and summing yields

```math
1\le L^{3r}(3rn+1)s^{rh},\qquad
\ln L\ge-\frac h3\ln s-\frac{\ln(3rn+1)}{3r}.
```

Let $r$ grow with $n,h,L$ fixed. Since $`-\ln s\ge q^2`$, the desired constant follows. Taking $`3r`$ copies avoided rounding and charged the polynomial penalty only once. If the threshold is real, the same hypothesis holds for $`\lceil h\rceil\le n`$ and implies the claimed bound by monotonicity.

**Pinned proof.** Under the unrestricted weighted law the mass of the entire input space is $`(1-q+qs)^n=(1-q^3)^n`$. Every terminal costs at most $`s^h`$. Nonnegative weights give $`(1-q^3)^n\le Ls^h`$ irrespective of overlap. Put $`a=1-q^3`$. Applying $`\ln u\le u-1`$ to $`1/a`$ and $`s/a`$ with weights $`1-q,q`$ gives $`q\ln s\le\ln a`$ because the weighted arithmetic mean of those two inputs is one. Thus $`\ln L\ge(h-nq)(-\ln s)`$. The same $q$ gives $`h-nq=h/3`$ and $`(h/3)q^2=4h^3/(27n^2)`$.

## Verification and exposure limits

**Formal coverage.** I ran the parent's clean replay on the pinned bytes and rebuilt the seven relevant modules from digest-checked sources. [Bounds.lean](Bounds.lean) uses those exact definitions. `table` and `selection` check the encoding in both directions and the selected bit. `layerBound` applies `Masks.exactLayer` with the actual mask size and returns the rational inequality with an integer exponent, given a lower bound $k$ on the pins of each contained face. `terminals` applies `Masks.labels` to a finite type indexing the cover, with arbitrary answer type, all pairs covered and a valid label per rectangle. [LogCost.lean](LogCost.lean) supplies the natural logarithm step for $`0\lt h\le n`$, including positivity of $L$.

The build used Lean 4.19.0 with trust level zero, warnings as errors and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. `selection` reported `Quot.sound` alone. The two final statements and `analytic` reported `propext`, `Classical.choice` and `Quot.sound`. Identifying `Masks.mu` with the given law uses the hand count of $`2^{2n}\binom nt`$ equally likely triples. Taking the actual minimum for $k$, indexing distinct rectangles once, the ceiling observation and the independent product argument are also hand steps.

**Finite tests.** [audit.py](audit.py) enumerates raw two-entry tables. For each row family it processes columns one by one, retaining the number of subsets and largest weight at each **exact union** of their decoded images. Skipping a column leaves a state unchanged. Including it adds its weight and takes the union with its image. Subsets with the same union admit the same future choices. Thus the maximum in each state checks every subset it represents. I cross-checked the free dimension by explicit ternary patterns and by splitting a bit. If that bit is free, the remaining face must lie in the intersection of both sections.

* Through dimension three, 8,556,383,475 nonempty layer rectangles were accounted for. At $`n=3`$ the largest probabilities for $`k=0,1,2,3`$ are $`1,1/2,1/6,1/8`$ for $`t=1`$ and $`1,3/4,1/2,1/12`$ for $`t=2`$. The unrestricted check uses the normalized constant probability $`qs/(1-q^3)`$ at every integer $h$ through these dimensions. Product dimensions added for 69,849 pairs of arbitrary nonempty word sets.
* The small interior layers have a vacuous right-hand side. For larger checks take even $n,t$, split the coordinates into pairs, and prescribe an alternating sequence of pair parities on Alice's row. Use masks that are unions of pairs. Bob's orientation word must have parity equal to the sum of the unmasked pair parities. This depends on the mask. For any fixed allowed mask and row, the allowed orientations translate onto exactly the even words. So $`k=n`$ and the mass is $`\binom{n/2}{t/2}/(2^{n/2+1}\binom nt)`$. I tested all 12,288 pairs at $`n=8,t=4`$, then the formula for all 2,016 such interior layers through dimension 128. The right side was below one in 1,461 cases.
* For row and orientation Hamming balls of radii $r,u$ around zero, with every mask allowed on the layer, the image is a ball of radius $`d=\min(n,u+\min(r,n-t))`$. The upper bound follows by support size. To realize a word, assign up to $`\min(r,n-t)`$ of its ones to the row, avoid them with the mask and put the rest in the orientation. Every free coordinate can be set to one, so $`k=n-d`$. The script checks 260 images directly and tests the mass formula through dimension 128, including 57 bounds below one.

**Prior comparisons.** The parent attributes the proposed mask law to the supervisor. I checked [Lovett et al., full version, Conjecture 1](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf#page=11) and [ITCS 2022, Conjecture 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.104/LIPIcs.ITCS.2022.104.pdf#page=12). They ask about codimension versus entropy deficiency for sufficiently large address ranges. [Beame and Koroth, v2, Theorem 1.2](https://arxiv.org/pdf/2211.17211v2#page=5) and [ITCS 2023, Theorem 1.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.14/LIPIcs.ITCS.2023.14.pdf#page=4) obstruct that general conjecture. Their [all-one block construction](https://arxiv.org/pdf/2211.17211v2#page=10) puts many constant blocks in every allowed column. With all rows on the present layer, any one column already gives a face fixing just its $t$ constants. The layer probability uses a different denominator, and the terminal claim uses a minimum over all answers and faces.

I checked the program and public indexes, web results for Index dispersers and constant-gadget lifting, and citation and reference samples for the ITCS 2022 DOI and arXiv 2211.17211. The ITCS 2023 DOI did not resolve in the local S2AG CS v2 snapshot of 2026-11-10. Local arXiv metadata extended to 2026-12-25. Coverage and edition checks are incomplete. Priority remains open.

### Replay

From the checkout root with the sibling Mathlib workspace available, run

```sh
set -eo pipefail
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-masks
python3 -B "$d/audit.py"
python3 -B "$d/rebuild.py" ../math
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```
