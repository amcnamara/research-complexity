# What the period bound buys

The result offered for `surgery` is the [uniform geometric construction](proof.md). The input plat, its basing and the even integer $P$ determine the entire diagram before any words or target actions are read. The [printer](filling.py) is deterministic, exact and uses no random bits. Its running time counts the emitted letters. The argument gives one specified Dehn filling of one knot. There is no promise that its crossing number is minimal.

## Why use a reflected sequence?

Let $S$ be the number of boxes, including those initially empty. With $b,L$ as in the proof,

```math
S=2(L+b)(2b-1)-b,\qquad
(P-1)S\le N\le 6PS .
```

The lower bound applies to **any** replacement on this layout preserving every residue and requiring magnitude at least three. For an initially zero box, a nonzero multiple of $P$ has magnitude at least $P$. In an active box the representative $1$ or $-1$ itself is forbidden. Every other representative has magnitude at least $P-1$. Thus linear growth in the numerical period is sharp up to a constant for this layout.

There is a further penalty if one requires **each box** to induce the identity on all Fox pairs over one auxiliary modulus $`Q\ge2`$, even if $Q$ may vary with $P$. On $(0,1)$ the first coordinate after $a$ half twists is $a$ modulo $Q$. Thus $Q$ must divide every exponent. There is an active letter, since adjoining $b$ pairs with no crossings gives $b$ components. Its exponent congruent to $1$ or $-1$ modulo $P$ forces $Q$ coprime to $P$. Each of the $S-L$ empty slots must then cost at least $PQ$. For

```math
P=2\,\mathrm{lcm}(1,\ldots,k)
```

one necessarily has $`Q>k`$. Since $`S\ge 2L(2b-1)`$, this stronger certificate cannot have a bound $O(PS)$ uniform in $k$. Restoring the tuple on the whole plat instead gives the stated upper bound for the very same layout. This comparison concerns one specific way to certify bridge number. It gives no lower bound for a different layout, a criterion testing only reachable pairs, or a different geometric method.

## Dependencies and closest comparisons

* **External published inputs.** [Johnson–Moriah, 15 December 2016](https://doi.org/10.2140/agt.2016.16.3361), [Jang, 2014](https://doi.org/10.2140/pjm.2014.267.121) and [Lackenby–Meyerhoff, February 2013 issue](https://doi.org/10.1007/s00222-012-0395-2) give the distance, exterior and exceptional-slope steps respectively. Exact locators, hypotheses and their application are in the [proof](proof.md#from-this-diagram-to-this-filling). The first two were read in journal form and the last theorem in [v1, 8 August 2008](https://arxiv.org/pdf/0808.1176v1#page=1). Their proofs and the external computer-assisted bound have not been independently reverified here.
* **Earlier method.** [Samperton, v4, 5 May 2023, Propositions 8 and 10](https://arxiv.org/pdf/2201.00857v4#page=8) uses a fixed period to pad a plat while preserving a quantum invariant. The coloring bound on bridge number is classical. See [Clark et al., v2, §7, p. 14](https://arxiv.org/pdf/1312.3307v2#page=14) and the reference there. The archive's `branches/high-distance-cover-transfer.md`, HD-PLAT and HD-TOWER, already gives the Fox and coprime-prime method for finite targets and growing degree. `branches/odd-permutation-cover-cutoffs.md`, OC-PHASE, already uses a full twist on a product-one tuple. Both were read at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6`. Neither the full twist identity nor the general idea of adding large twists is claimed as new.
* **Other geometry.** [Lazarovich–Moriah–Pinsky, v1, Theorem 1.1](https://arxiv.org/pdf/2111.14231v1#page=1) treats highly twisted plats. Their [2025 Theorem A](https://doi.org/10.2140/agt.2025.25.207) and [Futer–Purcell, v3, Theorem 1.4](https://arxiv.org/pdf/math/0412307v3#page=2) use prime, twist-reduced diagrams. [Generating Infinitely Many Hyperbolic Knots with Plats, v2, Theorem 1.1](https://arxiv.org/pdf/2410.17443v2#page=1) uses powers of a generic pseudo-Anosov braid. No such additional geometric test is required in the proof above.
* **Nearby hyperbolization.** [Samperton–Weiss, v2, 20 April 2026, Theorem 3.3.1 and proof](https://arxiv.org/pdf/2602.02885v2#page=15) state polynomial hyperbolic replacement with matching counts for a fixed finite group. Their argument uses a common surface and a map fixing its representations, a mechanism with consequences beyond counts. [Ennes–Maria, v3, 26 June 2025, Theorem 1 on p. 15](https://arxiv.org/pdf/2503.02814v3#page=15) explicitly gives three Heegaard diagrams with one geometric guarantee, despite singular wording earlier. I did not settle whether the [journal version](https://doi.org/10.1007/s41468-026-00245-z) changes this step. These comparisons do not supply a printed plat with prescribed slot residues, certified bridge number and a specific numerator-one surgery. No implication here depends on resolving the output count in those papers.
* **Application premise.** The [composition test](checks.md#pinned-composition-test) cites the based words and the separate peripheral argument with exact revisions. One can use $P=60$ for actions on the five-sheeted fillings under that argument. The upper bound above is unconditional for the geometry, including when $P$ is too small for peripheral transport. The topology theorems concern the actual exterior and its filling. No statement about the existence of a solver follows.

## Coverage and handback

On 29 December 2026 I used the lexical and semantic project index, the academic graph and direct primary sources. Queries included highly twisted plats, bridge distance and plat projections, exceptional slopes and alternating surgery. Citation searches used the arXiv and journal identifiers where available, including `1312.7093`, `2111.14231`, `2205.00703`, `0808.1176`, `math/0412307`, `2410.17443`, `2201.00857`, `2503.02814` and `2602.02885`. The local arXiv release 316 has an overlay through 29 December. The CS-only Semantic Scholar snapshot is dated 10 November 2026 with citing years from 2020. The DOI-to-preprint snapshot is July 2026. The shared queue supplied full texts and incoming OpenAlex records. OpenAlex jobs reported incomplete reference refreshes and a Semantic Scholar request for Jang was throttled. I checked the indexed theorem passages against the cited texts. Other editions, imitation constructions and uncatalogued papers may overlap. Priority remains open.

The [independent review](../check-filling/review.md) at `c7f70dddab902cb339f2691f5c8e06df3f0d0713` confirmed the geometry and conditional implication in `proof.md` pinned at `0051039becb4fdd6ebca6909520c2a414ef57506`. The reviewer disclosed prior exposure to the route and rebuilt the coloring argument by discrete reflection. The pin excludes the later [printer and tests](checks.md), [Lean calculation](formal.md) and the cost comparison here.

The next useful test is whether word length and locality can be controlled after converting the printed surgery description to a triangulation. A polynomial count of crossings alone cannot certify local loop lengths.
