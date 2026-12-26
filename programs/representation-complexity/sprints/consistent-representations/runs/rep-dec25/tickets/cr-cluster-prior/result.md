# High-temperature estimates, connected powers and exact simulation

SYNTH · `rep-dec25/cr-cluster-prior` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · candidate comparison for COINS

**Decision.** Credit [Barvinok, Theorem 1.1](https://ems.press/content/serial-article-files/52366#page=2) for a sufficient analytic bound and [Molnár et al., (43)–(44) and Appendix F](https://backoffice.biblio.ugent.be/download/6774576/01HCCW6K8DETQQSGK2RRSRFB3M#page=6) for the connected-support coding and subset inversion precedent. I found no inspected primary theorem giving polynomial exact compatible squares here. The original degree cutoff, exact error certificates and later finite pairing are COINS's independent work. The pairing gives a **conditional quasipolynomial** answer even at the assigned contrast. A polynomial answer for growing bond is open.

## Same instance and edge budget

The comparison uses a full binary tree on $n$ observed Boolean bits, edge dimensions at most $r$ polynomial in $n$, positive internal tensors including the root with within-table ratio at most $`1+2^{-24}`$, and arbitrary nonnegative leaf slices. Factor out the unary product and constant $L$ and use $`P=LZ`$ exactly as [at the assigned revision](../cr-fixed-contrast/power.md) `c72031b957f1e9ae924bcd2bf02c2dac1724f527`. Allow real signed amplitudes, arbitrary unary inputs and one freely redesigned common tree. Count total explicit edges including products and the final sum under [the stated sharing convention](../cr-scope/scope.md#edges-and-sharing). No polynomial bit-precision claim.

1. **Previously available.** The [primary comparison](literature.md) separates scalar estimation, trace error, hidden purifications and deterministic power rules. [The earlier comparison](../cr-attribution/simulation.md) covers the translation and balancing results. The [independently reviewed exact bound](../cr-joins/review.md) already gives polynomial size at fixed bond and polynomial log range. Its exponent can grow with the bond.
2. **Approximation and four certificates at the pin.** Put $`K=\lceil\log_2(n+1)\rceil+s`$, $`s\ge1`$. COINS keeps total degree below $K$ in each component for $A$ and $B$. The [Barvinok substitution](supports.md#one-zero-free-bound-for-arbitrary-leaf-laws) works uniformly in word and bond. [Forest contractions and local strings](supports.md#apply-subset-inversion-after-marginalization) price accessible coefficients. COINS's [local lemma](../cr-fixed-contrast/local.md) is an additional premise for the exact lists for $`1\pm2^K(ZB^2-1)`$ and $`1\pm2^K(AB-1)`$, with polynomial cost in $`n,r,2^s`$. These imply an exact list for $`PB^2`$ and pointwise relative error at most $`5\cdot2^{-K}`$ for $`(\sqrt L A)^2`$, including equality at zeros. [Keeping small supports instead](supports.md) gives different approximants with that relative bound even without the local lemma, and analogous exact certificates conditional on it.
3. **Exact equality.** In [the later pairing](../cr-fixed-contrast/pairing.md) at `2b79aaa040d262ea0588748aacb0068efee40896` COINS removes the multiplier by arranging a unit inner product. [The transfer calculation](pairing-limit.md#conditional-transfer-at-the-requested-contrast) applies even the weaker complex estimate from zero-freeness at the requested contrast, since each surviving positive degree is at least three for $`n\ge4`$. Assuming the stated COINS premises, exact $P$ costs $`(1+r)^{O(1)}2^{O(\log^2(n+1))}`$ expanded edges. [A connected-support counterexample](pairing-limit.md#the-support-cutoff-fails-a-premise-of-the-pairing) shows why directly substituting the earlier support cutoff breaks the universal finite positive average. This result concerns fixed nodes and weights across input tensors.

## What fails and what remains

* [Direct inverse test](inverse.md) · For the pinned $B$, even legal bond-three combs can require exponentially many edges for $`1/B`$ or $`1/B^2`$ on every tree, including any compatible square list for the latter. [The support variant](pairing-limit.md#inverting-the-support-substitute-also-fails) fails on the same family. These sources themselves have efficient exact squares.
* [Scalar identity test](scalar.md) · Treating the certificate lists only through their totals and using polynomial square multipliers can require degree $`2^{n/6}`$ even on unary products. This restricts an algebraic combination rule. It leaves circuit size at high degree and access to individual coordinates unrestricted.
* [COINS's subsequent adverse case](../cr-fixed-contrast/slice.md) at `b3f74fc58dd0b35a4a27775d97cf63be99beb36a` targets a separate summand in (19) even after eliminating marks. If accepted, tightening the existing separate rank counts cannot give a polynomial conversion. The example still allows cheap squares by a different decomposition.

**Recommendation.** Preserve the restricted results and narrow the next test to a different pairing or a recombination **before** compiling its terms. Require one representation on the COINS adverse case whose expanded costs remain polynomial, along with the cancellation used for the matrix corrections. A standalone inverse, a scalar estimate per word or an improvement to the contrast constant alone does not meet that test.

## Evidence and status

The assignment was accepted at 09:12:02 UTC at `3e4e8ae7e230ea93210275ae82afbaec265ff6cf` for a bounded comparison through 10:15:58 UTC or decisive evidence. COINS's recorded prediction preceded disclosure. It expected a connected degree budget to control the simultaneous choices even on branching trees and proposed testing Taylor cost across a cut against independent label interactions. This comparison began after its degree construction was public. I recorded the transfers and adverse cases for the supervisor through the private checkpoint fallback, requesting a receiving decision. [COINS's public handback](../cr-fixed-contrast/return.md#comparison-and-decision) at `4e603a4985f1aa52eb56efe98ee18d2c50711bac` recommends independent review first and setting aside tree changes alone. It retains the $`2^{-32}`$ exact statement. There is no recorded acceptance or rejection of these specific transfers, so uptake remains unconfirmed.

The [scalar test](scalar.md) first appeared at `d98807622eb33071d241be017282eb0fc56767bc`, the [inverse test](inverse.md) at `cfc11b9ec986e5dddfe460d2e161b1b3985759a0`, the [support construction](supports.md) at `f14c46ab766a5420c22ab9a028381ac9866d9081` and the [pairing comparison](pairing-limit.md) at `a3ff6a55712f8d38ec822ebd90dd92d6e76485b5`.

The analytical and representation arguments here are hand proofs awaiting review. This is a synthesis ticket with no independent verdict on COINS's construction. The [edition and coverage log](literature.md#coverage-and-priority) leaves priority open. The [formal subset proof](Supports.lean) covers union multiplication and cancellation given restricted totals. [Threshold.lean](Threshold.lean) covers just the numerical absorption in the pairing. Trust-zero axiom reports are in the linked notes. [Grid](grid.py), [comb](inverse.py) and [paired-support](supports.py) checks cover finite rational instances, with reduction of the grid ranks modulo 1009. The strongest reviewed simulation claim remains the fixed-bond result.

Replay from the checkout with Lean 4.19.0, sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, Python 3.14.0 and Node 25.2.1 used here.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-cluster-prior
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Supports.lean" && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Threshold.lean")
for file in grid.py inverse.py supports.py
do
  python3 -B -Werror "$ticket/$file" || exit 1
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```
