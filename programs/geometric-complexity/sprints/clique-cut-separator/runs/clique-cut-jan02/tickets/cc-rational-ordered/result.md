# The price of proposing supports for one substitute

**RATIONAL · author candidate · 2 January 2027 UTC · [slack](../../../../../../OBLIGATIONS.md).** On the [whole signed test](../../../../MODEL.md), at fixed singleton cutoff, even the support bits used by positive components of a polynomial list require rational approximation degree $`\Omega(\sqrt{r/\log r})`$. A family of examples attains this degree scale. Constant-depth Boolean readouts of the specified kinds fail even at quasipolynomial cost. **Polynomial or quasipolynomial price with unrestricted support circuits remains open.** There is no unrestricted separator lower bound here.

## One allocation, exact signs

Use [the earlier support lift](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd`. The circuit can inspect both unsigned fields on every edge, distinguish all labels, break every tie arbitrarily and change its list between encodings of the same array. It supplies supports, permitting an arbitrary simultaneous allocation of real masses and pairs. Only one substitute must work at a required corner. It may depend on the input. The same allocation must work at every word.

For $`k=3r`$, cutoff $`b\ge2`$, $P$ proposed sets and $C$ circuit gates including decoding and generation, pay
```math
 O\left(N+C+P\left(k^2+\sum_{j=0}^{\min(2b,k)}\binom kj\right)\right)
```
inequalities. An indexed list pays for all positions and their use. Generator costs and bit bounds are given with each construction. Slot coefficients need $`O(w+\log(k+b))`$ bits for field width $w$. Each normalized positive component has singleton readings in $`[1/b,1]`$ on its support, zero elsewhere, nonnegative pairs bounded by one, row and total equations and nonnegative losses through size $`2b`$. Larger cuts with more than $`2b`$ supported labels have strictly positive loss. The earlier proof gives a separate rational square certificate of base degree at most $`4b+2`$ for each slot. Multiply by the component masses and add the actual losses. No common multiplier or prescribed hidden law is used.

At binary corners the list wires are forced. All pairs sum exactly to the original differences. Zero masses admit every cancellation encoding of zero. A negative entry or any strictly negative loss prevents acceptance. Exact recovery preserves the common winner, every tie and every strict losing value. The gap is free. Concatenating the priced lists gives one sound branch covering their union. An upper bound on examples gives no further completeness guarantee.

## What is settled

| Evidence | Finding and limit |
|---|---|
| [Active-slot ratios](ratios.md) · `cbc348f337a36610bc435fe412cd86e9d66da294` | With independent rational approximants even allowed poles off their live inputs, $`D=\Omega_b(\sqrt{r/\log(P+1)})`$ for fixed $b$ and $`\log(P+1)=o(r)`$. This also applies to supplying normalized singleton estimates for one chosen allocation. A polynomial list attains the order on the specified path examples under the stated cap. The lower bound concerns dependence on input bits, separate from the degree in the cut word. |
| [Endpoints](endpoints.md) · `94d7000bfbf13d1d3a63a019c72fc5432643c038` | On unsigned full-support examples, real polynomial approximation of all proposed membership bits requires degree $`\Omega_b(r/\log(P+1))`$ at fixed cutoff. Both degree methods exclude polylogarithmic degree at polylogarithmic cutoff and quasipolynomial list length. |
| [Path tests](path.md) · `c0a9a058e396b8c5eb1e1b566acc738fe75b333a` | Constant depth with unbounded AND, OR and negation, even allowing gates for one fixed prime modulus, needs more than quasipolynomial total list and circuit size. Full-depth prefix calculations give polynomial lists on those examples. |
| [Signed bands](bands.md) · `b60e23eb618c20235a7080d1ba196fd96e5397cc` | The paired encodings alone force approximate polynomial degree $`\Omega_b(\sqrt w)`$ at fixed cutoff for subexponential lists. After canonicalizing these very arrays, a borrow yields an exact degree-two readout. The endpoint test avoids this dependence on duplicate encodings. |
| [Adaptive pair reads](match.md) · `fc55b97372ff64cdcf65907252e73f900e2b63f1` | Even at a fixed singleton profile and positive entries, a short list can need quadratically many joint pair reads. A full scan and an asymmetric weighted design meet the bound there. |
| [Fixed-mass boxes](boxes.md) · `b9e1bf1ec06a5f420ad5ff15106b6504a9cf5b03` | With $h$ free variables, one recovered list of $`O(k^2+3^h)`$ pure supports covers every genuine perturbation. A fixed list ignoring the perturbation needs $`3^h/\mathrm{poly}(h)`$ slots at fixed cutoff for growing $h$. Active reading of the perturbation serves the lower examples with $`O(k^2)`$ slots. |
| [Uniform completions](rounds.md) · `d49d7e35a2d3fc947eae8ecf69289e83c9002a74` | The entire hidden half of the rare layer has polynomial price by increasing the cutoff to $`128b`$. At the original cutoff a genuine starting support rule transfers through $d$ rounds with $`p_0 k^{O(d)}`$ positions. This includes the switch and cycle tests. The hypotheses do not supply starting supports for arbitrary laws. |
| [Conditional pools](pools.md) · `a6184c8e1a8934e23d83df33e5a0959fbb7a9790` | One ordered, polynomial weighted list of pools works for every excluded hidden set of the stated size. Exact conditional corrections retain every pair mean and a half-frequency floor for each available label. The polynomial fallback below the absolute threshold has a very large constant exponent. |

The strongest restriction above starts with a slot whose one-hit tests force accurate predictions at every endpoint. Its identity can vary with the input. Within its successful rows only, complement large character subsets separately on each path and multiply by the slot's individual denominators. The resulting low-degree columns have too little dimension to account for many orthogonal rows. The matching construction simultaneously recenters prefixes using a weighted list of sign changes and a short enumeration of interval partitions. This explains both the obstruction and how polynomial circuits can escape it.

## Shared tests and distinctions

* The [opening controls](../../../../controls.py) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e` and [our replay](boxes.py) include the equal-pair parity laws, $`t=2`$ tie, $`-2^{-j}/8`$ perturbations through $`j=2048`$, and free $`t=5/2`$ example. Cutoff four on the positive singletons covers the parity laws, tie and free point. The negative tests fail on a five-label cut.
* In [coupling (2)](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at `40d790857fd93590e367000b2fee15cab73212bc` the unit loss is detected at fixed mass and singletons. The four changed bits produce homogeneous loss $`-1`$. The tie and positive neighbor have explicit representatives. We checked 48 encodings with repeated literals and separately reconstructed all 96 genuine tests and excluded four deficits in the shared callback. The box proof uses [the common kernel identity](../cc-marginal-coupling/faces.md#all-completions) at that same pin. MARGINAL requires an affine assignment for every generating law in its lower bound on coupling private projections. Here whole-support generation can see all bits and need only cover one witness.
* [MARGINAL's selected completeness](../cc-marginal-coupling/choice.md) at `46c51760fcdda8cb89da0e0135eb0dc4e315a793` already covers the coupling examples by a different lift. [MOMENT's contemporaneous recovery](../cc-moment-joint/face.md) at `fc1d272a1131af2265db267d54b2229ab9438cc9` also recovers the literal partition without advice, by comparing candidate mates. Our added claims concern the ternary cone of genuine readings, paid pure supports and the cost of ignoring the residual digits.
* The [supervisor's history compression](../../reports/2027-01-02-outside.md) at `e58f15ef6aa27e60f1c69a575ce1325130133d8a` proposes a quadratic list per starting support independent of the number of draws. The stated independence step requires a genuine starting law and a fixed occupied count before each draw. Counts varying between hidden masks can bias the conditional law. Our round charge keeps the product and uses none of that separate improvement.

## Attribution and verification

The probability and rank methods have established antecedents. [Smolensky, Lemmas 3–4](https://people.cs.umass.edu/~immerman/cs601/Smolensky.pdf#page=4) supplies the monomial comparison to contrast with the real multiple-denominator argument. The exact total-function estimates in [Kothari et al., Theorem 4, version 3](https://arxiv.org/pdf/2601.08727v3#page=7) have different quantifiers. The only external circuit bounds needed in the depth argument are [Håstad, Corollary 3.2](https://people.kth.se/~johanh/paritycorr.pdf#page=4) and [Smolensky, Theorem 2](https://people.cs.umass.edu/~immerman/cs601/Smolensky.pdf#page=5). The other calculations are derived in their notes with theorem locators for comparison.

Checked shared semantic and history searches, original same-run files, [academic records](../../../../../../../../graph/knowledge/README.md#academic-graph) and primary texts on 2 January 2027 UTC. Topics included weighted designs, inclusion moments and sampling, matching observations, dual polynomials, direct products, parity and rational degree. The academic snapshots were arXiv release 316 with updates through 29 December 2026, July 2026 Crossref links and S2AG CS v2 of 10 November 2026, with citing year at least 2020. Searched references and citations where available, including arXiv math/0502473, 1302.4295, 0803.4516, 1011.4935, 2310.08004 and 2601.08727, plus DOI records for the design, matching and circuit comparisons. Some editions and DOI links were unresolved, reference lists were sometimes empty and the local historical index warned of staleness. These searches do not establish priority.

The nine Python files are exact finite controls. The seven Lean files check 19 supporting declarations with trust zero, reporting only `propext`, `Classical.choice` and `Quot.sound`. They do not formalize the assembled geometric implications or their asymptotic charges. Independent review remains open. First review the passage from one positive slot through the prescribed endpoint extensions to the rank estimate with arbitrary denominators. The opposite list and its degree estimate should be checked against the very same cap.

**Stopping evidence.** The ordered rare-layer and fixed-mass tests have priced witnesses. The proposed bounded-depth and low-degree methods have counterexamples covering their full stated scope, even with every bit available and arbitrary continuous allocations. The first missing implication is a short paid rule with unrestricted readout on every genuine input. A distinct next test would allow the readout to compute all prefix sums and comparisons and ask whether a list for the ternary cone can handle arbitrarily overlapping long terms without a private variable per term. Neither the fixed-list count nor a single column tests that case.

## Reproduce

```sh
set -e
S=programs/geometric-complexity/sprints/clique-cut-separator
D=$S/runs/clique-cut-jan02/tickets/cc-rational-ordered
python3 -B "$S/controls.py"
for f in "$D"/*.py; do python3 -B "$f"; done
node graph/github_math.cjs "$D"/*.md
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in "../$D"/*.lean; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
 done)
```
