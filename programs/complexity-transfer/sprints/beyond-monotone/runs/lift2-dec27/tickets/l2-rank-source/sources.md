# Which bounds apply to enabled-column rank?

**HOST · compare · 28 December 2026 UTC.** Here $r$ is binary row rank, $p$ is binary column count, $D$ counts monotone binary Boolean gates deciding full rank on every subset, and $N$ counts sites and wires of the binary linear map from row coefficients to the $p$ outputs. Logs are binary unless marked otherwise. The new deductions are in [bases.md](bases.md) and [rank.md](rank.md). I found no primary statement giving their exact bounds in the charged model. Priority remains open.

## The stated theorem and its proof

[Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, *Negations are powerful even in small depth*](https://arxiv.org/abs/2512.19515) has one listed arXiv version, v1 of 22 December 2025. The unversioned PDF and v1 were byte-identical. The [STOC 2026 record](https://doi.org/10.1145/3798129.3800911) is pp. 2071–2082. I checked the [proceedings abstract](https://cris.technion.ac.il/en/publications/negations-are-powerful-even-in-small-depth/), the Crossref and OpenAlex records, and [Sheshadri's citation 4](https://arxiv.org/pdf/2608.07611v2#page=53), which names [ECCC TR25-219](https://eccc.weizmann.ac.il/report/2025/219/) as the full version. The proceedings PDF was inaccessible and the ECCC landing page returned an outage notice. I use the numbering, hypotheses and proof of the arXiv PDF. I cannot certify line-by-line agreement with an ECCC revision or the proceedings.

[Theorem 1.5](https://arxiv.org/pdf/2512.19515v1#page=5) expresses the exponent as $`1/3-o(1)`$ in Boolean input length. [Corollary 4.15 and Theorem 4.16, printed p. 28](https://arxiv.org/pdf/2512.19515v1#page=30) give the following actual sequence. Use $n$ for the **field** dimension and $b$ for the paper's extension degree. Then

```math
 m=\lceil n^{3/2}(\log n)^2\rceil,\quad b=\lceil\log_2 m\rceil,\quad
 r=bn,\quad p=bm .
```

The binary generator in equation (8) expands each field output into its own $b$ bits. The predicate asks for rank $r$ on the enabled columns, even when fewer than $r$ are enabled. A padding argument to all Boolean lengths may use unused bits. On the host it suffices to select an actual length, with consecutive lengths having ratio tending to one.

For general $`m\gt n`$ the printed corollary bounds the binary distances by $`m-n\le d(C)\le 2b(m-n)`$ and $`n\le d^*(C)\le 2bn`$. Its proof gives $`d(C)\ge m-n+1`$ and $`d^*(C)\ge n+1`$ from Reed–Solomon distance and independence. [Theorem 4.3](https://arxiv.org/pdf/2512.19515v1#page=23) requires **strict** $`d(C)\gt d`$, $`d^*(C)\gt t`$ and $`d\gt2r`$. Its displayed bound, for absolute constants $`c,c_0\gt0`$, is of the form

```math
 D\ \ge\ \left(\frac{c d}{r\sqrt t}\right)^{\sqrt t/(c_0\log p)} .
 \qquad (1)
```

The proof of Theorem 4.16 takes $`d=d(C)-1`$ and $`t=d^*(C)-1`$. Although its intermediate comparison writes a weak inequality with $`2bn`$, the strict one follows for large $n$ since $`m-n\gt2bn`$. Its final quantitative estimate is

```math
 \log D=\Omega\left(\frac{m^{1/3}\log\log m}{(\log m)^2}\right)
 \quad\text{or equivalently}\quad
 \log D=\Omega\left(\frac{p^{1/3}\log\log p}{(\log p)^{7/3}}\right).
 \qquad (2)
```

The theorem's $`p^{1/3-o(1)}`$ exponent alone does not guarantee a constant times $`p^{1/3}`$. A sharper substitution into (1) uses $`d=m-n`$ and $`t=n`$, both allowed by the proof of the corollary. The base grows at least as $`\log n`$ up to constants and the exponent is of order $`\sqrt n/\log n`$. Thus my direct reading gives

```math
 \log D=\Omega\left(\frac{\sqrt n\log\log n}{\log n}\right)
 \quad\text{or equivalently}\quad
 \log D=\Omega\left(\frac{p^{1/3}\log\log p}{(\log p)^2}\right).
 \qquad (3)
```

Inputs cost at most an additive $p$ if separately counted. Constants can be eliminated by propagation. Both changes preserve these exponential estimates. The [subspace polynomial network](bases.md#apply-the-argument-before-choosing-a-host) gives $`p\le N\le O(p(\log p)^2)`$. Consequently (2) and (3) guarantee respective denominators $`(\log N)^3`$ and $`(\log N)^{8/3}`$ with numerator $`N^{1/3}\log\log N`$. These are deductions using an upper bound on $N$. A dense row expansion would cost up to $`O(rp)`$.

**If monomial coefficient bits are prescribed.** Even for the standard Vandermonde generator one can charge the basis conversion at all the lengths used here. Pad the $n$ input coefficients to the next power of two. On a list of length $`2^j`$, divide the current polynomial by the monic $`S_{j-1}`$ of degree $`2^{j-1}`$ from [the network construction](bases.md#apply-the-argument-before-choosing-a-host). The remainder and quotient are the two child polynomials. Recurse on both until their coefficients are scalars. Reassembling by $`f_0+S_{j-1} f_1`$ proves that the resulting scalars are exactly the product-basis coefficients. The recurrence for $`S_i`$ uses only powers $`X^{2^h}`$ with $`0\le h\le i`$, so each long-division step uses $`O(j)`$ fixed-scalar multiplications and additions. A whole level costs $`O(nj)`$ field operations. Summing over levels and charging $`O(b^2)`$ sites and wires per operation gives $`O(nb^4)`$. Since $`m/n\ge b`$ eventually for all three length choices in [the analysis](bases.md), this is within $`O(mb^3)`$. The general row-invariance argument covers the predicate for any generator. This wire estimate concerns the specified product or monomial basis.

**Parameter check on the proof.** [Theorem 3.3 in v1](https://arxiv.org/pdf/2512.19515v1#page=19) prints $`q\in(0,1)`$ together with $`8r_w\le q`$, impossible for a positive integer threshold $`r_w`$. Definition 3.2 uses the reciprocal density convention. The [same authors' later Theorem 3.5](https://arxiv.org/pdf/2611.23109v1#page=21) takes a positive integer spread parameter $Q$ with containment at most $`Q^{-|S|}`$. One can round a large spread down. The [direct layer argument here](bases.md#recovering-the-earlier-exponent-independently) also avoids relying on the inconsistent range. For (3), take the positive sample size $`h=r\lceil p/(m-n)\rceil`$, so $`q=p/h=\Theta(\sqrt n\log n)`$ and full rank has probability at least one half by the hyperplane union bound. On the zero law use [v1 Lemma 4.12](https://arxiv.org/pdf/2512.19515v1#page=26) with independence $n$, width parameter $`\sqrt n/(c_0\log p)`$ rounded down and $`R=O(\sqrt n)`$. This gives $`q/R=\Omega(\log n)`$, as needed. The stronger [simultaneous argument](rank.md#a-full-rank-version-of-the-gate-argument) uses neither v1 Theorem 3.3 nor (1).

**Limit of the formula.** Even perfect linear wiring cannot make the positive log of the right side of (1) reach order $`p^{1/3}`$. To see this, the base must exceed one. Since $`t\le r`$ and $`d\le p`$, this forces $`t=O(p^{2/3})`$. For $`t\ge2`$ the sums of all $`\lfloor t/2\rfloor`$-sets of columns must be distinct by dual distance. The binomial count gives $`r=\Omega(t\log p)`$ in this range. Write $`u=\sqrt t`$, $`M=(p/\log p)^{1/3}`$. For a fixed $C$ the positive log is at most a constant times

```math
 \frac{u}{\log p}\max\{0,\log(C M^3/u^3)\}
 =O\left(\frac{p^{1/3}}{(\log p)^{4/3}}\right).
```

Indeed $`x\log(1/x)`$ is bounded for $`0\lt x\le1`$. The case $`t=1`$ contributes at most a constant. This ceiling applies only to the expression in (1). The later lemma changes the dependence on independence and width.

## Later statements and earlier comparisons

* [Cavalar et al., *Derandomized Sunflowers and Radical Lower Bounds*, v1, 17 November 2026](https://arxiv.org/pdf/2611.23109v1#page=22) restates the framework and uses real rank in Definition 3.6 and Lemma 3.7. Even columns with entries zero or one can have different ranks over the two fields. The three pair sums of three standard basis vectors have determinant of magnitude two but binary rank two. The later real-rank result supplies no automatic binary instance.
* [Sheshadri v2, 16 December 2026, Theorem 4 and Section 1.3](https://arxiv.org/pdf/2608.07611v2#page=7) reports a square-root exponent for a family built around **one target**. On p. 8 the earlier full-rank rate is $`p^{2/5}/(\log p)^{13/5}`$, with [reference 19](https://arxiv.org/pdf/2608.07611v2#page=54) a working draft. I did not locate its primary text. In particular I cannot attribute a specific $N$ to it. The [reconstruction](bases.md#recovering-the-earlier-exponent-independently) obtains that rate from the public appendix. The downloaded [v1](https://arxiv.org/pdf/2608.07611v1) under the same identifier concerns quintic forms. It is not the working draft.
* [Sheshadri v2, Lemma 15, equation (27)](https://arxiv.org/pdf/2608.07611v2#page=25) takes a Toeplitz matrix with $`s_0^2`$ columns, $`s_0\log s_0`$ rows and positive samples of size $`2s_0`$, with $`s_0=2^j`$ for $`j\ge60`$. They span the target. Even if independent, the selected columns cannot span all rows. Computing a predicate on the matrix description together with the availability bits also does not give the price of a fixed binary linear network. [Xie, Definition 1 and Theorem 2](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=3) uses a prescribed right side with free or multiply labelled columns. The comparison with earlier [Xie selector work in this sprint](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/sources.md) concerns a different family.
* [Göös, Kamath, Robere and Sokolov, ITCS 2019, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=2) uses a monotone encoding of ternary parity constraints with value one for inconsistency. This asks whether the augmented vectors of the present equations span the vector with only the final bit set. [Cavalar, Göös, Riazanov, Sofronova and Sokolov, matching v2, Theorem 2](https://arxiv.org/pdf/2507.16105v2#page=2) treats odd factor, the all-ones target for vertex incidence vectors. Two disjoint edges on four vertices meet that target and have rank two, while the connected ambient incidence space has rank three. In general full rank is the AND of the $r$ coordinate target tests. A lower bound on one such test gives no reverse inequality by that identity.

### Cost of converting one target to full rank

[Zámečník et al., *Bolzano*, v2, Section 4.1](https://arxiv.org/pdf/2610.09769v2#page=4) reports an exact exponential separation for $`F=\bigvee_{i=1}^a(u_i\wedge v_i)`$, responding to the [v1 open problem](https://arxiv.org/pdf/2512.19515v1#page=9). Here is a check in the transposed convention. Use one target $`e_0`$ and vectors $`e_i,e_0-e_i`$ for each pair. A complete pair suffices, while without one the coefficient of every $`e_i`$ forces each chosen coefficient to zero.

For a full-rank representation, write $`U_i,V_i`$ for the spaces generated by the columns labelled by the two bits. Each pair spans the ambient space. For each of the $`2^a`$ maximal negatives choosing exactly one label per pair take a nonzero functional annihilating the chosen spaces. These functionals are independent. Split a relation by the first choice. The two partial sums belong to the two annihilators, which meet only at zero, hence both vanish. Recurse on the remaining choices. Thus the ambient dimension is at least $`2^a`$ and each pair uses at least that many columns. Equality uses one coordinate per maximal negative. Supply its unit once for each label missing on that negative, so a positive spans every coordinate and a negative misses at least one. This gives $`a2^a`$ labelled columns even allowing repeated labels, as in the reported result. The Boolean circuit for $F$ itself is small. This is a representation obstruction, with no generic circuit lower bound in the opposite direction.

## Attribution for the linear network

[Lin, Chung and Han](https://arxiv.org/pdf/1404.3458v2#page=2) supply the subspace polynomial method. The supervisor's [earlier wire count](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md#a-small-enough-network-for-the-hard-matrix) already applies it with a free row choice. The monomial conversion above also pays for that change in the standard input basis. [Chekuri, Vondrák and Zenklusen](https://arxiv.org/pdf/0909.4348v2#page=4) supply the negative correlation inequality, an upper bound on joint inclusions by the product of the marginals.

For the separate sampled construction, linear-wire good encoders and random sampling of their outputs have prior literature. I use [Drucker and Li, v1, Corollary 3.14](https://arxiv.org/pdf/2402.00378v1#page=16) for the numerical rate and distance. Their [correction on p. 5](https://arxiv.org/pdf/2402.00378v1#page=5) credits the [Gál, Hansen, Koucký, Pudlák and Viola journal article](https://doi.org/10.1109/TIT.2013.2270275) for prior rate boosting. In the [author PDF dated 21 February 2013, Lemma 23, pp. 19–20](https://www.khoury.northeastern.edu/home/viola/papers/ecc-ckt.pdf#page=19), each step already takes zero or a random output with equal probabilities, and several samples are added. In [rank.md](rank.md) I use one sample per terminal, combine independent maps in opposite directions and bound agreement with an arbitrary fixed shift. This lets two union bounds establish both distance requirements for a single wired map. I use the arXiv versions of the newer sunflower statements as preprints, with no assertion of peer review.

## Coverage

I used the scoped history and semantic searches for monotone full row rank, binary matroid bases, linear wire cost, span programs and derandomized sunflowers, checked published artifacts against git, and searched public primary texts. The local history vectors were stale. The academic index reports S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv metadata through 25 December, and selected OpenAlex updates on 26 December. Both the preprint and STOC identifiers for the first Cavalar paper resolve to the same S2AG record with three citing records and 66 references. I checked the [orthogonal-vectors citation](https://arxiv.org/pdf/2607.23799v1), the Bolzano report and the later sunflower paper. For the last of these the arXiv identifier alone misses the S2AG entry, which is instead linked by title and has 43 references. Sheshadri's S2AG references match the earlier unrelated v1. The local OpenAlex snapshot has two citing entries for the identifier. I checked both directions under the available identifiers including [Drucker–Li](https://doi.org/10.1007/978-3-031-49193-1_30), [Lin–Chung–Han](https://doi.org/10.1109/FOCS.2014.41), [swap rounding](https://doi.org/10.1109/FOCS.2010.60), the matching paper and the ITCS paper. Some lists were truncated or empty. These comparisons leave coverage and priority incomplete.

For version checks, the following are SHA-256 digests of the mathematical sources used for the quantitative conclusions.

| PDF | SHA-256 |
|---|---|
| [2512.19515v1](https://arxiv.org/pdf/2512.19515v1) | `38e3efe51c57cab958d784747314554a91ba20fe7b28cbf90838dac64491f240` |
| [2611.23109v1](https://arxiv.org/pdf/2611.23109v1) | `c017026c3e68420c0c4fbf3531191f3a94711a31c04af30c6ad566b234504972` |
| [2608.07611v2](https://arxiv.org/pdf/2608.07611v2) | `62cea946dbb731e32a72452f09ceb608855982ab0581ddb22f4a631ddbb7c8f8` |
| [2402.00378v1](https://arxiv.org/pdf/2402.00378v1) | `e1b38e87610f70746adee0cf86309a39e30778520208c491d3bc4021c342fe5b` |
| [0909.4348v2](https://arxiv.org/pdf/0909.4348v2) | `1d467d1e6464e6665c91f22c27a2f8eb9644bfb606bbe0300bf86a53c88aa669` |
| [1404.3458v2](https://arxiv.org/pdf/1404.3458v2) | `8aade67a885b8fb83eb7cc93e68650d5f6771a8d161042fa201ea5a6a8652617` |
