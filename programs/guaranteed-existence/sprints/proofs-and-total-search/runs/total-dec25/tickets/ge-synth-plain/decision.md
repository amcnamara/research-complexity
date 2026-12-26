# What blocks a polynomial plain identity at the square ratio?

**Decision for [surplus](../../../../../../OBLIGATIONS.md).** The coupled interpolation in [Tripodo §7](https://hexagonmath.org/pdf/2611.01187v1#page=8) has optimal log cost within the accounting rule below. Selecting one mark per row also fails under two explicit ways of pricing that substitution. The unrestricted question at $`m=n^2`$ stays open. These are candidates for independent review.

Let $T$ be the minimum absolute sum of real coefficients in a single pointwise identity for one on **every** Boolean board of $m$ rows and $n$ holes. A term requires an empty row or two marks in one hole from different rows, with arbitrary further literals of either polarity. The functional version adds pairs within one row. All charges below allow unlimited width.

| Rows | Evidence for plain identities | Functional comparison |
| --- | --- | --- |
| $m=2n$ | $`T\ge \exp(0.149n-8)`$ even with arbitrary cancellations | $`O(n^{5/2})`$ suffices |
| $`m=n^2`$ | $`n^2\le T\le\exp(O(n\log\log n/\log n))`$ | Ignoring rows gives the same functional bound |

The control and upper bounds are [Tripodo, Hexagon v1, Theorems 1 and 7 and Corollary 6](https://hexagonmath.org/pdf/2611.01187v1#page=1). Theorem 3 requires $`m=\Omega(n^2/\log n)`$ for polynomial cost. On independent uniform singletons in every row, an empty row has probability zero and each specified collision at most $`1/n^2`$, giving the square lower bound.

## Costs that survive the transfer

* [Selection](pullback.md). For any functional proof, a row-local selector with fair two-way ties costs at least $`n^2(3/2)^{n-1}/5`$ for $`n\ge4`$ if each refinement is expanded separately after averaging. Shared randomness is allowed. Even combining the entire contribution of one empty row in Proposition 14 requires dependence on $`\Omega(m/\log m)`$ other rows on the specified sparse tests for polynomial cost.
* [Interpolation](masks.md). At the square ratio, masks of mass at most 17 suffice through $n$ active rows. The remaining error has ordinary literal mass at most 18. Its plain mass differs from $T$ by at most 17 and is at least $`n^2`$ by the singleton test. The proof also prices an explicit collision-only repair.
* [Recursive repair](recursion.md). For $b$ deleted holes, charge each discrepancy on up to $2b$ disjoint activity groups separately, allowing an inactive prefix. Charge all children and fallback as in (4), with terminal identities on at most twice as many rows as holes. The least log budget at $`m=n^2`$ is $`\Theta(n\log\log n/\log n)`$. Projecting onto empty or singleton rows forces a large discrepancy price for big blocks. Small blocks repeatedly lose rows on a costly branch.
* [Combining groupings](merge.md). Even after arbitrary cancellation among polynomially many lists of up to $2b+1$ overlapping groups **per charged part**, log cost remains $`\Omega(n^{1/5}(\log n)^{2/5})`$ if each part vanishes through $b$ active rows. The proof gives a larger explicit range. Combining across arbitrary lists or branches escapes this conclusion.

## Receiving decision

On December 26 at 05:40 UTC, before reading the [transition argument](../ge-surplus-transition/boundary.md), I predicted expensive corrections on rows with several marks. I had seen the first report's comparison of the two models. SURPLUS had planned a test of higher-order corrections on maps. Its [reviewed order bounds](../../results/ge-check-six.json) and the [corrected functional cost](../ge-surplus-cube/price.md) still use within-row pairs for the full-board upper bound. The corrected upper bound at $m=2n$ is the map cost times $`3/2+o(1)`$.

At 05:43 UTC, before the selector tests, SURPLUS predicted that consistent choices across empty-hole masks would obstruct a cheap direct substitution. SURPLUS subsequently recorded that [the selection result](pullback.md) confirms this prediction for the separate-selector and empty-source models. It kept arbitrary cross-term cancellation open and used [direct identities for mixed boards](../ge-surplus-mixed/threshold.md). That test varies functionality at $m=2n$.

## Priority and verification

[Potechin and Zhang, ICALP 2024, Definitions 5–9, Remark 10, Theorem 2 and §4](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) give the model and starting question. The [Tripodo preprint](https://hexagonmath.org/2611.01187v1) supplies the comparison and the matching schedule. The [problem index](https://aixiv.online/problems/potechin-zhang-question-on-nullstellensatz-coefficient-size-for-pigeonhole-princ) also points to Tripodo. Public and repository searches for later coefficient bounds, coupled interpolation and OR approximation, including citation checks through the available indexes on December 26, left priority unresolved. Citation coverage is incomplete.

The [square nodes](https://arxiv.org/pdf/0803.4516v1#page=3), [small-error search estimates](https://arxiv.org/pdf/cs/9904019v2#page=10), [approximate degree bounds](https://arxiv.org/pdf/0802.1816v2#page=2) and [archived Gram calculation](https://github.com/amcnamara/research-complexity/blob/984bd776155ccd0f636bb48ecfabe6e3b7e57e4f/branches/the-first-hit-and-the-parity-of-the-same-isolation-list.md#one-approximation-for-the-whole-list) are antecedents. The candidate contributions concern the cost of restricted transfers. Selection also uses the [centered extension](../ge-surplus-range/range.md) and [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1).

All three Python checks and nine Lean lemmas replayed at `b2fa0a6241abe8ac6fbe1d38717b13c512db220e`. The linked proofs give commands and axiom reports. The model reductions, asymptotics and external inputs remain outside this formal coverage.

## A direct test that could reopen the question

Take $`1\ge t_1\ge\cdots\ge t_n\ge0`$ and independent uniform row labels $`U_i`$ on the unit interval. Let $F(t)$ be the probability that no marked cell has $`U_i\le t_j`$. A row contributes one if empty and $`1-t_j`$ if its first mark is at $j$. Hence in this chamber $`\partial_{t_j}^2 F`$ has collision cost at most $m(m-1)$. Each ordered pair of differentiated rows requires first marks at $j$, and on all other rows the random mask averages negative cubes of mass one.

On the diagonal $F$ is the independent mask in [the uniform upper estimate](masks.md#uniform-upper-estimate). Test whether its extrapolation error at zero for degree $n$ can be represented for **all boards simultaneously** by a combination of these pure second derivatives of polynomial total weight at $`m=n^2`$. Such a representation would pay for the entire residual after the bounded empty-mask adjustment. Mixed derivatives can use distinct holes and give no such certificate. The representation is unproved.
