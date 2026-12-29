# Signed circuits and three regimes for nonnegative sources

Revision of the [working manuscript](../../preprints/CompatibleSquares.pdf), 29 December 2026.

[Loconte, Mengel and Vergari, §6, v3](https://arxiv.org/pdf/2408.11778v3#page=6) and the [AAAI version](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6) distinguish the monotone source in Question 1 from the signed source in Question 2. The all-cuts construction addresses the latter. The added section concerns only Question 1. It keeps one common decomposition tree, charges explicit products and output links, and allows real coefficients. It does not decide general polynomial simulation.

## Which costs transfer

- With fixed bond and polynomial log range the rounded construction has polynomial cost, including zeros. A [canonical tree basis](https://arxiv.org/pdf/quant-ph/0511070#page=2) describes a supplied tensor. It does not by itself produce the common vector of amplitudes with prescribed pointwise squared norm.
- At fixed bond with unrestricted weights, the exponent uses two cut scales and one joint substitution. [Gray and Kourtis, tensor slicing](https://arxiv.org/pdf/2002.01935v4#page=16) move a fixed index outside a network. [Parallel Edge Ranking of Trees, Lemma 3.4](https://arxiv.org/pdf/2610.12438v2#page=13) concerns a retained subtree and attached pieces. The estimate here controls the depth of successive single-edge choices and counts the cost of a shared layout. [Shapiro, Theorem 7](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/c/5162/files/2018/06/Constructions-1jdsyms.pdf#page=3) gives a predecessor for the doubling operation on composition formulas.
- Small positive internal contrast permits growing bond. Compare [Barvinok on nonvanishing](https://arxiv.org/abs/2406.04179), [Molnár and coauthors on connected clusters](https://arxiv.org/pdf/1406.2973#page=7) and [perturbed trigonometric interpolation](https://arxiv.org/abs/1612.04018). Here a component is charged by total degree. Moving nodes off the unit circle enforces an exact split of exponents. Positive quadrature and a signed residual correction recover equality, including zero leaf slices. This supplies a quasipolynomial estimate for polynomial bond. It neither improves the unrestricted signed lower bound nor proves a lower bound on all other square representations.

The [earlier attribution review](../../metrics/2026-12-24-preprint-attribution.md) covers the two pattern-matrix arguments and the scope of the signed result. The stronger exponent uses the separate Kothari–Lin preprint. The revised section gives reductions with links to the longer technical proofs. Numerical precision, learning, and construction time lie outside these bounds.

## Proof records used for this revision

- [Rounded contractions](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-joins/review.md)
- [Unrestricted entries at fixed bond](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-range-review/review.md)
- [Internal contrast](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-contrast-review/review.md)
- [One terminal substitution](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-free-range/edges.md)
- [Finite pairing](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast/pairing.md)

These are internal reviews of the recorded claims. The revised exposition has no separate external review. The literature comparisons are selective and leave priority open.
