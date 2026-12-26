# Three parity blocks and one visible quadratic list

**Confirmed for the assigned statement.** CHECK of [cr-plane-gap](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/result.md) at `285da5eeba7da651a4e5906768f022721da355f6`, for [reuse](../../../../../../OBLIGATIONS.md). I found no unsupported implication in [the distance criterion (9)–(13)](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/distance.md) or the [reverse estimate (2)–(8)](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/reverse.md) that it uses. The default pin covers all seven parent files and the result record. I verified all eight hashes against main. The proof files agree with the earlier checkpoints `f9cc1edf0c59fd66aee17930e449b961a819b5f2` for `reverse.md` and `689e88837547c08250495e63837303d9700b1515` for `distance.md`.

## Verdict and scope

Take three disjoint blocks of $n$ visible signs each, $`n\ge1`$, and let $p$ be the target law of their three negative-count parities in $`G=\mathbb F_2^3`$. The target word law $P$ is uniform inside each occupied cell. Fix **one** list of $K$ labels and its probabilities before sampling. Each label selects a normalized exponential of a real quadratic on all $`3n`$ visible signs or a limit. Fields and interactions within and across blocks can change arbitrarily by label. There are no auxiliary signs, observations or free shared seeds. TV means half the one-norm on the whole word law, with $`0\lt\epsilon\lt1`$.

Let $d_j$ be the minimum TV distance of $p$ from the hull of uniform laws on affine subspaces of codimension $j$ in $G$. For $`\rho=\max_i p_i`$ and $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$, every qualifying list satisfies

```math
 d_1\le\epsilon+24K\rho\, b_n^3\sqrt{3n-1}.
```

This holds even for varying profiles. For **fixed** $`p,\epsilon`$ put $`j_*=\min\{j:d_j\le\epsilon\}`$. The minimum list length satisfies

```math
 K_{\min}=\Omega(n^{j_*/2}),\qquad
 K_{\min}=O((n\log(2n))^{j_*/2}).
```

The upper bound improves to $`O(n^{j_*/2})`$ when $`d_{j_*}\lt\epsilon`$. All upper bounds use finite coefficients. Thus, for these fixed parameters, $`d_1\le\epsilon`$ decides whether sublinear length suffices. The other distances still matter for the exponent.

## Independence and adverse tests

I had already checked `cr-pairing`, `cr-thresholds`, `cr-equality` and `cr-four-cells`, including the inside-plane estimate. I knew the open question about unequal profiles. I did not recall a proof of the distance bound. The [run record](../../results/cr-profile-review.json) preserves the test and exposure frozen at 08:07:52 UTC, before new program and evidence reading. The proof review used the revision supplied after that freeze.

* **Common approximation.** [Geometry and TV](geometry.md) starts with the signed character tests from the frozen plan. For the full-support profile $`(12,11,10,4,9,3,2,1)/52`$, the best individual signed inequality detects only $`3/104`$ although $`d_1=3/52`$. The pinned proof passes this test by controlling a whole polytope on the same overlap. I reconstructed its 186 vertices by eight successive cuts, checked primal and dual rational certificates, and proved the bound directly with a bounded TV test. This pays for the lost word overlap once. I also checked the parent's separation argument. The downward closure of a scaled compact hull is closed. Its unbounded downward rays force separating tests to be nonnegative, and every nonzero such test has positive maximum plane average.
* **Signed comparison.** [Rechecking the three positive cells](reverse.md) keeps the parent's square with the full charge on overshoots. Removing a dominant cell's excess can raise the signed test. The proof rechecks the retained part, which suffices. I used distinct translated scores for the balanced product and a second calculation of the unequal-label terms by fixing one changed block. I checked the parent's single-orientation charge against the flip involution as well.
* **Dependencies.** The [earlier single-cell proof](https://github.com/amcnamara/research-complexity/blob/da940943257207aec5d2839e593d6920dd0b27ca/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds/proof.md) allows empty subblocks and the two ignored cells needed here. For the [within-plane comparison](https://github.com/amcnamara/research-complexity/blob/3e970fc405e8397cbd53cce90adff2374b70e265/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-four-cells/lower.md) a linear functional has two classes, each subject to its own half-balance trim. For a prescribed sum there are exactly two matched class rectangles, giving the factor two absorbed by the square-root multipliers on proper even cuts. Empty and full cuts are bounded directly. Any affine plane is such a class. This uses the unrestricted quadratic on all words. It needs no assumption about a quadratic law after conditioning on parity. The [strict-event obstruction](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-clipping/result.md) concerns clipping the comparison side too. All negative charges here retain the full mass.

## Checking the remaining exponents

The hulls are nested by splitting a positive-dimensional affine space into two parallel halves. We have $`d_0=\mathrm{TV}(p,\mathrm{Unif}(G))`$, $`d_2=(\rho-1/2)_+`$ and $`d_3=0`$. For $`d_2`$, a law with each coordinate at most one half can be placed in consecutive intervals on the unit circle. A uniform position and its antipode give distinct labels almost surely. Mixing their uniform pair laws recovers the original probabilities. Any excess of the heaviest cell must be moved, and the other cells have enough capacity.

Write $`B_n=2^n b_n`$, $`t=8\rho\,2^{-3n}`$, and let $A_i,F_i$ denote the clipped and full masses of a weighted label. Clipping applies at each word. The sum of clipped masses over labels dominates the actual word overlap in each cell.

* The [half comparison](https://github.com/amcnamara/research-complexity/blob/25c4fde753344fcd173c3b4d536c6317efa3e761/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/induction.md) yields $`2A_i\le F_G+B_n^3 t`$ on a heaviest cell. Summing gives $`d_2\le\epsilon+4K\rho b_n^3`$.
* For two distinct cells $i,j$, leave one block where they differ free. Fix the signs in unchanged blocks and the sign ratios to the free block at matching positions in all other changed blocks. There are $`2^{2n}`$ restrictions. The two possible parity labels on a restriction are either $i,j$ or disjoint from them. Each score restricts to a quadratic on $n$ free signs. The one-block comparison gives $`A_i\le F_j+2^{2n}B_n t`$ after summing. Include $`A_i\le F_i`$ and average over all eight $j$. Summing over mixture labels and the cells with $`p_i\gt1/8`$ gives $`d_0\le\epsilon+56K\rho b_n`$. The factor 56 suffices since each tested cell costs $`7K\rho b_n`$ and there are at most eight.

For $`j_*\gt0`$ the preceding distance exceeds the tolerance by a fixed positive amount, even at equality for the chosen hull. In order, the bounds for $`d_0,d_1,d_2`$ have excess costs $`O(K/\sqrt n),O(K/n),O(K/n^{3/2})`$ since $`b_n=\Theta(n^{-1/2})`$. This proves each required lower order. When $`j_*=0`$, one constant score attains the error and a probability list cannot be empty.

## Constructing the list with finite coefficients

Choose a closest hull point and lift it uniformly within cells to a word law $Q$. This preserves the distance exactly. Write $`j=j_*\gt0`$. There are constantly many possible affine generators. Each is specified by $j$ independent binary equations. On words let $Y_i$ be the sum of negative counts in the blocks selected by row $i$. Prescribing the parity of each $Y_i$ gives the generator. Several rows may use the same block.

First suppose we have a positive margin $b$ in the error, initially $`\epsilon-d_j`$ in the strict case. For each generator keep realized count tuples within width $w$ of every row's fair mean. The generator law has density bounded by $`2^j`$ relative to fair signs. A centered fair row of length at most $`3n`$ has exponential moment bounded by $`\exp(3nu^2/8)`$ at $u$, by the series for $`\cosh(u/2)`$. The discarded fraction is at most $`2^{j+1}j\exp(-2w^2/(3n))`$ by both tails and a union bound. Choose $`w=\sqrt{(3n/2)\ln(2^{j+3}j/b)}`$, making that loss at most $`b/4`$. No independence between rows is needed.

Renormalize the retained tuple probabilities in each generator. Each tuple $y$ corresponds to one label with score

```math
 -L\sum_i(Y_i-y_i)^2,\qquad L=3n\ln2+\ln(4/b).
```

This is a real quadratic on visible signs. At least one word has weight one and each outside word has weight at most $`e^{-L}`$. Thus the normalized law differs from the uniform tuple law by TV at most $`b/4`$. By convexity this allowance covers all finite replacements together. Multiply each generator probability by its conditional tuple probabilities to form one prechosen list. There are $`O((1+w)^j)`$ labels, which gives the strict claim for a fixed margin.

**Equality.** Only $`j=1,2`$ require repair, since $`d_3=0\lt\epsilon`$ and the uniform law already realizes the codimension-zero hull. Use the [joint-count repair](https://github.com/amcnamara/research-complexity/blob/5194c2325487c7e91bbd3a5c85b8e251bddfebc4/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-equality/proof.md). At distance $`d_j=\epsilon`$ the excess of the target over $Q$ totals $`\epsilon`$ on the $`D=(n+1)^3`$ individual block-count tuples. Both laws are uniform within each tuple. Some tuple $c$ has deficit in $Q$ at least $`\epsilon/D`$. For $`a=\epsilon/(2D)`$, set

```math
 R=(1-a)Q+a\,\mathrm{Unif}\{\text{block counts}=c\}.
```

At $c$ this creates no excess over the target. Everywhere else the old positive excess of $Q$ decreases by at least a fraction $a$. Hence $`\mathrm{TV}(P,R)\le(1-a)\epsilon`$. Use $`b=a\epsilon`$ in the construction, multiplying the original list probabilities by $`1-a`$ and adding one finite label of probability $a$ for $c$ with the same strength and the three block counts. The costs for truncation and replacement together are at most $`b/2`$. Now $`w=O_\epsilon(\sqrt{n\log(2n)})`$. This also verifies why a vanishing margin suffices with finite scores. The pinned version chooses a deficient cell first and then a tuple within it, losing only a constant in the margin.

## Controls at the boundary

The full-support example in [the first test](geometry.md#control-for-the-first-adverse-test) has $`d_0=4/13`$, $`d_1=3/52`$ and $`d_2=0`$. At tolerance $`3/52`$ it uses the first equality case. On two cells put $`3/4,1/4`$. Every plane charges their union at most one half, so $`d_1\ge1/2`$ and $`d_2=1/4`$. At tolerance $`1/4`$ the second equality case applies. A point mass at tolerance below one half has $`j_*=3`$ with strict slack at the last hull.

**Why fixed profiles matter.** Let $p$ and $q$ be the full-support example and its displayed closest plane mixture. Fix $`\epsilon=3/104`$. Form $`p_n=(1-x)q+xp`$ with $`x=1/2+1/(512D)`$. The same four-cell event gives a lower bound matching TV to $q$, so

```math
 d_1(p_n)=x(3/52)=\epsilon(1+1/(256D)),\qquad d_2(p_n)=0 .
```

Thus the minimum feasible codimension is two at every length. But the same repair of $q$ works since the distance is at least $`\epsilon`$. The new margin is at least

```math
 \epsilon-(1-a)d_1(p_n)
 \ge \frac{\epsilon^2/2-\epsilon/256}{D}
 \gt \frac{\epsilon^2}{4D}.
```

Applying the construction with one equation per plane gives $`O(\sqrt{n\log(2n)})`$ labels. This stress test rules out applying the fixed-profile lower order pointwise to changing profiles. It is consistent with the uniform finite inequality.

## Evidence and limits

The [prior agreement split](https://github.com/amcnamara/research-complexity/blob/5fc541532cb50f44fc8da04dab026bef7dd4bf18/metrics/information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask) uses the cancellation in the doubled energy. Compare [Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7). This identity alone does not bound clipped mass from several cells. [Montúfar, Kybernetika 49 (2013), Lemma 4 on p. 28](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [the preprint v4](https://arxiv.org/pdf/1008.0204v4#page=6) address exact family inclusion and coverings. Here the target may have full support and the allowed loss is positive. [Montúfar and Morton, v5, Theorem 3.7](https://arxiv.org/pdf/1206.0387v5#page=12) requires product components. A single visible quadratic can concentrate on a whole count level. The reviewed implication is a length obstruction for one approximate joint law under free interaction redesign.

I searched program and historical evidence, semantic paper matches and scholarly records on parity, Ising mixtures, strong modes and exponential-family coverings. The partial local sources include S2AG CS of 10 November 2026, Crossref to arXiv of July 2026 and arXiv updates through 25 December. I checked `1008.0204` and corpus entry `17217467`, `1206.0387` and [its journal DOI](https://doi.org/10.1137/140957081), `cond-mat/9806312` and [its journal DOI](https://doi.org/10.1023/B:JOSS.0000026726.43558.80). The 26 December OpenAlex data show seven citing records for the first preprint and 54 for the Ising paper. Several reference lists and the SIAM citation neighborhood were unresolved. Priority remains open.

**Replay.** Use Python 3.14.0 and the standard library in this directory.

```sh
python3 -B -W error projection.py
python3 -B -W error masks.py
```

[projection.py](projection.py) checks 106 distances and 424 covering prices. [masks.py](masks.py) tests the trimming step, mask counts, ordered pairs and the fixed-block argument. I separately replayed the [pinned parent scripts](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/result.md#verification-and-replay) from the named revision, including 108,545 candidate bases, 250 products with 79 partial trims, 21,640 masks, 10,360 signed expansions and 15 finite lists. The script results are finite checks.

[ProfileCheck.lean](ProfileCheck.lean) checks the translated score arithmetic, the weighted half-balance argument and the single TV charge given a per-label estimate. In the Lean 4.19.0 environment with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/cr-profile-review/ProfileCheck.lean
```

The three printed declarations and the eight in [the pinned Lean file](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/PlaneGap.lean) passed with only `propext`, `Classical.choice` and `Quot.sound`. The geometric classification, links from words to mask estimates, induction, separation and finite construction rely on hand proofs. There is no end-to-end formalization.

**Decision for reuse.** Accept the stated criterion for three equal blocks with these conditional laws and this cost. A transfer to more blocks needs the corresponding complete set of nonnegative tests and estimates on every weighted component. This review does not settle that transfer, the necessity of the logarithmic factor at equality, or the broader reuse obligation.
