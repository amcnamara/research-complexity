# A scalar can ignore a shared prefix, but a minimum can protect one fixed cut

**REDESIGN · [signed obligation](../../../../../../OBLIGATIONS.md) · author candidate.** The [sprint](../../../../SPRINT.md) remains **Open** for $G$ and separately **Open** for $V$. The [reviewed bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` stays at $`\Omega(D_m\log D_m)`$. No matching unrestricted construction or class conclusion follows.

## What changes after exposure

This extends [the earlier return](../ir-redesign/result.md) at `59b922a8000842df1834ec8af3b8b3c74e4e6f9f` beyond [its equation (13)](../ir-redesign/readout.md). Use the all-real support of the singles and every unordered pair product of binary labels. Homogenize by the all-space scaling limit. Count each physical binary maximum once, with unrestricted signed real affine operations, bypasses, fan-out, depth and redesign. All loss tests concern **one** exposure $q$ and projection $P$ taking the maximizing face onto the full smaller hull. Differentiate in all projected price directions with one shared operation per tie.

| Decision | Evidence and scope |
|---|---|
| Which changes are safe? | [Scalar rule, (1)–(5)](fibers.md). Freeze bypasses at each price and test every slope of the suffix as a function of the changed inputs. One coefficient matrix suffices across all prices. Testing just the old active pieces fails. A finite signed combination of the new rows obstructs the linear test exactly. Endpoint equality can be cheaper still. |
| Can this release many shared gates? | [Clipped averages](example.md). After fixing one label, $J$ bundles of $L$ readings remain independent modulo raw prices and the paid repair. One new maximum releases $`J(2N+3L)`$ net additional gates with $N$ shared ramps per bundle, arbitrarily large. At this frozen cut and suffix the exact repair cost to discard everything in the prefix is one at odd width and zero at even width. This parent is padded. Its excess can pay the entire saving. |
| Does minimality force loss of obstructions? | [Parent test, (6)–(7)](fibers.md#what-a-minimum-forces-and-what-survives-an-exposure). A minimum forces an obstruction inside each deletion whose saved cost exceeds the repair. Every child obstruction lifts using two nearby parent prices with all columns preserved, for inherited cuts and features. Projection strictly shrinks the raw row space, as corrected in `32e0d80b457d2fc83cf7543c60e2a3aa928d7fed`. The slice vanishing on all available features can survive. |
| Can every singleton survive every short exposure in a minimum? | [Fixed display, (11)–(15)](minimum.md) at `bae610a1f8ee8c17df5eb1d430b3959afc1b1d09`. In **any** minimum one can freely present the output as a sum of at least $`(1/4-\rho-o(1))m^2\log_2 m`$ readings plus a raw term. None can be dropped by linear mixing even with $`\lfloor\rho m^2\rfloor`$ new maxima on raw prices, for any fixed $`0\le\rho\lt1/4`$. One presentation works for all legal projections with $`k\le C\log_2 m`$ for fixed $C$. Recutting, changing the suffix or using the retained readings nonlinearly can evade this obstruction. |

The last argument keeps many distinct maximizing sets on **some translate** of the annihilator of each small subspace of gradients. It sacrifices only pivot entries in the earlier independent orders. The possible gradient spans at a representative projection come from finite sets of wall normals. This is what lets one choose the readings before a continuum of possible projections. The fixed display is a failure test for an assertion about *any* given cut. The lower-bound argument is free to select its best cut or replace the graph entirely.

## The remaining inequality

Let $`M=G(m)`$, with $s$ net eliminations already earned on one child. Pay $r$ new maxima for common features. If $J$ bundles have $w$ private gates each (sharing within a bundle is allowed), lose all singleton obstructions and have residual minimal obstruction incidence at most $`d_0`$ per bundle, [equation (9)](fibers.md#one-quantitative-test-beyond-individual-obstructions) gives a sufficient record test

```math
 s-r+\frac{wJ}{2(1+d_0)}
       \ \ge\ M\left(1-\frac{f(m-k)}{f(m)}\right).
```

The more general (5) and (8) count a gate only when *all* its users disappear. No loss is summed over different children. The missing step is to force enough private work with few remaining obstructions on **some** affordable cut of a chosen minimum after **one** short exposure. The comparison is at all sufficiently large putative records. For powers one needs the ratio on the right for every fixed $`A\ge4`$ without bound, for which $`Ak/m`$ is sufficient. Use $`3k/m`$ for cubic or the exact ratio for $`f(m)=m^3/\log_2^2(2m)`$. A fixed positive fraction at all large minima with $`k=O(\log m)`$ gives $`2^{\Omega(n/\log n)}`$. The fixed-cut obstruction supplies none of these rate conclusions.

**Two lifts.** Expose both $Q$ and $`C_m+Q`$ at $q$ and project both faces by $P$. Their support difference is still the child support. An invisible scalar perturbation in a circuit does not eliminate an inequality on the full preimage of either lifted face. For arbitrary real lifts with possible unbounded fibers, no new deletion or obstruction for $`V(m)=\min_Q(\mathrm{xc}(Q)+\mathrm{xc}(C_m+Q))`$ is proved. The [triangular comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` gives $`V(m)\le4(G(m)+1)`$, in the direction transferring a lower bound on $V$ to $G$. See also [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) and the [journal article](https://doi.org/10.1137/25M180130X) for their network convention.

## Prior work and attribution

* [Mishchenko and Brayton, Section 3](https://arxiv.org/pdf/0710.4695#page=2) ([DATE](https://doi.org/10.1109/DATE.2005.264)) define flexibility of one Boolean node by preservation of primary outputs and explain why several such changes may be incompatible. That issue is already explicit there. Here the same real matrix must pass all price-dependent tests simultaneously, including changes to every consumer of a shared ancestor.
* [Grigsby, Lindsey and Rolnick, Section 5(ii)–(iv)](https://proceedings.mlr.press/v202/grigsby23a/grigsby23a.pdf#page=5) discuss never jointly active neurons, collapse of earlier regions and images in a proper affine space. [Serra, Yu, Kumar and Ramalingam, v4, Appendix A5, Proposition 3](https://arxiv.org/pdf/2102.07804v4#page=15) exploit affine dependence among stably active neurons. Our clipped example has independent readings, a full global span of suffix slopes and a cheaper scalar interface. We price a finite change, including switches outside the original image.
* [Golovnev, Hirsch, Knop and Kulikov, extended text, Definition 2 and Theorem 4](https://golovnev.org/papers/limits.pdf#page=12) ([MFCS](https://doi.org/10.4230/LIPIcs.MFCS.2016.46), [JCSS](https://doi.org/10.1016/j.jcss.2018.04.005)) bound weighted loss under $r$ Boolean substitutions by $`r(\mathrm{gates}(g)+\alpha)`$ for disjoint copies of an $r$-stable gadget $g$ and input weight $`\alpha`$. Fixing outside at most $`r+1`$ designated inputs must isolate any one designated input or its negation. Substitutions may already depend on all survivors. The optimizing labels here are distinct from the real price inputs, and a projected derivative supplies no disjoint gadget restoration for the original scalar. The need to charge joint restoration survives, the Boolean bound does not transfer.
* The local [order argument and tie accounting](minimum.md#a-translate-with-many-maximizing-sets) and [shared path count](../ir-redesign/readout.md) precede this work. Linear separation, averaging and avoiding finitely many subspaces are standard. Priority for the specific obstruction test, translated order bound and simultaneous display is open.

I searched the published program index by scalar cuts, exposure and shared ancestors, with lexical and semantic paper searches on observability, exact compression and hidden symmetries. The offline snapshots were S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026 and arXiv 316 through 29 December. Sampled citation and reference lists under preprint and publication identifiers include S2AG incoming and outgoing counts of 23 and 0 for arXiv 0710.4695, 48 and 28 for 2306.06179 and 12 and 45 for 2411.03006. The last journal identifier had 23 OpenAlex citations and no resolved S2AG identifier. The MFCS record had eight incoming and no outgoing citations in S2AG, with no JCSS match. The primary statements linked above were inspected. Coverage of older references, other editions and later work is incomplete.

## Verification

[Continuity, separation and transport](Fiber.lean), [clipping and parity](Clip.lean) and [projection and simultaneous selection](Mixed.lean) pass with only `propext`, `Classical.choice` and `Quot.sound` in all ten axiom reports. [Exact checks](check.py) cover 11,200 input tuples and 20 signed witnesses, and [the slice check](slice.py) finds 288 distinct labels on one translate. These are partial checks. The circuit arguments, wall transfer, general translated count, asymptotics and cost conclusions are hand proofs pending independent review.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-observable
for f in "$d/"*.py; do python3 -B "$f" || exit 1; done
for f in "$d/"*.lean; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f") || exit 1
done
node graph/github_math.cjs "$d/"*.md
```
