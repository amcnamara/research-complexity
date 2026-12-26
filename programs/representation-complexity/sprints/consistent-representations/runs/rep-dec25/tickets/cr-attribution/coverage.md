# Citation coverage and the competing memory model

26 December 2026 UTC · SYNTH · cr-attribution · structural comparisons at `c876a5e045a36312e5b3babd6e7d37ccbe11e6e7`

## A close finite-horizon result for RANK

A citation of Fanizza, Lumbreras and Winter deserves a stronger comparison than exact homogeneous realization. **Douglas and Mghirbi** [v1.0.0](https://zenodo.org/records/25482547) and [v1.1.0](https://zenodo.org/records/25500668) both have the following statements in §§10.2–10.3. These are preprint claims. Their competitor can change maps with the horizon **and with the time within it**.

* [Lemma 10.4, p. 25 in v1.1.0](https://zenodo.org/records/25500668/files/realization-and-invariants-undecidable-v1.1.0.pdf#page=25) starts from a fixed TV gap against every length-block generator of given memory and arbitrary initial state. One omitted symbol makes the target blocks independent under their reset hypothesis. Conditional on the past, the competitor's memory still suffices for the next block. Multiplying bounds on conditional affinities gives exponential loss. Corollary 10.5 uses this for specified excluded budgets.
* Theorem C changes the readout of a rank-six family. Proposition 10.6 and Corollary 10.7 give finite-length TV bounds, including a classical lower bound of order at least $`\log\log N`$ in the specified nonhalting case. Their quantum lower bound concerns the regime below the threshold for any finite quantum realization. It cannot start the required separation from a **fixed finite quantum source** in that regime. Their classical lower bound allows polylogarithmic costs.

Even a much stronger chronological lower bound needs a new argument for a tree. Here is a control allowing arbitrary time-dependent quantum memory maps. Draw a uniform $m$-bit string and print it twice. Pair equal positions by two-leaf subtrees and join the pairs by products. A normalized scalar amplitude has width two. In chronological order a generator of memory dimension $D$ produces

```math
 Q(x,y)=q_x\,\mathrm{tr}(\rho_x E_y),
 \qquad E_y\succeq0,\qquad \sum_y E_y=I_D.
```

Here $`q_x`$ is the first-half probability, $`\rho_x`$ the memory state after seeing it and the future measurement includes the whole second half. Zero prefixes can use any state. All memory carrying past information is charged. By Cauchy–Schwarz and $`\rho_x\preceq I_D`$,

```math
 1-\mathrm{TV}(P,Q)\le A(P,Q)
 =2^{-m/2}\sum_x\sqrt{q_x\,\mathrm{tr}(\rho_x E_x)}
 \le\sqrt{D/2^m}.
```

So even fixed error $`\delta\lt1`$ costs at least $`2^m(1-\delta)^2`$ in this order. Classical states are a diagonal case. This tests **competitor inclusion** only. The example need not be a stationary target. The [local independent-block argument](../cr-width/amplification.md) at `b3668b1cb35d9da71248c3bd95af031a2cac651c` needs both arbitrary splits and a rooted test with topology fixed before each control. A chronological conditional bound alone provides neither. Credit earlier affinity amplification without attributing the tree theorem to it.

## Other leads and editions

* **Reuse.** [Chayes, Machta and Redner, journal p. 24, (13)](https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf#page=8) matches the doubled energy in the preprint cited in [reuse](reuse.md). The journal is volume 93 (1998). The v1 binary majorization PDF matched the unversioned bytes. The [Evidence Horizons comparison](https://zenodo.org/records/25245868) was in edition 0.7, PDF pp. 191 and 666. Those leads leave open a prior approximate mixture bound after *global* normalization with unrestricted cross interactions.
* **Support.** The positive-capacity reduction to a Z-channel occurs already in [Bunte, Lapidoth and Samorodnitsky v1, p. 3](https://arxiv.org/pdf/1309.4930v1#page=3) and survives v2. The [2014 journal record](https://doi.org/10.1109/TIT.2014.2322624) and [1968 record](https://doi.org/10.1109/TIT.1968.1054129) were matched bibliographically. Attribution of the 1968 observation relies on the explicit 2012 credit. For Heller the proof correction is reported immediately after [Theorem 4.38](https://petersen.web.unc.edu/wp-content/uploads/sites/17054/2018/04/06Jan2010.pdf#page=38). A uniform bound for each fixed channel must still allow redesign of every observed tree and every horizon.
* **Simulation.** [Loconte, Javaloy and Vergari v2, Theorems 2–3](https://arxiv.org/pdf/2512.17090v2#page=7) use unitarity or further structure on an **available** circuit to normalize or marginalize its squared modulus. [Amorese and Lahijanian v1, Theorem 1](https://arxiv.org/pdf/2604.07525v1#page=4) test conditional normalization in a given separable basis. [The citation of the common-superclass paper, Theorem 1](https://zenodo.org/records/25428124) estimates relative TV between two given trees. These are different input promises. For the December chain lower bound see [the two-version comparison](../cr-scope/scope.md) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`. I rechecked the 25 December archive at `25632540`. The missing compiler may redesign the common tree but must pay for the full output.
* **Partition.** [Xyraélis, draft 1.0, Algorithm A and Theorems A and C](https://zenodo.org/records/25166410) makes a particularly close timing comparison. The algorithm selects a level **after** its first observation. The stated preset obstruction on p. 8 requires one estimator unbiased for the cosine of a mean on *all* finite-support laws without a scale, with a uniform second-moment envelope. In [cr-rounds](../cr-rounds/moments.md) the number and durations of trials in a replica are known given the random level and scale. The law and the smooth windows obey specific count bounds. The final loss is simultaneous additive error. Neither the adaptive estimator nor the universal obstruction settles this experiment. The [2015 conference](https://doi.org/10.1109/WSC.2015.7408524) discrepancy is documented in [partition](partition.md). I found no official erratum resolving it.

## Search boundary and replay

I used the [screen](../../../../../../../../.tasks/consistent-representations/screen.tsv), [document ledger](../../../../../../../../.tasks/consistent-representations/documents.tsv) and [December comparison](../../../../../../../../metrics/2026-12-23-literature.md) with the assigned snapshot. I searched the program and paper indexes with lexical and vector matches, the historical records and artifact collections lexically, and the academic titles and citation graph separately. Representative queries were `mixtures Ising visible parity threshold`, `mixed rearrangement additive triples`, `stationary quantum channel support approximation`, `monotone circuit compatible squares tree tensors` and `two batch measurement inverse estimation exposure`. I followed author, version, correction and title leads in public sources. This was a targeted screen of statements and citations. I did not read every citing work.

Replay a neighborhood from the checkout with `python3 -B graph/ontology.py scholar cite ID --all`. Use separate identifiers for the preprint and the proceedings. The S2AG CS snapshot was dated 10 November 2026 with citing years from 2020. Crossref-to-arXiv links were from July, and arXiv metadata extended through 25 December. OpenAlex incoming counts below are records per seed, with overlap possible.

| Focus | Seeds in order | Incoming records | Snapshot UTC |
|---|---|---|---|
| Mixed extremum | `arxiv:2609.07855`, `arxiv:2611.37848` | 2, 0 | 26 Dec |
| Mixtures and duplication | `arxiv:1008.0204`, `doi:10.1023/b:joss.0000026726.43558.80` | 7, 54 | 26 Dec |
| Support | `doi:10.1109/allerton.2012.6483445`, `doi:10.1109/tit.2014.2322624`, `arxiv:2209.11225` | 12, 16, 34 | 26 Dec |
| Squared circuits | `arxiv:2408.11778`, `arxiv:2612.18359` | 33, 1 | 26 Dec |
| Balancing and conversion | `arxiv:2411.12256`, `arxiv:2605.00106` | 15, 8 | 23 Dec |
| Timing | `doi:10.1109/wsc.2015.7408524`, `arxiv:2204.04808` | 95, 22 | 26 Dec |

**Failed coverage.** All nine new OpenAlex requests updated incoming records but reported incomplete refresh because the shared adapter could not refresh outgoing references. I checked the resulting incoming snapshots, available local reference lists, selected bibliographies and direct Crossref identifiers. The conference timing DOI had zero outgoing S2AG records despite 18 references in Crossref. No S2AG match resolved the binary majorization seed. Some title results were capped and noisy. I discarded unrelated title matches. Metadata without a linked correction is weak evidence. The AAAI Question 1 PDF refetch returned 403, so I used the indexed publisher text and v3. Springer requests for the [instrument paper](https://doi.org/10.1007/s00220-023-04913-4) and [noisy amplitude paper](https://doi.org/10.1007/s11128-021-03215-9) returned 503. Those comparisons use v2 and v3 respectively. I recovered the KR proceedings from its [article page](https://proceedings.kr.org/2026/52/). No priority verdict follows from missing edges or inaccessible editions.

### Selected PDF fingerprints

SHA-256 of the inspected bytes. The publisher path and theorem are linked in each area note. The AAAI publisher digest is in the document ledger above.

| Edition | Digest |
|---|---|
| Huczynska, Rakhmonov and Yip v1 | `a1f5d5feb80c785653dfab7022ab39889ae8acf5d103f6513a7fc570ed23d386` |
| Bunte and Lapidoth Allerton | `3c82f569c06f1d38e18d7716873603984277c17555426633b11b46d89346af06` |
| Douglas and Mghirbi v1.1.0 | `cb778d6731b8d8dc393d624e6d9740a738dc883595fc8fb1a7e57d84ac42fd24` |
| H. Zhang et al. PMLR | `2cdc819f2117c7f66d75a78d93efe46439b8369466c066630239a7578e10ce68` |
| Quist et al. KR | `f494cb35a92986f7cc46b40cab8dbf8b8980c0a04dfcc5b5e9d89ae1d5f90ab4` |
| Blanchet and Glynn WSC | `97d503b7fd41204c5bb157aca22b56655ea594f0d5cd7f7bcdf0aab0a1b82387` |
| Syed and Wang PMLR | `977951a73b8b2b5fc2d4eef10d6fd2948efe049623541f2e4a2e9acefa5f6c77` |
| Wang and Wang JMLR | `916f57ea2629c2104ae40a34159872afc5c0795a11a62f6d872a131c914ca797` |
