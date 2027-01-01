# The fixed outer comparison body

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · [direct mixtures](../../../../MODEL.md) · source geometry at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`.

**Polynomial cost remains open.** Under the [retained zero-function comparison premise](trace.md#1-what-the-outer-geometry-must-supply), one lift on the full mixture simplex costs at most

```math
        B(n)\le \mathrm{xc}(Q)+2g
                    \le \exp\big(O(\sqrt r\log(r+2))\big).
```

Here $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$ and $g$ is the polynomial number of binary maxima. For the specified uncentered $H$, one polytope $`Z\subseteq Q\subseteq H`$ retains **all** vertices winning on relatively open sets of actual prices. One finite $`\gamma\ge1`$ works for $`\gamma q-a_x\in\gamma H`$ at every point of $Q$ and every direct word. Equations are free. No bound on fibers or coefficient precision is required.

## Proof and scope

1. [Direct checks and adverse controls](menu.md#model-and-first-adverse-tests) verify the common zero winner on all mixtures, the one-way comparison with the full target and the limitation to a single old order. In the two-label box and segment the omitted vertex ties but fails its outward translation at every scale. Two other marked facets with different words meet on a tied face with a continuum of preimages. [Gate incidence](gates.md) handles these distinctions by excluding entire forbidden faces.
2. [Trace](trace.md) at `d1ce277fa` gives the polyhedra and the bill $`k^{O(s+h)}`$. Each word interval fixes some labels and leaves the remainder optional. Cover the words using a selected optional label separately, then remove that label. Both feasibility and infeasibility witnesses are charged. At a facet contact, the forced live bits certify every word sign even after early termination.
3. [The shorter depth](charges.md) at `59c816729` takes $`h=\lceil7k/s\rceil`$. Splitting missed intersections into blocks of size at most $s$ costs extra mass. Three mandatory hits restore at least one unit of loss per unit of mask weight. Counting labels leaving the optional set bounds charges still on masks with one or two hits. The final extra mass bounds the others. With $`s=\lceil\sqrt{k}\rceil`$ this proves the stated price without a support size restriction.
4. Compactness and strict avoidance give the common dilation. Support equality holds by closure. The [outer slacks](trace.md#5-one-lift-and-all-its-costs) paired with fixed preimages give exactly $`w^\top a_x+\gamma(h_Q(w)-w^\top q)`$ for every word, tie, losing vertex and mixture. The cost counts the scaled negative lift and the shared dictionary. There is no upper transfer to the full price and no lower transfer from it.

The external input is [Black et al., Hexagon v1, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [Sections 6–7](https://hexagonmath.org/pdf/2612.00451v1#page=15) and [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19) on the comparisons already supplied for the zero function. See [the signal inventory](../om-switch-local/checks.md#what-the-external-input-supplies). Some adverse tests require the stronger off-region cone premise identified in their statements.

## Remaining decision

For each marked facet $u$ write $`F_u`$ for the gates with a uniquely maximizing branch, recorded as bits $`b_{ui}`$. Fix one deterministic gate pattern $z$ per required winner. Number the gates starting at zero. By [the selector proof](selectors.md) and [its unrestricted matrix version](tensor.md) at `e53f9f78a`, an exact remaining test is to price

```math
 \min_{\epsilon\gt0}\mathrm{rank}_+
 \left[\left(\sum_{i\in F_u}5^i(z_i-b_{ui})\right)^2-\epsilon\right]_{u,z}.
```

Only nonnegative matrices qualify. This price differs from the minimum admissible intermediate cost by $`O(g^2)`$. The reverse proof uses pair variables at fractional patterns, with exact values forced on the inspected coordinates at a forbidden contact. It allows every redesign. A polynomial factorization for some strictly positive shift, or a superpolynomial obstruction for every shift, is missing. The [signed test](signed.md#1-an-equivalent-test) is a second exact formulation.

The [interval lower bound](leaves.md) matches the upper exponent for separately charged interval polyhedra that certify all interval signs, admit the specified two-mask laws and satisfy the singleton cap at the witness. The [explicit listing bound](families.md) covers the original weights. Neither applies to general lifts. Other restrictions with separate obstructions include [translations](menu.md), [shared preimages](fibers.md), [affine subdivisions](walls.md) and [the ensuing prefix tests](after.md). The [clipped estimate](clipped.md) and [single-reading degree bound](jitter.md) concern particular margins. [Quadratic remainders](squares.md) and [planar prefix tests](secants.md) explain the scope of these restrictions.

## Evidence

* [Independent local review](../om-check-local/review.md) `9f1847f9e` concerns regional rank. [Clearance review](../om-check-clearance/review.md) `cf31126ad` covers the [first full-list bound](all.md). [Trace review](../om-check-trace/review.md) `41e5c6223` verifies the conditional geometry at the original depth. [Depth review](../om-check-depth/review.md) `38884242a` verifies the stronger acceptance theorem. The external supply remains a premise. The lower restrictions and new table comparisons are author arguments.
* [Formal contact checks](cover.md) and [weighted acceptance](weighted.md) include the two inductions, splitting and the weighted depth. The geometric realization, alternative witnesses, total cost and transfer are hand arguments. The exact fixtures do not instantiate the external graph. All 20 Python files and 25 Lean files replayed. The 150 axiom reports used only `propext`, `Classical.choice` and `Quot.sound` or subsets.
* Intermediate bounds include [blocks](blocks.md) and [grid](grid.md). Proper polynomial controls include [classes](prefixes.md), [rare labels](cone.md), [tight neighborhoods](contacts.md), [moving cores](hidden.md) and [overlapping groups](groups.md). See [prior comparisons](checks.md#related-work) and the individual notes for primary sources, including the external rank bounds in the adverse tests. Priority is unresolved.

Run from the checkout root with the pinned toolchain and the shared math library.

```sh
(
 set -eu
 d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
 for f in "$d"/*.py; do
   printf '%s\n' "$f"
   python3 -B "$f"
 done
)
(
 set -eu
 d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
 dir="$PWD/$d"
 tmp=$(mktemp -d "${TMPDIR:-/tmp}/switch-outer.XXXXXXXX")
 trap 'for obj in "$tmp"/*.olean; do test ! -f "$obj" || unlink "$obj"; done; rmdir "$tmp"' EXIT
 cd lean
 export LEAN_PATH="$tmp:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 leancmd=$("$HOME/.elan/bin/elan" which lean)
 cd "$dir"
 for f in Trace Cone Prefixes Cover Budgets Weighted Split; do
   "$leancmd" -j2 --trust=0 -DwarningAsError=true -o "$tmp/$f.olean" "$f.lean"
 done
 for f in *.lean; do
   test -f "$tmp/${f%.lean}.olean" && continue
   "$leancmd" -j2 --trust=0 -DwarningAsError=true "$f"
 done
)
```
