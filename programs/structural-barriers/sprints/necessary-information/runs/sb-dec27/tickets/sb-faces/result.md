# What survives after optimizing all four axes?

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate.** An eventual gap now requires

```math
\frac{99}{211}\le\lambda\lt\frac{15}{31}
```

and a width-winning residue on which **every** winning profile fails a simultaneous replacement test. The previous necessary lower endpoint was strictly above $469/1000$. I have neither an unrestricted example with a gap nor a proof of eventual equality in the smaller interval.

## Model

The supplier sees an arbitrary word in $[h]^4$ and sends a private five-bit label before learning the requested axis. The observer sees that label, the axis and an arbitrary binary table of length $h$. The reader sees only a fixed-length report, the axis and the actual index there. All maps are public, deterministic and exact. Local computation is free.

Form a box from the projections of each supplier cell. Conversely use the first covering box as the supplier label. Let $K$ minimize maximum side size over the covers. Each possible report on one axis defines a word of reader answers. To serve every table, these words must realize every binary assignment on every side on that axis. Such a common array suffices by sending a row number. Reuse the numbers across axes. Let $Q$ minimize the ceiling of the binary logarithm of the largest array size over all covers, independently of the minimization for $K$. Thus $Q\ge K$.

A type gives the labels using one symbol in an axis. A profile permits a family per axis, requiring a common label on every choice of one type per axis. The continuous width $\lambda$ minimizes maximum label load using probability distributions on the allowed types. An axis is binding if its own minimum is $\lambda$. Tight labels attain this load at every local optimum. Scalable types have positive mass in at least one. Group the tight labels by identical membership on **all** scalable types. Use [the full optimal-face comparison](../sb-residues/faces.md), including its freedom to keep types of zero limiting mass.

## Results

| Test | Consequence |
|---|---|
| [Minimum support](weights.md) | Below $38/81$, every equalized binding axis needs at least 28 positive types. Six tied labels allow a vertex with at most 27. |
| [Parallel planes](planes.md) | Below $99/211$, a six-label tie would force at least 15 independent directions into an affine space of dimension at most eleven. Hence every binding group has size at most five. By the [parent lift](../sb-residues/four.md#two-ways-to-make-the-residual-price-exact), $Q=K$ for all sufficiently large $h$. |
| [Outside projections](arcs.md) | With $c$ tied labels, every other-axis type has at least eleven outside labels, each pair has at least five in common outside and each triple at least two. Thus $c\le9$. At nine, three cyclic outside families are impossible. Even two are impossible through $34/71$, including projection equality at $11/23$. The cyclic families here use a common numbering of the 23 outside labels and arbitrary nonzero steps. |
| [Integer replacement](replacement.md) | For any binding axis, signed scalable counts with nonnegative group slack give its exact eventual width $U(h)$ using only scalable columns. At global width $K$, that axis is routable if $K\ge U(h)$ or $K-\lambda h\lt\eta$, where $\eta$ is the least dual charge for four incomparable intermediate columns. The two tests can pass on different axes of one profile. |
| [Upper endpoint](../sb-exchange/prices.md#the-orbit-at-the-upper-endpoint) | At $\lambda=15/31$ the earlier 31-label orbit achieves $Q=K$ for **every** $h$. This orbit covers all four coordinates. The 23-label obstruction above concerns a double cover in three projected coordinates. |

## A smaller obstruction to test

On any sufficiently large size with $Q\gt K$, take **any** width-winning profile, enlarged to a maximal admissible one. It is continuously optimal by the [parent vertex separation](../sb-residues/faces.md#removing-scalable-blocks). Some binding axis in it must satisfy both

```math
\lambda h+\eta\le K\lt U(h),\qquad
u_s-1-\lambda s\ge\eta,\qquad s=h\bmod g ,
```

with $g,u_s$ as in [the signed count formula](replacement.md#signed-counts-give-the-scalable-price). Its four traces must be sought in a group of size six through nine. Indeed on axes passing either test, one may rebuild within the same allowed families, then use the common-array lift. If every remaining axis had a width-feasible list without four such traces, combining all these choices would also attain $Q=K$. At nine the projection restrictions apply to every continuous realization of the remaining three axes at the given width. For a persistent gap these failures must recur on a residue by the [parent periodicity](../sb-residues/faces.md#the-finite-comparison).

**Decision.** Narrow to whether the missing integer inequality can coexist with all three projection families. A concrete next test on this reduced obstruction is to price the intersections against each minimum type containing the tied group, using the same weights for all such minima. In [the arc test](arcs.md#removing-the-group-together) one minimum already suffices. The general argument still needs a way to impose those bounds on arbitrary outside families or a profile forced on a width-winning residue. The [single-axis test](replacement.md#a-nontrivial-integer-residue) fails the seven-label overlap requirement, while the [sharp example](replacement.md#why-the-inequality-is-strict) imposes extra routing constraints. Neither witnesses the unrestricted failure. No change to a complexity class claim follows.

## Reproduction and status

[Prior overlap and versions](prior.md). The hand proofs and computational exclusions await independent review.

| First publication | Files |
|---|---|
| `6ed827757e74d825238317bfa901adb764fd86af` | [Weights.lean](Weights.lean), [weights.py](weights.py) |
| `e534a3195d2de456d3dd632527dafec9631eaff1` | [Planes.lean](Planes.lean), [planes.py](planes.py) |
| `73e1a851435a00479aa7fe619b1fa10e93cfe931` | [Replacement.lean](Replacement.lean), [replacement.py](replacement.py) |
| `dac3ce3a8269700f88844245944cb04f1bea70c0` | [Arcs.lean](Arcs.lean), [arcs.py](arcs.py) |

Lean verifies 13 auxiliary lemmas on counts, weights, binary variation and rounding. Each prints its axioms. `FacePlanes.sameBits` and the three integer case lemmas in `FaceWeights` use `propext` and `Quot.sound`. The others also use `Classical.choice`. The support and dimension reductions, the integer lift and the complete decoder theorem are hand deductions. The arc exclusion additionally depends on the finite Python enumeration, including all 4389 translation classes of six-sets and 646646 rooted size-eleven candidates. No general onset or all-profile search was performed.

Run from this ticket directory with Lean 4.19.0 and the repository's built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
for file in *.py; do python3 -B "$file" || exit 1; done
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in "$ticket"/*.lean; do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file" || exit 1
done
```
