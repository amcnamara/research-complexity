# Prescribed cells and joint mask payments

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author candidate · 30 December 2026.**

**Decision.** Prescribing all bit-cell rows fails at block size two by an additive cubic amount. At **growing** block size the comparison with the same body's ordinary minimum remains open. The residual must itself contain a full ordinary factorization on a smaller block face. There is also a stronger sufficient payment bound using an arbitrary common list for the two parities.

## 1. Three different costs

Take the [active body](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`, with $`p=m`$, $`k\mid m`$, $`r=m/k`$ and $`d=m^2`$. Write $`q=\mathrm{xc}(M_k)`$ and let $S$ contain all facets and vertices. The $`4pd`$ rows $C$ are the actual per-label bit-pair masses on these vertices. Define

```math
 R=\min_{B\ge0,\ BC\le S}\mathrm{rank}_+(S-BC),\qquad q_C=4pd+R .
```

Let $`q_{\mathrm{both}}`$ minimize total factorization size if any common sublist of size $`4pd`$ must generate every mask of both parities on the same vertex columns. Each mask chooses one cell of its parity independently at every label and sums over labels at a fixed position. The isolated matrix has nonnegative rank exactly $`4pd`$ by [the rectangle count](../mf-payment/cells.md#2-exact-rectangle-count-after-projection), even on the atoms. In the joint costs all other facet certificates may be redesigned. In $`c_1`$ the requirement is instead one section before the tests and actual affine nonnegative payments throughout a common open box, valid on every feasible lift point, with norm at most $d$ per test and label. For $`m\ge6`$,

```math
 \begin{aligned}
 q&\le q_{\mathrm{both}}\le q_C\le q+4pd,\\[0pt]
 q&\le c_1(M_k)\le\min\{q_C,q_{\mathrm{both}}+4pm\}.
 \end{aligned}
```

The first payment upper bound follows by using the cells in the [affine-hull construction](../mf-excess/exchange.md#1-an-exact-subtraction-at-the-ordinary-minimum) at `e2c927a31959d4b717d06ee3bd118a69e2f1e19b` with the [mismatch coefficients](../mf-payment/cells.md#3-a-simultaneous-stable-replacement). The second is [Parity](parity.md) at `39fa4c19d6089da3a41df4370446cd54e8c19e41`. More generally a list of $`(4+\epsilon)pd`$ in a factorization of size $b$ gives $`c_1(M_k)\le b+O(\sqrt{\epsilon}\,pd+pm)`$ by grouping both parities. No necessity of that list for actual payments is claimed.

[Residual](residual.md) at `ca2057a07f736ae5012ab3d0a5099e13fdf89b93` gives $`R\ge4p(m-r)(m-1)`$ for $`k\ge2`$. At $`k=2`$ the block tables therefore give a strict separation

```math
 q=q_{\mathrm{both}}=c_1(M_2)=4pd,\qquad
 q_C-q\ge2pm(m-1).
```

At $`k=1`$ the cells suffice and $`R=0`$. For $`k\ge3`$, $`m\gt3`$, [Flags](flags.md) at `7da40f4093562f7efecf6375d2a64ee5f3339f08` proves $`R\ge\mathrm{xc}(N)`$ for the face with two bits fixed per left block and three in one right block. All its facets are generated on **all** its vertices by the original residual factors alone. Thus a positive answer for the prescribed cells requires $`q-\mathrm{xc}(N)\ge4pd-o(pd)`$. The [ordinary block lower bound](../mf-payment/blocks.md) at `b208774fd70b0256e169c37a3b123368d24e4d56` gives $`q/(pd)\to\infty`$ as $`k\to\infty`$. Neither of the new bounds controls the difference of the two ordinary optima tightly enough to decide the requested additive comparison there.

## 2. Removing almost all of an arbitrary common list on a smaller face

Here is the remaining argument for a general common list. For $`1\le h\lt k`$, let $`N_h`$ freeze $h$ positions per left block and $h$ positions in one right block. Use a list as in Section 1 of size $`(4+\epsilon)pd`$ inside a factorization of size $b$. Then

```math
 b\ge\mathrm{xc}(N_h)+
 \left(4-O\left(\epsilon+h/k+(15/16)^h\right)\right)pd.                  \qquad (1)
```

Thus for growing $k$, $`h\to\infty`$ with $`h=o(k)`$ and $`\epsilon=o(1)`$, the smaller ordinary slack matrix can dispense with all but $`o(pd)`$ of the common list.

Use the disjoint completed rectangles of [Parity, Section 1](parity.md#1-rectangles-completed-on-the-atoms). At most $`256\epsilon pd`$ factors are exceptional. Discard from consideration good factors forcing any of the frozen positions. Each such rectangle devotes at least a quarter of its area to pairs involving a frozen position, since it uses at most four pairs and every combination occurs. Such pairs constitute at most $`h/k+h/m`$ of the demand. By disjointness this discards only $`O((h/k)pd)`$ more. For each remaining good factor let $`\delta_i`$ be one minus its normalized credit. Choose one of its represented labels where at most a $`\delta_i`$ fraction of the forced subcube is absent from its actual positive support. This exists since actual entries in the completed rectangle contribute at most one and labels have equal rectangle areas. Also $`\sum_i\delta_i\le\epsilon pd`$.

Choose uniform independent baseline bits for the frozen positions. In coordinates measuring deviation from that baseline, the left tags and right copies are zero on the face. Such flips preserve the body by permuting patterns, and opposite products of literals are visible by expansion. For each $`t=1,\ldots,h`$ prescribe a special word pair having just tag $t$ on in each left block and its right copy, with independent uniform ordinary bits for every word pair. Use these same words at all labels. For a given remaining factor, its forced bits are all ordinary. At least $`1/16`$ of the assignments match them at the chosen label. The probability none of the $h$ pairs matches is at most $`(15/16)^h`$. Conditional on the first match occurring at a given index, that pair is uniform on the forced subcube. Its unforced ordinary bits are independent of the matching event and the independent baseline makes even its tagged bits uniform. Thus the miss probability for actual support is at most $`(15/16)^h+\delta_i`$. Summation gives a fixed choice hitting at least the number of factors charged in (1).

To see that all these hits can be excluded simultaneously, use mismatches to copy the right tags into every left block, then forbid pairs of different active tags through opposite products. For each tag force the corresponding ordinary left word by requiring zero mismatches multiplied by the right copy. Similarly force the ordinary right word using each left copy. These successive zero conditions expose a face. At each label every pair table has the same mass of each tag and its tagged entry is deterministic. Subtracting the specified masses leaves consistent untagged tables as in [Flags, Section 1](flags.md#1-an-auxiliary-face-containing-four-special-assignments-per-label). The face is the convex hull of the frozen face and the special atoms across labels.

Extend any frozen facet reading using the ordinary positions. At each label subtract its value at each special atom there times that tag's selector-bank reading. This is visible, nonnegative after correction on the auxiliary face, unchanged on the frozen face and zero at all special atoms. Add a sufficiently large multiple of the exposing slack as in [Flags, Section 2](flags.md#2-extending-any-valid-slack-while-killing-its-ordinary-cell-coefficients). Every hit factor must have zero coefficient. Restricting all the resulting certificates gives the full frozen slack matrix with the remaining factors, proving (1). This is a hand argument. It still compares bodies of different block sizes.

## 3. Prior work and checks

The ordinary rank correspondence and support inequality are [Fiorini, Kaibel, Pashkovich and Theis, v2, Theorem 2.6 and Section 2.4](https://arxiv.org/pdf/1111.0444v2#page=7), [journal record](https://doi.org/10.1016/j.disc.2012.09.015). The cycle reading uses [Gupte et al., v3, (8)](https://arxiv.org/pdf/1702.04813v3#page=4), [journal record](https://doi.org/10.1016/j.disopt.2020.100569). The earlier block count uses [Kaibel and Weltge, v6, Theorem 1, proof](https://arxiv.org/pdf/1307.3543v6#page=3), [journal record](https://doi.org/10.1007/s00454-014-9655-9). These supply ordinary ingredients. The prescribed subtraction, full-face transfer and paired norm concern additional shared rows and costs.

Search covered program and cumulative semantic history and the academic graph under prescribed factors, restricted nonnegative rank, slack matrices and correlation polytope extension complexity. The index reports arXiv 316 with changes through 29 December 2026, S2AG CS v2 dated 10 November 2026, July 2026 Crossref and selected updates. Citation and reference checks under preprint and journal identifiers returned 20, 15 and 13 incoming S2AG matches respectively and no outgoing S2AG matches. Crossref coverage varies and the restricted-rank title search had no exact hits. Edition coverage and priority remain open.

**Author verification.** Three Python controls and fifteen printed Lean statements are described with the individual proofs. The printed axioms were confined to `propext`, `Classical.choice` and `Quot.sound`. The general geometric, counting, probabilistic and payment proofs remain mathematical arguments without independent review. The results concern the active body and impose no new bound on unrestricted cancellation or signed computation.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-joint-residual
for f in residual flags parity; do python3 -B "$d/$f.py" || exit 1; done
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && for f in ../"$d"/*.lean; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f" || exit 1; done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
