# Real sign recovery with non-affine symbols

**BUILD · candidate barriers. The full design question remains open.** I found no sign system with $`m/(\sqrt u\log u)\to\infty`$, $`m\le u`$, $u$ outputs and $`O(u)`$ slots of at most $u$ letters each. I can exclude this scale under either of two separate tests, with arbitrary real multipliers and cancellation in both. There is a common example where the direct extensions of both arguments fail. No unrestricted lower bound or faster grid bank follows.

## Decision and assumptions

On every sign word $x$ a slot selects one fixed scalar form of arbitrary real $`m\times u`$ data by its symbol. Multiply by any real number depending on the word, send along the fixed real output direction and add all contributions. Allow a fixed basis and one common diagonal of parity tags before undoing it. Full recovery requires each $`e_s \tau_s(x)x_i`$ to be in the joint vector-function span by testing matrix units. No independence or norm condition on the forms, number of cancellations or computation of addresses enters this requirement. No randomness, data-dependent choice of labels, prior observations or error is needed. Probabilities in the proofs are auxiliary laws on the word set.

* **Any symbols.** [Group bound (2)](blocks.md) and [oblique bound (4)](tests.md) force $`m=O(\sqrt u\log u)`$ for bounded groups with pairwise output subspace projection norm $`O(1/\sqrt u)`$, including bounded-condition distortions. The precise test allows more general dual vectors, splitting, and projection to $`\Omega(u)`$ outputs. Escape requires many approximate linear relations in the sense of [tests (5)](tests.md#what-an-escaping-family-must-permit). The [initial estimate](conditioning.md) also explains why changing one letter at one word can give full frequency span at unchanged cost.
* **Any directions.** [Pair bound (2)](pairs.md) charges actual intersections, with no bound on angles. [Joint bound (2)](joint.md) permits putting repeated or correlated addresses together. In particular, if groups contain at most $`O(\sqrt u)`$ slots and for every pair of different groups each pair of tuple letters has probability at most $`O(\sqrt u\log u)`$ times the product of its marginals, the same bound on $m$ follows. Test on uniform words or any law of entropy deficit $`O(\sqrt u\log u)`$. The quantitative inequalities apply without this likelihood hypothesis, but their right sides can then be large.
* **Blocker.** [The direction family](limit.md) defeats the test even under arbitrary linear images retaining a positive fraction of the rank, deletion of $o(u)$ original slots and additive splitting into $`O(u)`$ pieces in bounded groups. [Nonlinear windows](windows.md) also defeat the direct whole-slot grouping bound. The [four-dimensional version](adaptive.md) allows even word-dependent groups when each event records fixed slots and letters, for nonvanishing multipliers. The basic cell counts pass on every subset of words. Most permutations of the same tuples nevertheless fail recovery for **all** forms and multipliers by zero-pattern counting. This example is a negative control, with no claimed design.

For the [register](../../../../../../OBLIGATIONS.md) the scope is `construct`, real measurements only. No other program conclusion is intended. The missing implication is that *actual recovery* would force a cheap decomposition or some other loss beyond the address and direction statistics. A distinct test would use the assignment of words to tuples, asking whether linear combinations of responses followed by support decompositions can reduce the right side of joint (2) below $`mu/2`$ on the adverse permutations. Recording only the slot letters on each event has a proved obstruction.

## Ordinary grid lift if the sign system exists

Take a single slot bank at size $u$ with $`n\le C u`$ and all $`2^m`$ signs valid on the full rectangle. Let $`p=\lceil u/m\rceil`$ and $`b=\lceil\log_2(u^4)\rceil`$. Tile the rows of the arbitrary real square datum $W$ into $p$ blocks of height $m$, padding the last data block with zero rows. Store every form of the rectangular bank separately per block by composing with this fixed restriction. The results are scalar products with fixed square matrices. Charge even unused or duplicate labels. There are at most

```math
              p n u\le 2C u^3/m
```

labels, at most $`u^3`$ eventually along the requested sequence. No additional bank is needed for digits.

For the request block $a$ let $`x_l`$ be twice its binary digit vector at position $l$ minus the all-ones vector. Padding signs are immaterial. On its real rows

```math
       2a=\sum_{l=0}^{b-1}2^l x_l+(2^b-1)\mathbf 1 .
```

Use all $b$ calls and one all-positive call per tile, undoing the tags and basis in each answer. Choose the **union** before observing any value. Repeated labels cost once and their coefficients can be added. Combining these answers with the displayed weights, summing tiles and dividing by two recovers every entry of $`W^\top a`$ for every grid request and every real matrix. The worst union size is at most

```math
        p n(b+1)=O(u^2\log u/m)=o(u^{3/2})
```

under the proposed growth, including rounding and every correction. This implication is conditional. The lower bounds here are on the possibility of a slot presentation, with no conversion of a lower bound on slots into one on distinct measurements.

## Comparison and attribution

* The [published supervisor calculation (1)–(2)](https://github.com/amcnamara/research-complexity/blob/f6c87955db7afdfb2ba625efc59032723e1990e1/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/reports/2026-12-31-slots.md) assumes small binary frequency spaces. These tests impose no such requirement. The [earlier BUILD proof](https://github.com/amcnamara/research-complexity/blob/2ad94bc4d09a8f32109e64b5075b42851581e685/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build/signs.md) and [its independent review](https://github.com/amcnamara/research-complexity/blob/b98e6700d9a2b9a44e361f7138a998e9e36a3da7/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-check-build/review.md) give rectangles of polylogarithmic sign height and a multistage grid design. The [checked signed construction](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) also composes stages. Neither grid result asserts the single large rectangle investigated here. Ordinary disjoint sign blocks, at most logarithmic width per table, fit the bounds. Under arbitrary invertible measurement mixing retest the actual directions, letters and joint supports. A fixed change can destroy a slot presentation or change its cost.
* [Liu, Courtade, Cuff and Verdú, Theorem 1, equation (5)](https://arxiv.org/pdf/1605.02818v1#page=2) treat a relative entropy form of Brascamp–Lieb for given channels and measures. [Blocks (3)](blocks.md#1-a-sign-law-controlling-every-subsequent-reweighting) has that form for address variables. The selection of a near-uniform reference law with a rank penalty and its use for all reweightings are proved here.
* [Cohen and Peng, Definition 2.2](https://arxiv.org/pdf/1412.0588v1#page=5) give the Lewis weight relation to statistical leverage. [Manoj and Ovsiankin, v2, Section 3.2](https://arxiv.org/pdf/2311.10013v2#page=18) discuss block Lewis weights for matrix block norms. Here a common contraction on outputs at each word bounds the sum of weighted response matrices while retaining target trace. The variational and limiting proofs in [pairs](pairs.md) and [joint](joint.md) are self-contained.
* [Rónyai, Babai and Ganapathy, Theorem 1.1, proof on page 5](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=5) give the polynomial zero-pattern bound used in [windows](windows.md#the-assignment-of-tuples-to-words-matters). The application counts which word permutations could be served even with a redesigned real dictionary. The same technique already counts real dictionaries in [INFORMATION's regional test](https://github.com/amcnamara/research-complexity/blob/ec1ef7703daa3edfcc6fb5792f3f0da248835b54/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information/local.md) and [CODE's batch test](https://github.com/amcnamara/research-complexity/blob/9a89bdf72791b72cc7e984829e7b2932b909f9ab/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-code/batches.md). Here the tuple multiset is kept fixed so all subset counts and the obstruction to regrouping survive the permutation. The [VECTOR estimate](https://github.com/amcnamara/research-complexity/blob/9a89bdf72791b72cc7e984829e7b2932b909f9ab/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector/layers.md) tracks differences and coordinate restrictions of functions. The common output weights here charge pair intersections instead.

I checked the published index for tagged parity tables, conditioning and zero-pattern arguments and used semantic search for entropy contraction, leverage and zero patterns. The local academic graph covered S2AG CS v2 of 10 November 2026, July Crossref links and arXiv snapshot 316 with additions through 29 December. I checked citation and reference records under the linked arXiv identifiers and the [ISIT](https://doi.org/10.1109/ISIT.2016.7541459), [STOC](https://doi.org/10.1145/2746539.2746567) and [JAMS](https://doi.org/10.1090/S0894-0347-01-00367-8) identifiers. Outgoing local reference records were empty, citation coverage differs by edition, the JAMS identifier had no resolved local match and I did not verify a separate published edition for the block-norm preprint. These comparisons leave priority open. The estimates in this ticket have author verification only.

## Replay and coverage

Run the six files below with `python3 -B` from this directory. They use the standard library.

| File | Checked |
|---|---|
| [check.py](check.py) | All $255$ nonempty three-bit subsets per price, $746$ overlaps, $98{,}304$ scalar identities with cancellation and the exceptional word |
| [stress.py](stress.py) | $65{,}568$ entropy inequalities, $15{,}625$ two-mode comparisons and rare leverage through $`2^{2000}`$ |
| [directions.py](directions.py) | $1{,}024$ sheared pair tests, $65{,}536$ support pairs, $3{,}431$ Cauchy minors |
| [pairs.py](pairs.py) | $396$ exact overlap comparisons with noncommuting weights and a regularized rank drop from three to one |
| [windows.py](windows.py) | $459{,}719$ torus boundaries, $972$ intersections, $283$ translation counts and $65{,}535$ four-coordinate projection checks |
| [digits.py](digits.py) | Matrix coefficients on all $256$ and $531{,}441$ grid requests at $u=2,3$, plus edge cases through $u=17$ with short final blocks |

[SymbolCharge.lean](SymbolCharge.lean) covers the relative entropy and smoothed overlap inequalities and the two summations in the first estimate. [GroupCharge.lean](GroupCharge.lean) covers the entropy remainder and contraction from stationarity and minimality, support arithmetic and the coordinate inequality for one restricted covariance. [PairCharge.lean](PairCharge.lean) covers the symmetric pair charge with general dimensions, the trace arithmetic and the single-cell energy assembly. All thirteen printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The optimizations, matrix arguments, control families, grid implication and asymptotics are hand proofs. The finite checks do not verify the asymptotic results independently.

Run from the repository root with the checkout's Lean 4.19.0 toolchain and sibling Mathlib packages.

```sh
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in SymbolCharge GroupCharge PairCharge; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true \
    "../programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-build-symbols/$file.lean" || exit 1
done
```
