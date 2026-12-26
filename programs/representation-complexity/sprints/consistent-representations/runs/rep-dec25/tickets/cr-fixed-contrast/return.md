# Fixed contrast and growing bond on binary trees

COINS · `rep-dec25/cr-fixed-contrast` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate, pending independent review

**The polynomial decision remains open.** For one absolute contrast above one, the construction here reaches exact quasipolynomial cost on arbitrary branching trees. A separate experiment in the proof shows why simply counting its ranks more carefully cannot yield polynomial cost. At constant relative error, one signed amplitude of polynomial size already suffices. The corresponding unambiguous estimate can require $`n^{\Omega(r)}`$ states even if it uses many separately redesigned trees.

## Statement for review

Take a full binary tree with $n$ observed Boolean leaves, hidden edge sizes at most $r$, arbitrary depth, arbitrary nonnegative leaf tables and strictly positive internal tables. Include the root when bounding each internal table's maximum divided by its minimum. Real weights are allowed. Let $P$ be its contraction. A square list consists of real smooth structured-decomposable amplitudes on a single possibly redesigned tree. Count **all** edges for the explicit squares and final sum including output links. These are size claims with no bit-precision or construction-time guarantee.

| Within-table ratio bound | Claim | Limit |
|---|---|---|
| $`1+2^{-32}`$ | Pointwise exact compatible squares with $`(1+r)^{O(1)}2^{O(\log^2(n+1))}`$ total edges by [finite pairing (15)–(20)](pairing.md) | One separate summand in this formula can require $`2^{\Omega(\log^2 n)}`$ edges on **every** tree by [the Fourier slice](slice.md). |
| $`1+2^{-24}`$ | One polynomial-cost square at pointwise relative error $`n^{-c}`$ for any fixed $`c\gt0`$, plus exact polynomial lists for the two signs of both scaled errors in [the fractional construction (6)](power.md) | The exact list obtained there for $`P B^2`$ includes a multiplier. |
| Any fixed $`1\lt C\le1+2^{-24}`$ | $`n^{O(r)}`$ direction labels suffice. [Packed sums (10)–(14)](packed.md) need $`n^{\Omega(r)}`$ even for unambiguous constant-factor estimates. | The lower bound holds on a sequence of complete trees with $`r=\Theta(2^t)`$, $`0\le t\le\sqrt{\log_2 n}/8`$. They have polynomial exact squares. |

In the last row the obstruction also permits polynomial mixtures of nonnegative unambiguous estimates on separate trees, or polynomially many squared unambiguous amplitudes. For general signed amplitudes on that family the conclusion at polynomial size is only that some scalar can have to use $`\Omega(r)`$ active computations on one word. This does not exclude polynomial edge size.

## From the prediction to the test

The starting comparison was [the directed estimate (12)](../cr-growing-bond/estimate.md#directions-from-local-views) at `270ddc66b62ac5c1ba2cfe16da944bedee633a18`. It pays for possible strings in a local view. At fixed small contrast the required radius in that estimate grows as $`\Theta(\log n)`$. A complete subtree of that height can expose $`n^{\Omega(1)}`$ leaves. A comb exposes only logarithmically many. The earlier shrinking contrast also permits a logarithmic number of leaves on an arbitrary tree. The [exchange obstruction (13)](../cr-growing-bond/exchange.md#claims) already excluded deducing cheap unambiguous approximants from cheap square lists.

I predicted that bounding how many sites *participate together* could replace counting all nearby leaves. I used marks on internal vertices. A small component is connected and has total mark degree below a logarithmic threshold. There can be arbitrarily many small components. Fractional powers retain them all, at polynomial rank because only one connected component can straddle an edge within a factor. Products with exponents summing to zero then lose every configuration containing even one small component. The [marked coefficient lemma](local.md#statement) gives exact two-sign lists for the resulting errors by normalizing projected coordinates separately for capped boundary states and branching over only a constant number of coarser types. This supports the prediction for approximation and for products with a multiplier.

For equality, a finite average of products of complex powers gives two **real** vectors with inner product identically one. The partition of factors at each node in (18) forces the two exponent totals $`1/2`$ and $`-1/2`$. The average and vectors are fixed before taking any edge cut. Identity (19) uses only exponent-zero corrections. After applying the marked lemma, every scalar is reconstructed on the same hierarchy and charged for the product with its paired coordinate, the self-product and a final link. The original zero slices are restored by singleton factors. No approximation error survives.

The adverse prediction for this correction also held. A block of $`\sqrt{2n}`$ spins can place each interaction at exactly one below the mark threshold. Every truncated power then reads an affine function of a common graph score. Multiplying logarithmically many such functions incurs a genuine high degree that survives restriction to a matching on **any** tree. This rules out retaining the separate diagonal term of (19) at polynomial size. The original weight has direct elementary squares. The conclusion is about that decomposition alone.

For directions I tested packing logarithmically many bits into each of a growing number of channels. Permutations of the low bits in different sums force many separated positions even when sums, carries and both operands are scattered by a new cut. One distribution of words with accurately supplied sums works before selecting any successful estimator. The resulting power rank bound gives the matching label exponent. Thus storing large local views can be costly for substantive reasons beyond redundant histories.

## Comparison and decision

[Loconte, Mengel and Vergari, Definitions 1–4 and `6, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) ask for a polynomial simulation of the full monotone class. Here both the internal positivity and fixed small contrast are restrictions. The independent [fixed-bond review](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9` gives a polynomial when the bond is fixed and log range polynomial, allowing zeros. The new exact estimate has a constant exponent on the bond under stronger local conditions. When bond grows polynomially, its dependence on $n$ still misses the objective.

Following [the simulation comparison](../cr-attribution/simulation.md) at `5a97ba559263c544e9cb92f31404c21b4624352f`, [Zhang et al., Theorem 5.1](https://arxiv.org/pdf/2411.12256v2#page=8) supply a balancing precedent and [Quist et al., Theorems 3–4](https://arxiv.org/pdf/2605.00106v1#page=6) translate supplied tensors and circuits. Neither operation supplies the amplitude vector by itself. [Molnár et al., Theorem 1 and (43)](https://arxiv.org/pdf/1406.2973#page=7) are the closest cluster construction I located. See also [Vanhecke et al. on thermal operators](https://arxiv.org/pdf/2112.01507#page=1). These operator approximations motivate retaining connected clusters. The deductions here concern powers of scalar hidden marginals, signed error lists and the exact paired identity. [De Colnet and Mengel, Theorem 2](https://arxiv.org/pdf/2011.13721#page=3) consider approximate Boolean knowledge compilation. The lower bound here concerns pointwise multiplicative control of positive weights.

**Recommendation.** Seek independent review of the exact upper bound first, including how rejections and closures affect the projection norm, the uniform-in-factor-count estimate (17), and the real pairing. Park further tuning of the radius and attempts to make (19) polynomial by a different tree alone. A new polynomial route should handle the affine graph score of (22) without producing its high powers as separate nonnegative outputs. A negative answer would have to exclude **all** polynomial compatible square vectors, including ones avoiding the two decompositions tested here. No claim is made about the separate paired-chain investigation.

## Evidence record

The proofs are candidates. The closest prior results were the reviewed fixed-bond result and the shrinking-contrast estimate. The following files together specify the claims for a separate review.

| Evidence | First published revision | Reproducible checks |
|---|---|---|
| [Local certificate](local.md) | `65630dd3303d7a1e816749b7dd9074c1f91bdf34` with the edge count corrected in this return | [Local.lean](Local.lean), [local.py](local.py) |
| [Fractional powers](power.md) | `c72031b957f1e9ae924bcd2bf02c2dac1724f527` | [Power.lean](Power.lean), [power.py](power.py) |
| [Direction obstruction](packed.md) | `1e77a5fbd16fa726bb6acefba8a6f4a3b032faae` | [Packed.lean](Packed.lean), [packed.py](packed.py) |
| [Exact conversion](pairing.md) | `2b79aaa040d262ea0588748aacb0068efee40896` | [Pairing.lean](Pairing.lean), [pairing.py](pairing.py) |
| [Rank of a summand](slice.md) | `b3f74fc58dd0b35a4a27775d97cf63be99beb36a` | [slice.py](slice.py) |

In the first record the lower bound $`s-3a-1`$ counts leaf edges **together with** consecutive bivalent pairs. The previous wording incorrectly attributed it to the latter alone. The combined count, as in [the matching argument](../cr-branch/branch.md#balance-before-increasing-powers) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a`, gives the same depth and cost. Use the local certificate in the handback revision for this step. The added arithmetic lemma passes at trust zero.

All five exact arithmetic scripts passed, including the branching state transitions, the two nonzero error products, 192 direct positive contractions, 87,380 carry and mask combinations, an exact 24-node quadrature and four diagonal Fourier slices. All 14 Lean statements passed at trust zero with only `propext`, `Quot.sound` and where needed `Classical.choice`. These formal checks cover specified steps, not the overall tensor construction, rank bounds, quadrature existence or asymptotic arguments. The real-weight implementation and general proofs await independent review. See each file for details.

**Priority remains open.** I checked the [sprint comparison](../../../../SPRINT.md), [published screening record](../../../../../../../../metrics/2026-12-23-literature.md), shared program and local searches, scholarly title and citation searches, and the primary statements linked in the proofs. Queries included compatible squares, probabilistic circuits, fractional powers, cluster expansions, tensor networks, positive quadrature and approximate knowledge compilation. Program search included vectors. Local history fell back to lexical results due to stale vectors. The discovery sources include S2AG CS v2 dated 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv updates through 25 December and selected dated overlays. The lead preprint had 23 incoming and 59 outgoing S2AG records. The AAAI DOI did not resolve there. OpenAlex lists for both identifiers on 26 December had 33 incoming each, with overlap. For [Molnár et al.](https://arxiv.org/abs/1406.2973) the core CS lookups by preprint and journal DOI lacked a corpus ID. The 26 December preprint overlay supplied 108 incoming and four outgoing records. I also checked both directions under the [quadrature preprint](https://arxiv.org/abs/1612.04018) and [journal DOI](https://doi.org/10.1137/16M1107760) and under the [approximate compilation preprint](https://arxiv.org/abs/2011.13721) and [IJCAI DOI](https://doi.org/10.24963/ijcai.2020/254). Some editions have no outgoing links in this snapshot. No complete citation census or exhaustive priority determination is implied.

Replay from the checkout with the [pinned local setup](local.md#scope-and-replay).

```sh
set -e
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Local Power Packed Pairing
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/$f.lean")
done
for f in local power packed pairing slice
do
  python3 -B -Werror "$ticket/$f.py"
done
node graph/github_math.cjs "$ticket/"*.md
node --test graph/test_markdown_math.cjs
```
