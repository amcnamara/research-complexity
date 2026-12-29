# Trusted neighbourhoods and exact centre membership

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md) and evidence for alternative.** A proposed full face can be recognized from a single visible shell on *every* valid graph in the two placements. Past the last such shell there is a fixed example forcing linear distinct rereads, even though **all observations supplied to the scan are true**. There is a separate threshold for using the observations as trusted copies by a reversible change of names.

## Reading the result

Use the [exact convention](window.md). Vertices have $m$ bits and the grid side is $`64\cdot2^m`$. The initial address letter gives the literal half. Supply the two-bit labels of lattice vertices at distances $`r\lt t\le R`$ in a fixed order, with a distinct outside marker, no direct observation of the three proposed vertices and no sign. Offsets are implicit. No correctness is required on false observation lists. The scan must be exact on **every** legal address, with a fixed common deterministic sequence, at polynomial width. Count distinct repeated names and total extra reads separately. Every copy and auxiliary position carries the same charge. A relabelling is a whole-cube bijection fixing zero and the first letter, with both row sizes bounded independently of $m$.

For the square-corner convention and a nonempty annulus with $`R\ge2`$, the result is particularly simple.

| Rule for the final one-sided tile | Zero repeats on every valid-source input after every allowed change | First exclusion radius allowing linear distinct repeats in raw names |
|---|---:|---:|
| Original rim | $`0\le r\le8`$ | 9 |
| Centred | $`0\le r\le16`$ | 17 |

For the rim, shell one **alone** misses one orientation. About the nearest face vertex, the first hard radii are 8 and 16 respectively. An empty list provides no visibility. These cases are included in the [complete shell table](universal.md#worst-case-over-the-printed-descriptions). The proof tests positions, signs and all candidate displacements. A signed total alone can lose the local answer through cancellation, even on a shell whose labels suffice.

In a hidden regime, [the lower bound](hidden.md) holds on the explicit family of proposal locality six. At any fixed proposal locality the upper bound is linear extra reads. These orders are in $m$, even if the printed list is much longer. The quantifiers on trusted data matter.

* In raw names, or under permutations, the lower bound holds even for polynomially many true labels. With $`o(m)`$ trusted bits it holds for **every** bounded two-way local change.
* With $`\Omega(m)`$ true label bits one can choose a bounded local change giving zero repeats at constant width on **every** fixed-locality description. The caps may depend on the locality and the constant fraction. [Positive sides of a shell](universal.md#a-long-annulus-gives-storage-even-on-arbitrary-inputs) give reliable redundant bits even when the annulus is thin or touches the outside. Thus with outer radius growing one must specify the amount and encoding of trusted data as well as the hole.
* [One trusted absolute coordinate](copies.md#supplying-actual-coordinates) can already supply a second grouping of the data on the hard family. A change of cap two can erase the usefulness of all those copies. For the separate [checked suffix variant](padding.md), checking $q$ arbitrary padding slots can itself force $`\Omega(q)`$ total repeats and $`\Omega(\min(m,q))`$ distinct ones at polynomial width when $`q/\log m\to\infty`$. This is a worst choice of names. Promised zero slots instead add trusted capacity.

The succinct setting matters. At polynomial side there are only polynomially many full addresses. Every one determines its unique truthful data and any required zero suffix. A prefix tree on their encoded words reads each coordinate once at polynomial width. The same observation applies to a polynomial bound on the number of such words with nonuniform advice. No width claim here uses the time cost of deciding the common half. In the example forcing the lower bound **all full triangles are in the first half**. A separator of descriptions could output that colour without processing an address. A necessary conversion to charged inspection remains missing.

## Exposure and revisions

I authored [bit-face-reads](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/checks.md) and its earlier local-change, product and reread inputs. This is a continuation. Before new comparisons I recorded the prediction that crossing counts might decide a small hole and that a larger hole hiding the whole occupied pair would admit true empty no locations. I also recorded the competing explanation that independent views or trusted zeros could remove the cost after a change of names. I had seen the assignment's warning about consistency.

A simple reuse of the old lower bound fails because an accepted mixture may have false observations. Instead record just enough to keep the inverse images of split trusted slots correct, and show that **a batch failure** forces the entire observation to agree with a real no instance. No general closure of the promise is used. The exact visibility test was developed after inspecting the fixed fillings. I first predicted the simple winding test, then measured the isolated pair and found the last-shell cancellation. The general upper bound subtracts the contribution of a neighbour using its actual visible tile trace. The nearest-vertex convention uses a rectangle with one corner removed. The first estimate for the centred winding endpoint was high by one. The enclosing-square test and the finite checks both give last nonzero corner contours at 16 and 15 on the centred pair.

The first positive result on many trusted slots used a block equality bit on the two raw arrays. The subsequent uniform argument uses one local transition table per constant number of foreground reads. Taking the positive sides for spare bits avoids special handling at the base. The [paired circuit](window.md#the-fixed-family-and-the-whole-set-of-full-faces) and the more general fixed-locality circuits have $`O_K(m\log(m+1))`$ printed bits for proposals and labeller, with all data and relabelling costs charged separately. No efficient procedure for finding a full face is an assumption of the proofs.

## Primary comparisons

* [Friedl, Ivanyos, Santha and Verhoeven, 24 May 2005, Theorem 2](https://arxiv.org/pdf/quant-ph/0505185#page=6) give the signed boundary formula for oriented pseudo-manifolds. Their cost model uses label queries to find a simplex. See the [FCT record](https://doi.org/10.1007/11537311_22) and [journal record](https://doi.org/10.1007/s00224-008-9121-2). [Musin, v2, 9 November 2026, Theorem 2](https://arxiv.org/pdf/1405.7513v2#page=3) states the planar signed count with winding number. The cancellation identity is prior. Here a particular address is proposed, and the available truthful labels can omit the centre and enclose several contributions.
* [Chen and Deng, TR06-037, Section 5](https://eccc.weizmann.ac.il/report/2006/037/download/#page=7) decode trichromatic triangles. [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) give the signed endpoint correspondence. The fixed grid, literal half, tile fillings and family here are from [the signed grid](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md) and [the previous exact address record](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md). The claim changed from testing the entire annotated word to deciding a partial function on true observations.
* [Sieling, JCSS 1996, abstract](https://doi.org/10.1006/jcss.1996.0050) counts variables tested repeatedly on a path. [Krause, RAIRO 1992, Lemma 4.3](https://www.numdam.org/item/ITA_1992__26_6_507_0.pdf#page=15) uses state records at segment boundaries to form rectangle covers. The [earlier fixed-sequence work](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/checks.md) charges repeated physical names and their multiplicities. The [marked argument](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md) and [shore comparisons](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md) underlie the batched product bound. The new step is to establish its precise product hypothesis on a domain where erroneous observations can be accepted freely. The uniform upper bound also prices the simultaneous use of true label bits as local storage.

I checked the published program evidence and pinned the inputs at `512cf6464b11d551b89686f89594a1c22906779e`. I used scoped lexical and semantic searches, the historical collection and the offline academic graph, including searches for signed Sperner boundary counts, neighbourhoods, trusted auxiliary data, products and repeated tests. The historical collection warned about staleness. The academic snapshot reported S2AG CS v2 of 10 November 2026, arXiv 316 with updates through 25 December and Crossref-to-arXiv July 2026. Both citation directions were checked for the two boundary preprints and their preprint DOIs, the two Friedl et al. publication records, Sieling's DOI, [Jukna and Razborov](https://doi.org/10.1016/S0166-218X(98)00042-0), [Krause's conference record](https://doi.org/10.1007/BFb0029633) and the signed preprint. Several records, including the FCT identifier, had no matches or sparse links. I used primary statements for the named comparisons with numbering specific to the cited versions. Other editions and attribution of related local observation or partial-function bounds remain unresolved. There is no priority or independent review claim.

## Replay and scope of verification

Run from the checkout root. The Python checks use the pinned published code and first compare the imported files to its Git objects. The Lean files use the checkout toolchain, Lean 4.19.0.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face
for f in patterns uniform cases meshes; do python3 -B "$d/$f.py"; done
(
  cd lean
  for f in Rings Promise Contour Marks; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
for f in "$d"/*.md; do node graph/github_math.cjs "$f"; done
node --test graph/test_markdown_math.cjs
```

* [patterns.py](patterns.py) reconstructs the empty, one-way, cycle and origin pictures for both fillings, checks the affected full sites, computes the shell ranges and matches all four Lean point lists.
* [uniform.py](uniform.py) checks 108 classifiers on the allowed tile words, 96 contour cases, 4,830 seam sites and 128 transition-bit identities.
* [cases.py](cases.py) checks 428 single-shell cases and 2,208 annuli, then 1,048,576 pairs of ten-bit arrays, with 88 regular one-way data words. It also checks 303,104 site-coordinate translations, the involution on a small domain and an invalid-helper control.
* [meshes.py](meshes.py) enumerates all source-valid partial injections after loop deletion on two and four vertices and four additional eight-vertex examples. It collects every full site independently of the residue filters, then compares the actual signs with the shell tests at every candidate passing those filters, including false locations outside the tile rectangle. The 127,082 checks comprised 2,695 yes and 124,387 no cases.

The following are the dependencies reported by `#print axioms`.

| File | Formal coverage |
|---|---|
| [Rings.lean](Rings.lean) | The four distance-mask computations use `propext`. |
| [Promise.lean](Promise.lean) | `restore` and `force` use `propext`, `Classical.choice` and `Quot.sound`. `aligned` uses `propext` and `Quot.sound`. |
| [Contour.lean](Contour.lean) | `same_step` uses `propext` and `Quot.sound`. `rim`, `centre` and `free_side` also use `Classical.choice`. `involution` and `extract` report no axioms. |
| [Marks.lean](Marks.lean) | `balanced` and `finalTurn` report no axioms. They compute the local tests directly from the lifted height extension on 19 balanced tiles and three final turns. |

In the last computation, port codes 0, 1 and 2 mean exit, unused and entry. Heights start at 12. The first marked position on a reverse traversal of a side of length $w$ with lower Cartesian offset $j$ is $`w-j-1`$. In the centred positive filling the rectangle immediately below the centre has width six, height five and exits at the top. The two local positions and the third trace position become $`(1,4),(1,5),(3,3)`$ in this rectangle. Swapping the nonzero labels handles the reverse sign. The original one-sided rim interiors are zero.

The relation between tables and the global routes, the contour argument, spatial promise implication, construction and counting of products, asymptotic width and printing costs, and the checked-suffix estimates are hand proofs. The finite tests and theorems with hypotheses do not establish these steps independently.

**Next decision.** A review could test the misaligned no locations and the preceding-tile correction at rim radius nine. A distinct question asks what happens with only a specified sparse subset of an informative shell, where a complete contour may be unavailable and neither trustworthy storage nor one isolated marker is guaranteed. A transfer to unrestricted colour computation would require a reason that every separator performs a charged observation of the proposed face.
