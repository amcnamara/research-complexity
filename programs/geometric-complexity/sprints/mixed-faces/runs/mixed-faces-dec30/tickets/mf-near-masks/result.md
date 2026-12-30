# What a positive mask tolerance preserves

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · candidate for review.** [Sprint experiment](../../../../SPRINT.md#the-common-experiment) · [Exact hypotheses](bounds.md#1-the-active-model). Starting main `9f61593325b5f53a6be56c7f2e41a632cf913b88`.

**Yes above counting.** At $p=m$ every active body with the specified full winning faces, plus any polytope moving only in the mixed entries, costs $`\Omega(m^{5/2})=\Omega(D^{5/4})`$ in real lift inequalities. The argument works even without mask bounds. It uses one translate and one copy of the positive lift. The cubic question for arbitrary mixed additions and all masks allowed a positive error remains open.

The distinction matters. For every positive tolerance, however small, the numerical payments used by the exact prefix proof can together have width only $`O(m^2\log m)`$ on a suitable example. This includes all orders of weighted truncations sharing one near optimizer as specified below. Even an ordinary mixed permutahedron admits a similar obstruction for the row-ordered experiment at constant error.

## 1. Scope of the lower bounds

Use the active equations, selector-bank marginal bounds, all one-selector atoms and complete winning faces. The added polytope $H$ is free. Count only a lift of the sum, with arbitrary replacement, equations free, affine outputs and possibly unbounded fibers. The tolerance $\eta$ allows each even mask minimum on the active body to fall to $`-\eta`$. All support slacks of the sum must still be paid exactly, with one preimage per point across prices. No bound here is for a signed maximum circuit or for an arbitrary addition moving the selector-bank entries.

| Additional assumption | Lower bound on the positive lift | Evidence |
|---|---|---|
| No mask condition | $`\Omega(m^{5/2})`$ | [Bounds (2)](bounds.md#2-an-unconditional-bound-in-this-model) |
| Exact masks | $`\Omega(m^3)`$ | [Prior exact argument](../mf-mixed-motion/prefix.md#1-statement) |
| Just the two label-constant masks per position exact, remaining masks within fixed $`\eta\lt1/2`$ | $`\Omega_\eta(m^3/\log^2 m)`$ | [Haar (5)](haar.md) |
| A common minimizer of all individual mixed entries on $H$, fixed $`\eta\lt1/2`$ | $`\Omega_\eta(m^3)`$ | [RED (2)](../mf-red/masks.md#1-the-test-and-bounds) applied to one translate |
| Ordinary mixed permutahedron, $`\eta\le c/m^2`$ for fixed $`0\le c\lt1/2`$ | $`\Omega_c(m^3/\log^2 m)`$ | [Haar §1](haar.md#1-the-same-earlier-bits-at-all-labels) |
| Ordinary mixed permutahedron, $`\eta\le m^{-2-\gamma}`$ for fixed $`\gamma\gt0`$ | $`\Omega_\gamma(m^3)`$ | [Bands (20)](bands.md) |

**Why full faces suffice for the first row.** Choose a generic mixed price with a unique minimizing translate. For each prescribed test correct this price by bank terms to vanish on all its winners. A sufficiently small positive multiple preserves that entire winning face while selecting the same added point. The active direction space has codimension $`pm+m^2`$ over each such face. The available lift slacks on the fixed translated atoms recover all centered binary products. Apply [CHECK's product count and random enlargement](../mf-check-sharp/review.md#counting-products-in-a-subspace) at `6dd708330572f4ef982f24e467cb1251dfa4b244`. This directly improves the two-copy transfer in [SWITCH](../mf-switch/cost.md#1-a-face-of-the-sum) at `851d18613438e6e65667d2704ecea340d1fba92c`. The previous review concerns the source count. This transfer has no independent verdict.

**Where numerical loss enters.** In a weighted prefix normalize the target coefficient to one. Let $K$ bound the sum of the nonnegative coefficients and let one fixed point of $H$ have loss at most $\zeta$ on each mixed price. On eligible translated atoms the exact support payment is the target hit bit plus a row shift in $`[0,\Delta]`$ with $`\Delta=K\eta+\zeta`$. On all translated atoms it is at most $`L=K+\Delta`$. Preserving supports alone requires actual zero misses. [Bounds (3)](bounds.md#3-a-cubic-bound-at-positive-tolerance-for-controlled-prices) gives a sufficient numerical separation by recovering covers. [Bands](bands.md) sharpens it by scoring hits against paid misses on independent label prefixes. Any inverse-polynomial $\Delta$ suffices when $L$ is polynomial. The bound only needs these payments, one set of columns fixed before any row.

With two exact pooled lower bounds, earlier constant masks instead expose actual faces. They require the same prefixes at every label. The resulting numerical estimate uses a normalized conditional sign sum. [Haar §5](haar.md#5-two-logarithms-in-the-single-column-estimate) shows that this sum alone can grow as the square of a logarithm. No corresponding saving in the total lift follows. The [tag argument](../../reports/2026-12-30-213651-tags.md) at `3ca2b76201f984cc68a6bfb57937487e7a839761` permits coupled directions under different hypotheses, including exact masks. The two constant masks here are extra assumptions when all even inequalities may fail.

## 2. How the weighted prefix test can fail

Both examples use the same active body at a given $\eta$. A regular part gives the prescribed faces. Three additional pieces cost $`O(pm)`$ and lose strictly on every one of those tests. One point attains $`-\eta`$ simultaneously at every mask. Thus an unpenalized sum of $h$ unit masks really loses $`h\eta`$, even though all but the target vanish on eligible atoms. In particular the loss need not concentrate at the last payment.

* [Adverse (9)–(14)](adverse.md) uses a mixed addition of cost $`O(m^2\log m)`$. One point of the addition within $`1/4`$ of minimizing every truncation forces the first coefficient to dominate. Exact minimization forces growth at least $`(8m^2/\eta)^{k-1}`$ at the last step of a list of length $k$. A single table of $`O(m^2\log m)`$ products pays all these prices exactly on every point, including fractional sums and mismatched simplex corners. This covers all orders and masks and permits compatible nonnegative bank penalties, including fixing earlier bits or deleting labels. There is no uniform inverse-polynomial allowance for the old truncation proof on arbitrary additions.
* [Ordinary (15)–(19)](ordinary.md) uses only the permutation hull of $`(1,\ldots,m^2)`$. The tested prices follow any row order and any column order inside each row. Completed rows before the last use one mask each, the last can use all masks, and the nonnegative weights are nonincreasing. These prices include all common-minimizer truncations of the row-ordered experiment without extra margin penalties. Exact payment width is $`O(m^2\eta^{-2}(1+\ln(1/\eta))\ln(2m))`$, hence within counting order at every fixed positive $\eta$. The proof also permits the transposed experiment.

The upper bounds include **all columns for the specified prices**. They provide neither a subcubic lift of the sum nor a counterexample to a cubic all-price lower bound. The best decision left by these tests is to examine nonnegative prices of comparable weights on a partial grid with independently chosen masks **within** many rows, without imposing a common optimal translate. For the ordinary permutahedron this removes the aggregation of completed rows in §1 of its proof. A second precise gap is the tolerance range between cubic cost at $`m^{-2-\gamma}`$ and subcubic payment width for the tested rows at $`m^{-1/2+\gamma}`$ for fixed $`0\lt\gamma\lt1/2`$.


## 3. Evidence and priority

The argument distinguishes support covers, numerical factorizations and extensions. For comparison see Fiorini et al. [v2, §2, (2)](https://arxiv.org/pdf/1111.0444v2#page=9) ([journal](https://doi.org/10.1016/j.disc.2012.09.015)) on covers and Braun et al. [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) ([journal](https://doi.org/10.1287/moor.2014.0694)) on a polyhedral pair. The exact slacks here have no constant remainder when pulled back from a lift. Restricting to a subset of supporting prices need not retain the all-price cost. The [exponential estimate](haar.md#3-self-normalization-with-no-precision-bound), [sorting lift](adverse.md#1-conditioning-on-the-mixed-addition) and [partition comparison](ordinary.md#5-comparisons-and-verification) include primary locators. The complete bipartite lift is reused from [the parent](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/dense-mixtures/uniform.md) at `bcc45c9f1a86fdc5ef9403eb651c5b9d101dba35`.

I compared published program evidence and searched the history, academic graph, semantic index and current sources for shifted nonnegative rank, weighted support covers, summand motion, self-normalized martingale transforms and deterministic point queries. The local sources included S2AG CS v2 of 10 November 2026 with both endpoints in CS, citing year from 2020 and abstracts from 2018, arXiv 316 through 29 December, Crossref to arXiv of July 2026 and selected 30 December updates. Reference and citation checks used the preprint and journal identifiers where resolved. The local S2AG slice gave incoming and outgoing counts of 20 and 0 for Fiorini et al., 17 and 0 for Braun et al., 35 and 0 for Goemans, and 20 and 0 for Nelson et al. Crossref gave one incoming for Nelson et al. The self-normalization paper and the count-min journal identifier lacked resolved S2AG data in these checks. I did not verify separate preprint identifiers for Goemans or the count-min paper, resolve all edition differences or establish priority. The hand deductions use the stated hypotheses and local proofs independently of search coverage.

**Verification.** The proof notes give exact replay commands, local assumptions and output counts. All 25 declarations in [Near](Near.lean), [Bands](Bands.lean), [Haar](Haar.lean), [Marker](Marker.lean) and [Ordinary](Ordinary.lean) passed with Lean 4.19 at trust zero and warnings fatal. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. All four exact-arithmetic replays passed. These are checks of local inequalities and finite instances. Geometric reductions, factor widths, general probability arguments and the resulting asymptotic bounds are hand proofs awaiting independent review.

| Check | Scope |
|---|---|
| [Bands](bands.py) | All 65,536 two-bit supports, selected larger trees and 13,824 three-label tests |
| [Haar](haar.py) | Conditional pairing identities up to four bits and a first-success construction through 160 bits |
| [Adverse](example.py) | All two-by-two orders, 18,432 restrictions and 2,228,224 regular numerical payments |
| [Ordinary](ordinary.py) | 8,064 permutation and payment cases at sizes two and twelve |

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-near-masks
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
