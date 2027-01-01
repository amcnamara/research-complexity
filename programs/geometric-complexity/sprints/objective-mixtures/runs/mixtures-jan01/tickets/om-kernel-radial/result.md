# What remains on the centered addition

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · 1 January 2027. Polynomial width remains open.** On the direct mixture simplex with the known zero winner, keep exactly [the centered body (3)](../om-kernel-boundary/center.md) and its prescribed normalized forms $c_l$. Write $`T_l(w)=h_L(w)-w^\top l`$, $`a=\mathrm{xc}(L)`$, $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$. Under the retained V4 premise for the supplied zero-function comparisons alone, the result is
```math
 \begin{aligned}
 D&=\min_{M\ge0}\mathrm{rank}_+[c_l(w)+M T_l(w)]_{w,l},\\[0pt]
 J&=\min_{\gamma\gt0}\mathrm{rank}_+[G_x(w)+\gamma T_l(w)]_{w,(x,l)},\\[0pt]
 D&\le J\le D+a,\qquad
 \Omega(d^3\log n)\le D\le J\le\exp(O(\sqrt r\log(r+2))).
 \end{aligned}
```
Here $a$ is polynomial. Each price uses one real factorization including every tie and every losing deficit. No joint table is supplied.

## What was established

* [The two transfers (1)–(2)](radial.md) use a normalized word and zero at the same vertex in one direction. In the reverse direction all residuals share one copy of the deficit factors. The direct loss, fixed-order limitation and one-way transfer are checked there. Thus $`B(n)\le D+2a`$. No floor for unrestricted $B$ follows from a fixed $L$ or from $V$.
* [Adjacent bounds (49)–(57)](cap.md) retain the missing common scalar of the centered comparison. [The shorter depth (58)](chain.md) transfers [the split charge](../om-switch-outer/charges.md) to the same cap at every node. **Independent [CHECK](../om-check-centered/review.md) at `2f7d84878` confirmed the two joint upper bounds** on `328bc07355d2ae2b561ae46b4e75b73a61ce7ecc` under the stated premise. The premise itself was outside that verdict.
* [The positive-shift lower bound (21)](tangent.md) transfers [the prefix volume count](../om-dual-losers/volume.md) to actual contacts at fixed singleton frequencies. It already holds on [a polynomially paid family](contacts.md). [The support calculation](interior.md) allows signed kernel corrections. [Averaged pure factors](averaging.md) need either exponential cost or the full indicated residual dimension. These are author arguments.
* At zero shift the price equals that of all word losses and is exponential. [Even one occurrence of every distinct normalized form](bands.md) can have polynomial shifted width on **all rows**, including the true losses at the retained vertices. [The local calculation (28)–(30)](germ.md) keeps the exact winning face on short segments and handles unequal rates. A local payment need not give one global dictionary.

## First missing implication

[Equations (91)–(94)](residual.md) reduce the polynomial decision to one finite rectangle after removing [paid rows](mixed.md) and [columns with a suitable anchor](columns.md) or [separated singleton groups](bands.md). The question is whether a polynomial list of nonnegative functions $F$ of the remaining vertices rules out every actual remaining row $w$ and signed mass $\lambda$ with
```math
   \sum_l\lambda_l=1,\quad F\lambda\ge0,\quad
   \sum_l\lambda_l l\in\{z\in L:w^\top z=h_L(w)\},\qquad
   \sum_l\lambda_l c_l(w)\lt0 .
```
A successful list pays that rectangle within $a+d+1$ extra width. A contrary result must defeat unrestricted lists. The face is taken in all of $L$, even if no retained vertex wins. [Equations (95)–(98)](residual.md#3-dispersion-on-the-strict-losers) and [the two span tests (99)–(100)](spread.md) allow a polynomial enlargement forcing both signs of an obstruction to occupy many strict losers with strictly larger normalized loss. We still lack a way to handle every overlap of their active deficit supports. This reduction and the lower bounds await independent review.

## Other controls and checks

The [incidence argument](incidence.md), [separate prefix scales](prefixsum.md) and [span bound (69)](span.md) give polynomial width through logarithmic incidence rank. Further controls address [rare labels](margins.md), [overlapping layers](layers.md), [short traces](restricted.md), [one equation](section.md) and [tilted layers](tilt.md).

The auxiliary [subset table (42)](parity.md) has exact nonnegative rank between $`(3/2)^m`$ and $`128(m+1)^4(3/2)^m`$. [CHECK](../om-check-partition/review.md) at `b92deb64d` confirmed that estimate separately. [The pool calculation](pools.md) and [threshold transfer](thresholds.md) explain its role. The corresponding lower bound does not transfer to the centered shift.

The assigned starting comparison was `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. See [the primary comparisons and coverage](incidence.md#checks-and-comparison) and [the subset comparison](parity.md#checks-and-comparison). Priority is open. All 15 Python scripts and 22 Lean files were replayed through `aa69e0d7f`. The 96 axiom reports at trust zero with warnings as errors used only `propext`, `Classical.choice` and `Quot.sound`. The accompanying notes identify the exact checks and hand arguments. This is partial formal coverage.

Replay from the repository root with the existing Lean dependencies.

```sh
set -e
ticket=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial
node graph/github_math.cjs "$ticket"/*.md
for test_file in "$ticket"/*.py; do python3 -B "$test_file"; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for proof in ../"$ticket"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$proof"
  done
)
```
