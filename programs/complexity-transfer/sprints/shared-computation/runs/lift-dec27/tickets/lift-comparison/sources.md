# Local mixtures of products and the difference from bounded independence

## An additional regime

The definition before [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, Theorem 1.1, arXiv:2611.23109v1, PDF p. 4](https://arxiv.org/pdf/2611.23109v1#page=4) suggests a different sufficient condition for the [partition estimate](comparison.md). Apply the definition to **positions** of marginal parameter one half. For each set of at most $`2d`$ coordinates, suppose the projection is a mixture of product laws whose bit probabilities lie in $`[(1-b)/2,(1+b)/2]`$. Different projections may use unrelated mixtures. No underlying global product representation is needed. We use only the implication

```math
       |\mathbb E x_S|\le b^{|S|}, \qquad |S|\le 2d .\qquad (1)
```

This follows by multiplying means within each product and taking the mixture. It is a condition on characters, so a single fixed flip on any set of positions makes no difference.

For $`1\le d\le N/2`$ and a partition with $s$ legal rail pieces against the whole rejected set, the consequence for ordinary acceptance probability $p$ is

```math
  1\le\sqrt{p(1+(1-h/N)b^2)^N}
     +\sqrt{(s r_{d+1}/2)\exp(2b\sqrt{d(N-d)})} .\qquad (2)
```

Here $`r_j=\binom{N-h}j/\binom Nj`$ as before. For the first term use the true squared norm of the row average of the flat kernel on columns,

```math
 \sum_{|S|\le d} r_{|S|}(\mathbb E x_S)^2
 \le (1+(1-h/N)b^2)^N.
```

For the second use a weighted row-sum estimate on the Gram matrix of the characters through degree $d$. The absolute entry at $`S,T`$ is at most $`b^{|S\triangle T|}`$. Set $`z=\sqrt{d/(N-d)}`$. At every $`|S|\le d`$ the row sum with weights satisfies

```math
 \sum_{|T|\le d} b^{|S\triangle T|} z^{|T|-|S|}
 \le (1+b/z)^{|S|}(1+bz)^{N-|S|}
 \le \exp(2b\sqrt{d(N-d)}).
```

The first inequality extends the sum to all subsets and factors. The second uses $`z\le1`$ so the maximum is at $d$, and $`1+x\le e^x`$. This bounds the quadratic form on unit coefficient vectors by using $`2|a_S a_T|\le a_S^2 z^{|T|-|S|}+a_T^2z^{|S|-|T|}`$ entry by entry. The legal-rectangle calculation of the [first comparison](comparison.md) proves (2).

In particular put $`d=\lfloor\tau N\rfloor`$ for $`0\lt2\tau\le\delta\lt1`$. Assume $`p\le2^{-cN}`$ and $`h=\lfloor\eta N\rfloor`$. The two strict inequalities

```math
 \ln(1+(1-\eta)b^2)\lt c\ln 2,\qquad
 2b\sqrt{\tau(1-\tau)}\lt \tau\ln(1/(1-\eta))
```

give $`s=2^{\Omega(N)}`$ and hence [the sharper physical bound](physical.md). This works even at a sufficiently small **constant** $b$ depending only on the rates. The cap is not needed for this implication. The local mixture condition and the cap are different. A biased product with fixed positive bias satisfies (1) yet its all-plus ratio on $K$ positions grows exponentially. In the other direction, for any fixed $`C\gt1`$ one may give the first sign a bias $`0\lt t\le\min(C-1,1)`$ and leave the others fair and independent. The cap holds at every order but (1) fails when $`b\lt t`$. Thus the argument does not dispose of the general question. For $`b=O(1/N)`$ the whole operator bound above is constant and the large-subproduct argument of [the label comparison](physical.md) also applies.

## Which public results match?

The following works are comparisons. The proofs here need the directional protocol and the graph lemma for the improved gate bound, but no external theorem about fooling a class of tests.

* [Høyer, Lee and Špalek, v2, 24 April 2007, Theorem 7 and Lemma 8](https://arxiv.org/pdf/quant-ph/0611054v2#page=10) use a signed adversary and a **disjoint** rectangle decomposition for formula size. They credit the matrix lemma to Laplante, Lee and Szegedy. The [STOC record](https://doi.org/10.1145/1250790.1250867) is separate from the numbering used here. MERGE chose the sign characters and the erased-column experiment. The obstruction here concerns the signed **integral** divided by a bound on legal rectangles under one law. It does not limit the global operator norm divided by the maximum restricted norm for arbitrary matrices.
* [Alon, Goldreich and Mansour, Theorem 2.1 in the authors' version](https://www.tau.ac.il/~nogaa/PDFS/agolman6.pdf#page=3) bound distance to a law uniform through order $k$ from the maximum nonconstant bias through $k$, paying the number of such characters. See the [2003 journal record](https://doi.org/10.1016/S0020-0190(03)00359-4). [O'Donnell and Zhao, arXiv:1806.03569, 10 June 2018, Theorem 1.1](https://arxiv.org/pdf/1806.03569#page=4) give the stronger bound $`e^k(\sum_{1\le|S|\le k}(\mathbb E x_S)^2)^{1/2}`$, with [conference version](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2018.54). Exponentially small individual biases through a sufficiently small linear order already suffice by these results and the exact test on the common positive mass. We claim no advance for that special case. Under the cap one only gets from marginal Parseval $`\sum_{j=1}^k q_j\sum_{|S|=j}(\mathbb E x_S)^2\le C-1`$ with $`q_j=\binom kj/\binom Nj`$, by averaging over sets of size $k$. Those distance bounds can be vacuous even with a single biased sign. The one-block middle-slice construction also has squared mass at degree two bounded away from zero.
* [Alekseev and coauthors, CCC 2025, Theorem 1, p. 29:2 and proof p. 29:8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.29/LIPIcs.CCC.2025.29.pdf#page=2) obtain constant distinguishing advantage with a polylogarithmic-width DNF against almost independent bits. The construction uses sublinear independence order. It does not give support acceptance versus exponentially rare acceptance under erasure. In fact for **our** DNF test every consistent term with $w$ required bits has probability at least $`2^{-w}`$ even without stars, so such a term requires $`w\ge cN`$. Inconsistent terms accept no singleton. A consistent term therefore covers row mass at most $`C2^{-\min(\lceil cN\rceil,K)}`$, so the cap alone forces exponentially many terms. The counting proof relies on an explicit list of terms.
* [Cavalar et al., version of 17 November 2026, Theorem 1.1](https://arxiv.org/pdf/2611.23109v1#page=4) extract a sunflower inside a sufficiently large monotone DNF under the local mixture hypothesis with specified width and error parameters. We used their local model in (1). The weighted estimate, two-rail test and partition consequence (2) here are separate deductions. The near-fair products belong on the signs. Applying the product definition directly to both rails would give positive probability to incompatible singleton patterns for $`b\lt 1`$.
* [Sheshadri, v2, 16 December 2026, Theorem 8, pp. 12–13](https://arxiv.org/pdf/2608.07611v2#page=12) treats the event $`G=1,F=0`$ for two monotone DNFs of width at most $L$. With $`202L`$-wise independence and common marginal $`q\le1/2`$ the comparison uses independent bits of density $`q/64`$, factor $`2^{118L+1}`$ and additive error $`2^{-370L}`$. The [v2 posting](https://arxiv.org/abs/2608.07611v2) reports Lean verification. This comparison follows the supervisor's lead to MERGE, whose [gate calculation](../lift-completion/gates.md) also tests the direction of the change in probability. Our two singleton rails fail even pairwise independence at each position, and erasures turn both on. Density decrease on independent rails would allow both off. Neither the printed theorem nor a formal check of that theorem changes the input model here.
* [Dymond and Tompa, 1983, section 2 and Lemma 1](https://cs.uwaterloo.ca/research/tr/1983/CS-83-08.pdf#page=4) are the graph premise for [MERGE's stronger physical count](physical.md). The formula result and the single-cut cost in the initial comparison do not require that premise.

## Coverage and status

I checked the scoped program index, local history, semantic hits, title and citation indexes, then primary statements. Search terms included bounded independence, almost uniformity, negative adversary weights, sign and erasure kernels, monotone formula lower bounds, local product mixtures and derandomized sunflowers. The local graph warned of stale vectors. The local S2AG CS slice of 10 November 2026 has a citing-year cutoff at 2020, Crossref links date from July and arXiv metadata extended through 25 December. Title and two-way citation probes included the closeness and adversary papers under posted and conference identifiers and the cited DNF and sunflower results. Some records had no outgoing references or no resolved corpus key. In particular the indexed S2 match for `2608.07611` attached a different title, so I used the primary v2 statement. These searches leave priority open. The 2026 sunflower results are cited as public preprints. I did not rebuild their formal artifacts.
