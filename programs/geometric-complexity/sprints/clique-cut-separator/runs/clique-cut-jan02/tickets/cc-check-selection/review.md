# CHECK of selected unordered measures in private blocks

**Confirmed for both named claims.** This is the statement-only review `cc-check-selection` of [cc-marginal-selected](https://github.com/amcnamara/research-complexity/tree/444d1c3faa4b2356e69dde18490cc2284ad648cb/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected) at `444d1c3faa4b2356e69dde18490cc2284ad648cb`, under [cover](../../../../../../OBLIGATIONS.md).

1. With at most one observed edge per block and no additional raw readings, $`s\ge\exp(\Omega(r))`$ already holds with completeness on zero and the encodable mixtures of at most two masks at **one suitably chosen integer mass**. [A direct proof](one-edge.md) gives $`18\sum_j s_j\ge(3/2^{3/2})^{r-2}`$ at an explicit mass. I also checked [the parent's choice of mass](columns.md#cross-check-of-the-pinned-first-claim). The stronger assertion for every mass would fail at mass one.
2. With full completeness, fixed $`0\lt\delta\le1`$, $`l=\lfloor r^{\delta/27}\rfloor`$, at most $`r^{2-\delta}`$ observed edges and at most $`l^{1/4}`$ fixed affine raw readings per block, $`s\ge\exp(\Omega_\delta(\sqrt l))`$. See [rigidity, scale and overlap](many-edges.md), [affine observations](readings.md) and [common private lifts](columns.md).

## Scope

Use $`r\ge3`$ on the [registered grid](https://github.com/amcnamara/research-complexity/blob/444d1c3faa4b2356e69dde18490cc2284ad648cb/programs/geometric-complexity/sprints/clique-cut-separator/MODEL.md#the-registered-test) with all names, including cancellations. The size parameters in the question are

```math
k=3r,\quad d=\binom{k}{2},\quad H_0=d!2^{k(d-1)},\quad
U=2^{\lceil d(d+1)/4+d\log_2(8H_0)\rceil},\quad
w=d\lceil\log_2(4H_0U+2)\rceil,\quad N=2dw.
```

Each decoded edge is a difference of unsigned fields. Full completeness includes every nonnegative combination of clique indicators. Every negative entry and every negative cut loss must be rejected for all choices of variables. Dividing a positive-mass loss by its mass gives the stated normalized criterion. It suffices to use positive-mass disjoint-pair tests violating one cut. The proofs impose no rejection condition on the free region.

At each required encoding one realizing nonnegative measure $q$ must give the common vector $`u_*+\sum_A q_Au_A`$ on unordered masks. The fixed coefficients and the finite dimension are arbitrary. Each block sees all decoded pairs, this vector, its local pattern and the allowed affine readings. It may redesign its polyhedron per local pattern. It has private variables, arbitrary equations and at most $`s_j`$ inequalities there. Count $`s=\sum_j(1+s_j)`$. There is no bound on precision or on the size of a fiber. No efficient recovery of $q$ is assumed.

The earlier [coupling review](../../results/cc-check-coupling.json) assumed validity for **every** generating measure. The new proof has to force a particular average even where a block could have selected a different law. It succeeds by taking separate convex combinations of inputs where the law is unique. The whole measure must be recovered, since a statistic can distinguish laws with identical pairs. The resulting common vector at the forbidden test is identical across blocks. Their private lifts can differ.

## Independent adverse tests

I was the reviewer on `cc-check`, `cc-check-scale`, `cc-check-dimension`, `cc-check-equivalent`, `cc-check-coupling` and `cc-check-accuracy`. I knew related grid, selection, moment, trade, coupling and carry arguments and had seen shared filenames and commit subjects. I had no known prior reading of a proof of the present two bounds. The full exposure and tests were frozen before receiving the revision for this review.

- **Adversarial choice of measure.** I tried using nonunique representations to communicate additional information. The union of two equal-size clique graphs contains no other clique of that size. The first proof makes a signed combination directly from lifts of these rigid inputs, with a partner fixed for each of at most six edge types. On larger instances the weighted placement restores each rare atom in every auxiliary state.
- **Injective scalar and overlapping stars.** A single linear reading can identify a whole raw name. I checked the stronger requirement that the entire predicted reading vector be attainable by one average with fixed observed bits. I used one threshold to construct legal binary fields and separate finite product bounds to handle arbitrarily large price coefficients. Directionwise minimization works because the set of attainable average vectors with the given measure is compact and convex. The block still gets all its readings simultaneously.
- **Free equations and witness timing.** A column lift is fixed before the remaining row choices. If no inequality ranks the designated column first, combining lifts for individual competitors constructs an actual private witness with the target projection. This alternative to the pinned separation step applies to unbounded fibers. The count uses a single placement and a single table of raw encodings good across all blocks on most disjoint pairs.

I found no failed premise for either claim. The first missing implication for the sprint is a bound on a private lift reading the entire raw word jointly or using unrestricted shared auxiliary variables. A block selecting its pattern by the value of an injective scalar also lies outside these hypotheses. The verdict leaves the unrestricted separator price open. It does not assess the other claims about direct rows, additional shared coordinates or unions of lifts.

**Possible next check.** At the two-mask-only mass, allow one extra affine reading of all bits per one-edge block. The first proof would need to match that reading while averaging just the forced two-mask names. The second proof invokes rigid inputs with larger supports. This isolates the extra completeness used by the second construction.

## Comparisons and sources

The proof notes give the primary locators for [the rectangle bound](https://arxiv.org/pdf/1307.3543v6#page=3), [neighborliness](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper), [integer sparsification](https://www.epfl.ch/labs/disopt/wp-content/uploads/2018/09/Shmonin2007.pdf#page=61), [integer hull supports](https://arxiv.org/pdf/2006.10847#page=8), [character inversion](https://toc.cs.uchicago.edu/articles/gs001/gs001.pdf#page=2) and [maximum determinant bases](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4). In particular, the support of a vertex in the bounded integer fiber gives another route to the thinning statement. Taking a convex decomposition in that fiber restores all atom coordinates. The one-edge signed combination, private witness assembly and probability verifications here are review deductions. No literature priority is asserted.

I searched the program, historical and public semantic indexes for affine selection, unordered mask statistics, disjointness orders, neighborliness and extension complexity. The earlier `cc-marginal-coupling` comparison uses the same order bound with a stronger completeness hypothesis. Local history was flagged stale. The academic graph had S2AG CS v2 dated 2026-11-10 with incomplete subjects and citing years, Crossref to arXiv through 2026-07, arXiv metadata through 2026-12-29 and selected OpenAlex updates. I probed references and citations for `1307.3543` and `10.1007/s00454-014-9655-9`, `2006.10847` and `10.1137/1.9781611976496.3`, and the published identifiers `10.1007/s10958-014-2171-x`, `10.1016/j.orl.2005.09.008`, `10.4086/toc.gs.2008.001`, `10.1145/1007352.1007367` and `10.1016/j.jcss.2007.04.016`. The two Kaibel–Weltge identifiers gave 13 S2AG citations and no S2AG references. The integer hull preprint gave 19 references and nine citations. Its conference identifier and the Maksimenko identifier lacked resolved S2AG records. I used the available preprints, thesis and author versions, and Maksimenko's abstract for the earlier three-vertex attribution. I did not establish agreement of every edition or independently inspect that earlier original proof.

## Bytes and replay

All 20 pinned files matched the recorded SHA-256 digests, including the parent result. The exact manifest is in this review's result. For the prior `cc-marginal-coupling` ticket I checked the following supporting files at `40d790857fd93590e367000b2fee15cab73212bc`. They match the selection pin's checkout.

| Source | SHA-256 |
|---|---|
| `faces.md` | `5373c89d0773fd1461b596aa8472149899508122c473e13d783d8ec35f149a86` |
| `coupling.md` | `7646948bbf16b6dc78355151ebebd14b923a68af3f97365e08721f9f8a5e445a` |
| `order.md` | `4097e5b9380d4223aa44be90f4eef1ccfabfd4bda9c44c5831ed478a45ffc6cb` |
| `faces.py` | `22fd9158833d83c6b21704c9dce26f96c2be8988c823f8cd65258fb717594a33` |
| `coupling.py` | `1e0517d67b27e4a35085f960f0a6cb829055b4c6011e9743dc8cedc13967e2a0` |
| `choice.py` | `111739819ea18e307bcb3a1a434a436d1a704b6229e1e9c1335fc990a88f5728` |

At the selection pin the sprint `MODEL.md` has SHA-256 `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b` and `controls.py` has `71e81bcc8b4de483c528f7b664a16407b8a3d83b49c49332a93586c166c31530`. The `states.md` difference from the internally cited `acc8a7206985142a717e0422131c32a2cd63c221` is the Fourier source locator.

From the repository root, with the corresponding files present, use the following commands. Byte comparisons guard the local Python imports.

```sh
set -e
rev=444d1c3faa4b2356e69dde18490cc2284ad648cb
s=programs/geometric-complexity/sprints/clique-cut-separator
t=$s/runs/clique-cut-jan02/tickets
p=$t/cc-marginal-selected
c=$t/cc-marginal-coupling
d=$t/cc-check-selection
for f in "$s/controls.py" "$c"/{faces,coupling,choice}.py "$p"/{edge,thin,states,dense,band,sketch}.py; do
  git show "$rev:$f" | cmp - "$f"
done
for f in "$s/controls.py" "$c"/{choice,coupling}.py "$p"/{edge,thin,states,dense,band,sketch}.py "$d"/{one_edge,carry}.py; do
  python3 -B "$f"
done
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Edge Thin States Dense Band Sketch; do
    git show "$rev:$p/$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
  for f in OneEdge Price Lift; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
```

All replays passed, including 3,720 parent two-mask calibrations, 729,872 state pair readings, 9,362 carry corners and 38,292 direction checks. The independent tests add 3,537 edge cases and 74,898 complete field laws. These are finite verification only.

Lean 4.19.0 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound` across 21 pinned and 11 new declarations. [OneEdge.lean](OneEdge.lean) checks clique support and the signed comparison. [Price.lean](Price.lean) checks both finite probability bounds. [Lift.lean](Lift.lean) checks the private witness implication given feasible columns and repair projections. The general mask and state constructions, determinant scaling, placement, carry spacing, finite direction argument, order count and asymptotic assembly remain hand proofs.
