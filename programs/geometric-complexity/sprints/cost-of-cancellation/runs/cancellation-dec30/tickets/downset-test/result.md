# One price with many correlation winners

**Decision for the signed circuit obligation.** The proposed projection statement is false. The stronger comparison bound holds for arbitrary winners by a different argument. This is an author candidate, with independent verification and literature priority open.

Let $L$ be the number of distinct winning Boolean words at a single real price and $`\ell=\log_2 L`$. Assume the circuit computes exactly, on all real prices, the scalar support of a hull of Boolean singles and all unordered pair products. Fix any signed affine and binary maximum DAG first. The price may be chosen afterward. For growing $L$ the [general proof](fibers.md) gives

```math
\#\{\text{distinct physical maxima tied at that price}\}\ge(1/8-o(1))\,\ell^2\log_2\ell .
```

For bounded absolute error on the entire real space count ties in the exact recession graph. The face count underlying this result applies to **any** $L$ distinct words. To use the gate bound at a price one takes the entire set of maximizers. Function values suffice, with all ties retained regardless of cancellation or fan-out.

| Question | Evidence and first limit |
|---|---|
| Do projections and flips guarantee a downset of size $`L^c`$ with fixed $`c\gt0`$? | [No](chains.md). Adjacent implication penalties expose exactly $`(m+1)^r`$ words on $rm$ labels. The largest downset after any such operations has $`3^r`$ words. Its best exponent is $`\log 3/\log(m+1)`$. In unrestricted dimension three is the exact guarantee for $`L\ge3`$. |
| Do all individual extensions provide the required simultaneous prefix witnesses? | Even strong shattering of each extension permits three selector coordinates on a single chain. Their three singletons can never occur together after flips. In contrast the sparse layer retains at least $`\sqrt L`$ words in a downset. The [exposed parity control](chains.md#controls) counts every auxiliary label and achieves $H=L$ by deletion. |
| What survives the obstruction? | [Interleavings](chains.md#an-alternative-count-on-these-very-faces) give $`\Omega((rm)^2\log r)`$ ties on products for $`r\ge3`$. [Integral selector coordinates](selectors.md) give the desired order when a large projection is shattering-extremal. Affine independence alone fails to isolate the four even patterns on three selector bits. |
| What replaces simultaneous prefixes in general? | Select many disjoint large fibers with triangular selector patterns. One quadratic function supplies a simplicial cover of **each** payload hull. Integer sums require many cells. Vary only the linear parts independently on the different fibers, realizing their product in one set of directions. See [Sections 2–4](fibers.md#2-many-large-fibers-with-integral-selector-coordinates). |

The [previous one-price proof](../identified-inputs/ties.md) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8` lost a factor $`(\log\log\ell)^2`$ for general families. The gate and face estimates here remove that loss. The same log face count prices a positive linear lift even after an arbitrary common Minkowski addition. These results use unrestricted real prices, no oracle, and no bound on coefficient length. They imply neither a running time bound nor superpolynomial cost.

## Comparisons and next decision

* The [historical prefix proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` supplies the derivative-compatible record argument and the full-cube coefficient $1/4$. The [current overlapping orders](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e` reach $1/2$ on a specifically constructed face with mode and count labels. This ticket improves the guarantee **uniformly over arbitrary winning families**. It does not improve the strongest whole-cube coefficient.
* [Stanley, Corollary 1.3](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf#page=4) and [Mészáros and Rónyai, Proposition 2.1](https://arxiv.org/pdf/1211.0732v1#page=5) provide the order-ideal and tree precedents. [Moran and Rashtchian, Section 2](https://arxiv.org/pdf/1511.08245v3#page=3) discuss downshifts and Hilbert functions. A downshift may move different rows differently. The ticket permits a common mask and coordinate deletion.
* [Chalopin et al., Theorem 3.2](https://arxiv.org/pdf/1812.02099v2#page=5) give the connectedness characterization of Bandelt et al. [Jeavons, Cohen and Gyssens, Proposition 5.4](https://www.lix.polytechnique.fr/~richoux/teaching/Jeavons-Cohen-Gyssens-97%20-%20Closure%20Properties%20of%20Contraints.pdf) give the majority decomposition. The checkout also uses the [intersection argument](../../../../../../../../branches/affine-median-source-charts.md#relations-on-a-binary-domain-closed-under-majority) at `956d99050bf7caac34831782a8f2c2a006a9749d`. Here first changes along a walk supply integral selector coordinates.
* [Hanneke, Theorem 11](https://proceedings.mlr.press/v247/hanneke24a/hanneke24a.pdf#page=46) supplies a majority path. We also control every rejected branch after fixing the later selector bits. [Bliss and Su, Section 1](https://arxiv.org/pdf/math/0310142#page=1) discuss vertex simplicial covers and study full cubes. The [wall basis comparison](../wall-bases/walls.md#comparison-and-finite-controls) at `1c9ba44fbf5a95054296c97af4289ce4a943192a` uses such covers in a different setting. Here the cells cover arbitrary Boolean fibers.
* [Gonçalves and Radchenko, Corollary 2](https://arxiv.org/pdf/2607.01458#page=2) records the sharp sumset theorem, including the Boolean case already known in 1985. [Mirrokni et al., Section 1](https://arxiv.org/pdf/1512.08602#page=2) discuss the empirical approximation argument. We use them together for integer points in dilated cells. [Section 6](fibers.md#6-independent-asymptotic-sumset-argument) supplies a separate asymptotic coupling proof with no exact sumset theorem as premise.

The first remaining quantitative question is whether one can improve the universal coefficient. In the present argument $t$ selector bits leave a guarantee near $`\ell-t`$ payload bits of entropy, and rounding with a sublinear sample budget yields about $`\tfrac12\log\ell`$ bits per unit of payload entropy. A concrete test is to allow selector labels to serve in earlier payloads without new mode bits while maintaining small simultaneous upper cells. Separate quadratic functions per group would require unavailable cubic coefficients. No additive charge between base prices has been justified.

**Search coverage.** Queried the shared program and local history, semantic paper index, title index and both directions of the offline citation graph for the relevant preprints and published identifiers where resolved. Searches covered order ideals, shattering and downshifts, majority, regular triangulations, eluder dimension, sumsets, approximate Carathéodory, simplicial covers and correlation faces. The local discovery sources report S2AG CS v2 dated 2026-11-10 with both endpoints in CS and citing year at least 2020, abstracts from 2018, Crossref to arXiv 2026-07, and arXiv snapshot 316 with updates through 2026-12-29. The graph did not resolve an S2AG record for the small VC-dimension preprint or the July 2026 sumset preprint. Many older entries lacked outbound references. Public paper lookups supplemented those gaps. The requested index additions remained pending at writing. The original Landau et al. scan and the modern corollary were checked separately. Full coverage of older proceedings, the Hajela–Seymour original and alternate editions remains open.

## Replay and proof boundary

Run from the repository root in this checkout. The Lean files use the pinned toolchain and the adjacent mathlib build.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/downset-test
python3 -B "$t/chains.py"
python3 -B "$t/selectors.py"
python3 -B "$t/fibers.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Chains Selectors Sums Lifting; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$file.lean" || exit 1
  done
)
```

[Chains.lean](Chains.lean) proves the singleton obstruction and capacity from height witnesses. [Selectors.lean](Selectors.lean) proves the integer penalty and [Sums.lean](Sums.lean) the encoding count given samples. [Lifting.lean](Lifting.lean) proves that one real quadratic is non-affine on **every member of any finite list of affinely dependent configurations of distinct Boolean words**. A minimum-support affine dependence would yield a smaller one by multiplication with a separating bit if all pair moments vanished. The file then avoids the resulting finite collection of hyperplanes. Its ordered pairs can be combined into unordered coefficients, with diagonal terms absorbed into singles. All nine checked theorems report only `propext`, `Classical.choice` and `Quot.sound`.

The Python checks and their sizes appear with the individual proofs. They include exact rational supporting planes for every nonempty three-bit family, a complete six-bit exposed family with 16 independently selected joint faces, and the separate four-bit and chain tests. The dimension and selection estimates, coverage by upper cells, probability and entropy arguments, asymptotics and circuit transfer remain hand proofs.
