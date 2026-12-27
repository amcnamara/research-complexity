# Concentration of local sums on square positives

**ORACLE · [locality](../../../../../../OBLIGATIONS.md) · candidate.** The answer is **yes in both cases**, with exponent optimal in order. [Equation (6) and its proof](powers.md) are at `aed723a49dd785655dc160ed677268652d4dad10`. The same source gives an absolute exponent constant, calculated explicitly in [the range extension](range.md#short-parities).

## Guarantee and limits

Set $`N=2^n`$, $`s=n^2`$, $`H=s\log_2s`$ and integral $`B=\Theta(n^4\log_2 n)`$. A single distribution on truth tables $X$ depends on $n$ alone. Every draw has an address circuit with at most $s$ paid gates. For each fixed $`u\ge1`$, $`0\lt\epsilon\lt1/2`$ and all sufficiently large $n$, every fixed list of at most $B$ functions satisfies
```math
 \Pr\!\left[\left|\sum_j f_j(X)\right|\gt \epsilon B\right]\le 2^{-H/2048}
```
provided the functions take values in $`[-1,1]`$, each uses at most $u$ raw positions, and each averages to zero on its own fair private bits at every fixing of the others. Private bits occur nowhere else. Arbitrary sharing of the other positions is allowed. Take every bit private for the disjoint case. The probability is over the whole draw. Conditioning the draw on arbitrary shared values is a different demand.

For any prescribed pattern on **any** $B$ distinct addresses, including a subspace or part of one, the same bound holds for agreement on more than a $`(1+\epsilon)/2`$ fraction. Use the signs of agreement. It also bounds the probability that both endpoints agree on that fraction of $B$ disjoint pairs, using their parity signs. This covers the [adverse pairs in the address report](../../reports/2026-12-27-123944-address.md#limits-and-comparison). In the reverse direction every law has a heaviest atom of mass at least $`2^{-O(H)}`$ by counting gate descriptions. Directing signs toward that atom on the same addresses gives the order limit. Choosing signs after seeing the sample defeats every law. With shared positions, replacing private centering by unconditional uniform centering also fails by repeating one common sign.

## Why the exponent improves

* [The earlier calculation](../mag-oracle-isolation/cycles.md#small-parity-biases-at-the-paid-threshold) at `ccec1445f87b2a549af43513b32a58ef7c1762ff` and [CHECK's independent lookup](../mag-check-counts/review.md#a-cheap-source-of-signs) at `cbe5dad14e969ee505cc0faab07cfe682cac2a69` give bias $`2^{-40n}`$ through $`O(n/\log n)`$ positions. The [supervisor's address lift](../../reports/2026-12-27-123944-address.md) at `0fd5d85db07174052af3f0cfb1648b8e1ac31d8e` reaches exponent of order $`n\log n`$. My [first law](load.md) at `cfb0659f8c7597ef09bd6553ab43051892898c98` gives exponent of order $`n^2/((\log n)^2\log\log n)`$. Its zero functional prevents the target at that dimension.
* In [the power construction](powers.md#why-three-blocks-of-powers-work), three shifted polynomials force a full Vandermonde system for every tested set. This prevents vanishing of the trilinear form on a product of three subspaces of small codimension. A rank estimate then bounds the bias per product. The shared lists cost $`o(n^2)`$ gates. Each independent triple of wire choices costs two ANDs plus at most four gates for accumulation by XOR. Each fixing costs at most $`6\lfloor n^2/12\rfloor+o(n^2)`$ binary AND, binary OR, unary NOT and constant gates with free inputs, fanout and output choice. All choices are fixed in the description.
* The moment of order $`2n^2`$ needs only a range of parity sizes. Terms with few singletons are rare. Otherwise a surviving character meets every singleton's private set, including when the remaining positions are heavily shared. The leading bias exponent is $`(1/1536+o(1))H`$, with loss $`o(H)`$ in this step.
* [The extension](range.md) at `5937008a3308ab28eecbe6cd8608ed7e5f125743` adds a polynomial costing $`o(n^2)`$ gates to cover **all** nonempty parities through $`n^{9/4}`$ at the displayed constant. This also meets the [general transfer premise](../../reports/2026-12-27-123944-address.md#controlling-shared-inputs-by-conditional-centering) at $`F=H`$. Reweighting the same support gives exact independence through order $`\Theta(n\log n)`$, optimal in order, with a smaller absolute exponent for tails. No efficient sampling claim accompanies the reweighting.

## Verification and attribution

[Lampert, Theorem 1.2](https://arxiv.org/pdf/2404.19704#page=2) gives the rank comparison. [Cantor and Kaltofen, p. 700](https://kaltofen.math.ncsu.edu/bibliography/91/CaKa91.pdf#page=8) give the fast product bound. [Direct estimates](elementary.md) at `19c52e7def87341a4fa46bb115768f9e3c20538c` suffice for (6) using Lampert's matrix argument and fixed-size interpolation. [Alon, Goldreich, Håstad and Peralta, Construction 3](https://johanhastad.se/almostindep.pdf#page=10) supplies a deterministic inner list. The [comparison with Alon, Goldreich and Mansour](range.md#exact-short-marginals-without-leaving-the-positive-set) concerns preservation of support. Searches of the program and literature indexes for parity bias, limited independence, polynomial evaluation and trilinear rank, with incomplete citation coverage, do not settle priority for the combination.

[Power vectors](Powers.lean) at `44ea407dc6b2546396a635984c3ed5ec99ed4298` prove `packed_no_box` given injectivity of the three address maps and $`3dt\lt |S|\le t^3`$. The Lean variable `n` there counts addresses in $S$. [Private supports](Private.lean) at `7171e26b470d10f48cc5f2630d975ee11180d5fc` prove `large_support` given the singleton hypotheses. The ten printed declarations use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The rank estimate, asymptotics, gate counts, moment bounds and reweighting remain hand proofs.

Replay from the checkout root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` built in the adjacent math checkout.

```sh
d=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-load
python3 -B "$d/checks.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Powers.lean" &&
 ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Private.lean")
```

[Finite checks](checks.py) cover 510 list evaluations, 147,456 restriction pairs over the eight-element field, 99,346 matrix restrictions, 525 reciprocal parities and 1,092 shared tuples with 4,984 nonzero coefficients. On eight addresses with $`t=2`$, $`d=1`$, shortening $D$ from four to two leaves rank one for some first two restrictions, so a third hyperplane kills the form. The extension checks six-wise uniformity on 128 tables and exact reweighting on 127 atoms with 37 constraints.

The [supervisor's coverage report](../../reports/2026-12-27-125444-coverage.md#from-concentration-to-a-uniform-test-set) at `1cc852124a55cf5efa140fb5a6849500eeef4248` adopts (6) and records the separate review assignment for the pinned statement and absolute exponent. Its application to control is separate. The next scope test is whether the same exponent survives for growing arity beyond logarithmic size. In the current proof the coefficient count $`2^{2n^2u}`$ then consumes the entire bias saving. No lower bound for unrestricted decision circuits follows here.
