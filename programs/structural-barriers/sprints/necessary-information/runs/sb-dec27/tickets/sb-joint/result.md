# Can the integer obstruction and the other three projections coexist?

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate.** The unrestricted compatibility question remains open. A common outside price gives new necessary conditions for arbitrary layouts. Two explicit one-axis families meet the full local residue and decoder obstruction inside the required interval. Neither prescribed family extends at its local width. In the stronger example even changing the entire list at its local optimum fails, and any compatible redesign confined to the family must pay a positive additional fraction of the alphabet when the other axes stay below the cyclic endpoint.

## Exact scope

An arbitrary supplier word in $[h]^4$ determines one of 32 private labels before the axis is requested. The observer sees the label, axis and arbitrary binary table. One reader sees the fixed-length report, axis and actual index only. The maps are deterministic, public and exact. Local work is free. Take the first covering box to choose the supplier label. Each label side must realize every binary pattern in the public array of reader answers on its axis. Conversely a realizing row can be sent by number, with numbers reused across axes.

Minimize the maximum side size $K$ and the common bit cost $Q$ independently over unrestricted covers. A type lists the labels containing a symbol. All combinations of allowed types on different axes must have a common label, even when a type has zero limiting mass. The normalized optimum with real masses is $\lambda$. Use the [parent comparison](../sb-faces/result.md) at `750d574da7b2a7f053863fed3c5c6b787548388d`. A binding axis has local normalized minimum $\lambda$. Scalable types can occur positively at that minimum. A tied group consists of tight labels agreeing on all scalable types.

The parent requires $99/211\le\lambda\lt15/31$ for a persistent gap. On every sufficiently large size with a gap, each width-winning maximal profile must have a binding axis where the scalable-only price $U(h)$ exceeds $K$ and four incomparable exceptional traces each contain and miss at least three labels of a group $C$. Their least possible four-column dual excess is $\eta$, with $\lambda h+\eta\le K$.

## New tests across the full interval

For a proposed group, take the indicated class of 15-label types on the binding axis and restrict them to the outside labels. A fractional matching gives each resulting set a nonnegative weight, with total incident weight at most one at each outside label.

| Size of $C$ | Class | Outside labels | Set size | Upper bound on fractional matching weight |
|---:|---|---:|---:|---:|
| 6 | avoids $C$ | 26 | 15 | $12/7$ |
| 7 | contains $C$ | 25 | 8 | $3$ |
| 8 | avoids $C$ | 24 | 15 | $11/7$ |
| 9 | contains $C$ | 23 | 6 | $11/3$ |

Normalize any positive fractional matching of weight $t$ to total one. Each inclusion probability is at most $1/t$. The [common price theorem](imbalance.md) lower bounds the sum of the largest $m$ probabilities by $mu+\delta$, so $t\le m/(mu+\delta)$. In every row this is strictly below the fractional perfect matching value. The theorem also gives a total deviation bound on **every** distribution of the selected minima.

At any equalized optimal vertex, center the outside incidence vectors by subtracting their coordinate means. The selected minima and the remaining support must span subspaces meeting in **dimension one or two**. By [the common direction estimate](joint.md#a-necessary-common-direction), their two weighted sums must cancel with a strictly positive lower bound on their norms. Either class in isolation misses this requirement.

On the integer list, the [joint pricing inequality](joint.md#keeping-the-price-of-the-four-specified-occurrences) uses a type from each of the other three axes against every selected minimum. A zero-sum score derived from those types charges the same width allowance as the four exceptional traces. One can change the score off the span of the selected rows. In particular one cannot pay for incompatible choices by optimizing the completion for each selected row separately.

## Two tests at the local optimum $61/129$

Write $k$ for the prescribed first axis's least maximum load. Both families have $129k-61h=2$, tied group size seven, $\eta=2/129$, and eventually $k\lt U(h)$. Every minimizing local list uses four stars and requires at least $k+1$ common bits. A repeated block attains that price for large sizes. Every individual slice admits three other axes at width $k$.

| Progression | What common weights eliminate |
|---|---|
| [First family](templates.md), $h=148+774d$, $k=70+366d$, $d\ge1$ | One 15-label test type meets every permitted row in at least seven. Yet common completion below $19/39$ fails even on any 73 of 75 specified rows in each block. |
| [Second family](forced.md), $h=1696+3225d$, $k=802+1525d$, $d\ge0$ | Every minimizing list forces all eleven full-group patterns. A minimum on another axis would need both at most eleven and at least twelve outside labels. For any list of any length in this family, if the other normalized widths are below $19/39$, the first is at least $8113/17149\gt61/129$. |

These are tests of a proposed inference. No restriction to such families is present in the original problem.

## Quantified remaining implication

At a winning residue let $\Gamma$ be the maximizing dual excess of the **actual** four columns in the parent normalization. For $p$ selected minimum occurrences, joint score $g$, remaining-row loss $\epsilon$ and slack coefficient $\kappa\gt0$ as defined in [the price argument](joint.md), it is necessary that

```math
\eta\le\Gamma+
\frac{(p\delta+\sum_{j=1}^4g(E_j)-(h-p-4)\epsilon)_+}{\kappa}
\le K-\lambda h\le U(h)-1-\lambda h .
```

With the actual occurrences unchanged, $p\ge\rho(h-R)$ where $\rho$ is the mass bound in [the same argument](joint.md#a-necessary-common-direction) and $R$ is the bounded remainder in [the parent deletion theorem](../sb-residues/faces.md#removing-scalable-blocks). Indeed all deleted blocks are optimal and each has selected mass at least $\rho$. The four occurrences are nonscalable and cannot lie in the deleted blocks. The three other axes must use compatible choices in this inequality. A negative score on their complementary first-axis support can cancel the new term.

**Decision.** Restrict the next compatibility test to the common directions above. In the one-dimensional case the direction up to sign is fixed by the support. The missing step is to exclude enough negative contribution on the remaining rows to force the left side past the integer right side, or exhibit a single admissible winning profile passing these requirements. Even such a profile would leave open the other winning profiles on the same residue. No unrestricted penalty, general equality or complexity class consequence follows.

## Evidence

[Source and version comparison](prior.md). The results await independent review.

| First publication | Checks |
|---|---|
| `f447cc0b7cdab19adb9814b6d958532a39aba943` | [Imbalance.lean](Imbalance.lean) |
| `6781561a9cf36eaf6359aca240c12c09b6dcea7c` | [templates.py](templates.py), [Templates.lean](Templates.lean) |
| `2a1aeff942ee829fec15eed1c0e6735649950bb4` | [forced.py](forced.py), [Forced.lean](Forced.lean) |

The Python files instantiate four finite templates and test the arithmetic and incidences described above. Lean checks 15 auxiliary lemmas. `JointTemplates.common` and `ForceJoint.conflict` use `propext` and `Quot.sound`. The other thirteen also use `Classical.choice`. The geometric reductions, rank, minimax, assembly and comparisons over arbitrary profiles are hand deductions. No general optimal width was computed.

Run from this directory using Lean 4.19.0 with the pinned mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
for file in *.py; do python3 -B "$file" || exit 1; done
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in "$ticket"/*.lean; do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file" || exit 1
done
```
