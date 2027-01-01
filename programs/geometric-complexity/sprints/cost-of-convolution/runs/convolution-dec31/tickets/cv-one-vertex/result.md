# Fixed linear membership near one prescribed vertex

**Author candidate for [transfer](../../../../../../OBLIGATIONS.md).** Order $D$ marked inequalities are necessary on the correlation family for polynomial positive cost. The proposed inference of order $`D\log D`$ from the known boundary traces fails, even retaining the independent tag equalities and simultaneous choices of adjacent lengths. Whether that larger marked cost holds specifically for $`C_n`$ remains open.

Fix the vertex $z$ before the presentation. Use one exact real pair $`R=C_n+Q`$ for all signed prices and all ties, $`D=n(n+1)/2`$, positive lift cost $`b\le n^A`$ for fixed $A$ and negative cost $a$, counting both. Equations are free, fibers may be unbounded, and the conclusions hold after any redesign meeting these hypotheses. Select $k$ negative inequalities to form feasible tight sublists. All omitted inequalities still constrain feasibility. Require one fixed real linear combination of their reflected-sum membership bits to equal the target indicator throughout some open neighborhood of $z$. The neighborhood, row choices and weights may depend on the pair and the vertex. The test is exact and deterministic.

## What is decided

* [Exact criterion, (1)–(5)](cone.md) at `896183d295e828c8fa8ca1b3e1cd60d410adb5a8`. Group labels by the smallest face containing their negative image that is exposed somewhere on the closed vertex cone. Each group needs total coefficient $`(-1)^{\dim F}`$ if its face $F$ is exposed in the interior, zero otherwise. Every interior-visible face needs a label and one per such face suffices. This determines the minimum support size for any sufficient set of marks.
* [Singleton and incidence estimates, (10)–(15)](incidence.md) at `d136f5a1396499f89b16a421baccad00fd82f010`. At **each** incident edge, terms whose negative images are individual oriented wall vertices already need $`\Omega_A(D)`$ marked rows among them. The exact two-point proof uses the [Kaibel–Weltge v6 rectangle estimate, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) and the published [separated locations](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-065327-separated-locations.md) and [visible chains](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) arguments at `818a7b2b4290e21e407b4fead4c8ea82230b19ee`. No approximation preprint is required.
* If $`k=o(D\log D)`$, then for any fixed small $`\epsilon\gt0`$ there is **one trace** with $`2^{\Omega_{A,\epsilon}(D)}`$ members each forcing at least $`(1/2-\epsilon)D\log_2 D`$ distinct unmarked inequalities tight throughout the negative preimages of its projection fiber. The corresponding positive edges separately force the same order of tight rows on the positive side. These counts can overlap.
* [Two priced counterexamples](star.md) at `344a12a4d0fac4497f6e31a0216802adbe22d2f9` give log boundary count at least $`D\log_2 D-O(D)`$ on other targets, with $`O(D^6)`$ total and $`\Theta(\log D)`$ marks or $`O(D\log D)`$ total and $`\Theta(D)`$ marks. Both even pass a single partial alternating sum near the prescribed endpoint.
* [Stronger test, (16)–(21)](tuples.md) at `e80dffd337e8469b14dafa38cd3948c2e698bd55`. Recovering any constant fraction of the tag information on enough arrays with boundedly many interior-visible faces would suffice. At matching dimension and order $`D\log D`$ total cost the product control preserves every chain distinction on exponentially large traces. It needs $`p-1`$ such faces to separate all $p$ anchors and polynomially many in $p$ even for a constant fraction on balanced arrays. Its local marks still cost $`\Theta(D)`$.

## The precise point of failure

The [earlier all-vertex result](../cv-translate/local.md) at `00eb0698031175440f45d71683aa99e186926eb5` has common coefficients across vertices. The [joining-price test](../../reports/2027-01-01-local-jumps.md) at `fb0362434ea0d46fecdd0a225c9441b9b0bcccc8` allows an ambient price ball. Neither quantifier is available here. The full trace may record many distinctions that no single interior face retains.

There is a direct geometric check. For an accessible face $`F=Q^u`$ at $`u\in N_C(z)`$ put $`L_F=\mathrm{span}(F-F)`$. Then

```math
 F\text{ is interior-visible}
 \quad\Longleftrightarrow\quad
 L_F\cap\mathrm{cone}(C-z)=\{0\}.
```

An interior exposing price vanishes on $`L_F`$ and is strictly negative on nonzero tangent directions. Conversely project the convex hull of all other target vertices minus $z$ onto $`L_F^\perp`$. The intersection condition excludes zero from that compact hull by extremality of $z$. Strict separation gives a price constant on $F$ that strictly prefers $z$. Adding a sufficiently small positive multiple to $u$ retains $F$ exactly and moves into the interior. The point target is immediate. In the tied-block control the two face spans coincide at the chosen boundary prices, so this intersection is nontrivial.

A distinct next structural question is whether the **additional product refinements of the actual correlation face** force the bounded-tuple premise of (18), or enough other visible faces to make up the loss. The controls do not have those refinements. A negative answer to the tuple question alone would leave other ways to price the marks open. There is no improvement over the [verified order of total cost](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`, exclusion of all polynomials or independently reviewed new transfer here.

## Attribution and checks

[Lawrence (1988), Section 7, Theorem 16, p. 323](https://link.springer.com/content/pdf/10.1007/BF02187915.pdf#page=17) gives the polarity homomorphism with the sign used here. The cap check in [cone.md](cone.md#polarizing-the-local-equality) supplies the finite real version. Sufficiency of the alternating signs can also be read off from the [Brianchon–Gram identity in Ardila–Sanchez v3, Theorem 4.5, p. 22](https://arxiv.org/pdf/2010.11178v3#page=22), [journal record](https://doi.org/10.1093/imrn/rnab355). Apply it to $`P=Q+\mathrm{cone}(C-z)`$, pointed since $z$ is a vertex. Its relatively bounded faces are exactly its bounded faces. Evaluate at $`x_0+t d`$ with $`x_0\in P`$ and large positive $t$. Every translated tangent cone in the formula contains $`x_0`$, so its eventual indicator is that of its recession cone at $d$. The left side gives $`1_{\mathrm{cone}(C-z)}(d)`$. On a bounded face $F$ the recession cone of the tangent cone has polar $`N_C(z)\cap N_Q(F)`$, precisely the polar for a label with least face $F$. This gives the local sum. The group necessity, marked rows and incidence tests need additional arguments. No priority is claimed for polarity, the alternating identity or the earlier two-point and chain methods.

I used the [sprint comparison](../../../../LITERATURE.md), [search record](../../../../SEARCH.md), [historical transfer](../../../../TRANSFER.md) and [model](../../../../../../CONTROL.md) for scope. No new rational conversion is used. Search included local program and semantic paper queries on polar cones, normal restrictions, Euler inversion and marked faces, plus the offline academic graph and external searches on valuations, bounded polyhedral faces and the priced controls. The citation and reference samples included Lawrence, Ardila–Sanchez, Kaibel–Weltge, Goemans, Kaibel–Pashkovich and Castillo–Ferroni under preprint and publication identifiers where located. The snapshot used arXiv 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, Crossref through July 2026 and selected updates. Several records lacked a resolved corpus identifier or reference list, including the recent squared-height comparison. [The controls](star.md) give direct verifications and pin the source versions used. Journal texts were not systematically compared to the cited preprints. Priority remains open.

**Review status.** Prior exposure included authorship of the earlier [membership comparison](../cv-translate/result.md) and its program and source reading. Starting revision `5be68b4f17860c5e4d44f05d322b809604839611`. The initial adverse test was loss of boundary faces after restriction to one vertex cone with common weights. The bounded probe was scheduled through 04:34:31 UTC on 1 January 2027 and decided earlier on this inference. The proofs are hand arguments. No independent review of this ticket is claimed.

Run the following from this directory. [Lean replay](replay.py) checks thirteen new finite or algebraic lemmas plus the three pinned parent lemmas with standard axioms only. Each note states which geometric and asymptotic steps remain outside Lean. The integer scripts test the explicit controls and counting lemmas. The sprint controls test the underlying signed convention and small examples.

```sh
python3 -B star.py
python3 -B incidence.py
python3 -B tuples.py
python3 -B replay.py
python3 -B ../../../../controls.py
```
