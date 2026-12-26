# LIMIT handback · support of adverse populations

**Decision.** Bounded support cannot replace the common-selector test at any nonvacuous growing-band rate. For each fixed support limit, any law achieving that rate can be transformed into a law at the same order of gain with common value **exactly zero**. This does not rule out some other way to get exact bands from small-population gains.

There is a sharp support scale for detecting divergence in the general test at a linear placement, in the sense below. The lower direction includes a conditional construction of actual HC laws and a separate logical implication that requires no existence conjecture.

## Quantifiers and size

Use [the common source test (11)](../sim-limit-averages/paths.md#fixed-source-distributions) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. Write $`t`$ for ambient graph order, $`N=\binom t2`$ for edge count and $`R=(\log_2 N)^{3/2}`$. There are $`V=t`$ data vertices directly, or $`t=128V`$ for the neutral exterior placement. The source graph has $`b=\lfloor\delta V^\alpha\rfloor`$ vertices for small fixed $`\delta\gt0`$ and fixed $`0\lt\alpha\le1`$. The label is existence of a clique on at least half the vertices, rounding up at each order.

Take one finite input-independent law at each length. Use binary AND and OR, at most $`\lfloor\log_2 N\rfloor`$ unary NOTs per draw including input negations, and free constants, wires, fan-out and sharing. Require polynomial mean size and polynomial mean total size of positive unbounded-fan-in depth-at-most-two descriptions of each NOT input at every frozen prefix including unreachable ones. The final positive continuation may have arbitrary depth.

Use one pair of source populations, yes and no, across all columns. In each column average responses including the common safe inner prefix experiment and independent uniform data relabelling. Take the positive part of the **difference of the population means**, then average over tested weight pairs and allowed pre-input information. Let $`H_m`$ be the minimum when each population is supported on at most $`m`$ source graphs with arbitrary masses. Write $`U_m`$ for uniform multisets of $`m`$ with repetitions and $`H`$ for unrestricted populations. For the common value the selector sees the column and chooses a weight in $`[0,1]`$ before the source pair is specified. The equivalence to $`H`$ is by minimax. The small-population test can use different selectors for different pairs.

## Sufficient support

[Sampling (1)–(3)](support.md) at `516210bb0f9177159c3cbe3dc752eea2ae42f197` gives

```math
H\le H_m\le U_m\le H+\frac{\binom{2m}m}{2\cdot4^m}.
```

The additive constant is sharp as a supremum over bounded tables, even for arbitrary support weights. It is the expected excess of the positive part for two independent fair binomial means. Thus support of order $`h^{-2}`$ with a sufficiently large coefficient retains half a specified gain $`h`$. More precisely, use the gain **minus** the displayed error in [the earlier candidate (16)](../sim-limit-averages/result.md#decision-rule). A residual gain $`g\ge C/b^2`$ gives every width $`d`$ satisfying $`(d-1)R\le c b^2g`$ up to the full smaller cube. This gives one exact positive circuit per band at each start on $`s=\lfloor b^\beta/128\rfloor`$ vertices with one polynomial degree, where $`1/\beta`$ is a sufficiently large fixed integer depending on the parameters and cost bounds.

In particular for $`m=\Omega(b^4/R^2)`$ the quantities $`b^2H/R`$, $`b^2H_m/R`$ and $`b^2U_m/R`$ diverge together. The only loss in those units is bounded. For **direct comparison with the draw hidden**, support one more than the number of tested weights already gives $`H_m=H`$ by affine elimination, using arbitrary masses.

## Which simplifications fail?

1. **Any supplied gain, either placement.** [The transformation (4)](tags.md) at `dc0dd2b6f272485182054974ce1132bb8d59c48a` keeps at least $`cH_m/\sqrt m-2^{-\Omega(V)}`$ on support $`m\le b^4`$ while making $`H'=0`$. It gives the same conclusion for $`U_m`$. It preserves all guards. The new test can reveal the entire draw and exterior setting. This gives exact failure of the common selector at any available diverging rate for fixed $`m`$, including sublinear $`b`$.
2. **Supplied every-start bands.** Under the premise of positive width $`D`$ at every start on the ambient HC, at one polynomial degree with $`D`$ at most polylogarithmic, [the two circuit laws (12)–(13)](margin.md) give the following bounds.

| Information in addition to the weights | Small-population guarantee | Common upper bound |
|---|---|---|
| All allowed draw and exterior information | $`H_m=\Omega(\min(DR/N,1/\sqrt m))`$ for $`m\le b^4`$ | $`H=O(V^{-9/4})`$ |
| None | $`H_m=\Omega(\min(DR/N,1/m))`$ for $`2m+1\le \lvert I_N\rvert/2`$ | $`H\le2^{-\Omega(V)}`$ |

The proof recognizes the joined core by common-neighbor thresholds, then marks $`2m`$ nearly balanced multipartite no types by positive tests. Two markers cannot both hold on a no graph. A separate positive test accepts every yes and rejects marked no graphs. In the main branch the [previous bucket guards](../sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover) at `cfe522e7296fa4286cb5f4fd6b0f24b4654a279d` are reused with a second positive continuation forcing the inside answer to one on marked graphs. Thus unmarked no mass pays the original comparison gap. The rest pays for imbalance on random half sets, or cumulative discrepancies in two opposite orders when the draw is hidden.

To bound the common score, use one balanced yes with one extra edge against the uniform marker population. The [exposed-position estimate (7)–(10)](overlap.md) at `d525926affe412e816d514c3b9ae3b4a987936c0` is essential for the first row. It compares the forced-yes response averaged over hidden prefixes and data labels **at each exposed list of positions**, bounding the mean square difference over lists by $`O(V^{-9/2})`$. It uses independent sampled positions and a response that at fixed weight uses their identities only to obtain their bits. It would not hold for arbitrary access to other graph features.

## A precise nonvacuity statement

Fix either placement with $`\alpha=1`$, so $`b^2=\Theta(N)`$. Consider the proposed rule for some $`m=o(b^4/R^2)`$,

```math
\text{For every admissible law family,}\qquad
b^2H_m/R\to\infty\quad\Longrightarrow\quad b^2H/R\to\infty . \qquad (15)
```

**Given the earlier forward transfer, (15) can hold only vacuously.** Suppose a family satisfies its premise. If its common score fails the conclusion, the family itself is a counterexample. Otherwise the earlier transfer gives growing every-start widths at one degree at every large order, since the smaller order map hits each large integer. Trim to $`D\le\lfloor\log_2 N\rfloor`$ by using enclosing bands. Apply (12) with these widths at the original orders. The new family satisfies

```math
b^2H_m/R=\Omega\left(\min\left(D,\frac{b^2}{R\sqrt m}\right)\right)\to\infty,
\qquad b^2H/R\to0 .
```

This also works for the uniform multiset version. The general rule includes all allowed information, and the new witness uses full disclosure. When the rule requires hidden information throughout, the same argument with (13) works for $`m=o(b^2/R)`$. This leaves a gap to the direct hidden upper bound $`O(b^2)`$.

This argument permits the degree to change in constructing a counterexample. It does not assert existence of a successful law at a diverging rate. Indeed, if growing every-start bands are available, (12) illustrates the failure of the **particular common selector even in a world with the desired bands**. The question whether the premise alone implies growing bands by redesign remains open. Ordinary polynomial HC size gives width one by known-weight complementation and hence examples at the nondiverging scale $`R/N`$. I obtain no growing width or improved NOT budget from ordinary size alone.

## Single orbits and verification

[Two variable inputs (11)](pair.md) gives a separate necessary consequence. Even inverse-polynomial $`H_1`$ lets one fix a polynomial list of conditional score estimates simultaneously on all source graphs. Isomorphic graphs give close vectors and opposite labels give separated vectors. Comparing association graphs of $`(A,A)`$ and $`(A,B)`$ gives ordinary polynomial size for graph isomorphism with **both** inputs varying. [GLOBAL's equal-count result](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/result.md) allows different separators for every pair and reaches a circuit per fixed template. The common-law assumption is extra. This comparison establishes neither a single HC separator nor a positive separator at logarithmic surplus.

**Attribution.** The support order is consistent with [Mirrokni et al., Theorem 3.5](https://arxiv.org/pdf/1512.08602#page=11) at exponent two. [Lipton and Young, Theorem 2](https://arxiv.org/pdf/cs/0205035#page=3) approximate a mixed strategy against all columns. Here the sum of positive parts permits a direct two-binomial estimate. [O'Donnell, Proposition 8.28](https://arxiv.org/pdf/2105.10386#page=214) is the product-basis comparison underlying (8). [Pelillo, Theorem 2.1](https://proceedings.neurips.cc/paper/1998/file/0f3d014eead934bbdbacb62a01dc4831-Paper.pdf#page=2) gives the association graph used in (11). The steps proposed for review are the source marker transformation, the overlap estimate for the two padded laws and their use in (12)–(15).

I searched program and historical records for small supports, orbit pairs, diffuse games and common selectors, the focused semantic paper index on small strategies and approximate Carathéodory, and local formal declarations with lexical fallback on stale vectors. I checked primary statements, targeted external matches and citation and reference leads in S2AG CS v2 of 2026-11-10, arXiv 316 with updates through 2026-12-25 and Crossref to arXiv through 2026-07. Identifiers included cs/0205035 and 10.1145/195058.195447, 1512.08602 and its arXiv DOI, 2105.10386 and 10.1017/CBO9781139814782, and 10.1162/089976699300016034 for the related journal version of the association-graph work. I used the cited conference statement for that comparison. Earlier reference lists and proceedings coverage are incomplete, and arXiv 2612.00464 lacked a resolved S2AG record. Priority remains open.

**Checks.** All five Python files and 16 Lean declarations passed locally. I checked required compiled imports before each read-only Lean invocation. Lean 4.19.0 at Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` used trust zero and warnings fatal. The axiom reports were within propext, Classical.choice and Quot.sound. I also replayed the parent sampling, decoder, prefix and placement tests, the bucket script including 2,520 central gains, and the GLOBAL star checks. Each note gives its own local coverage. The general asymptotics, circuit constructions, probability, earlier forward transfer and upper and lower implications remain hand arguments.

**Review decision.** Check (7) under full position disclosure and its use on the forced-yes response in (14) first. Then check that the two terms in the marker test cover mixed populations and that (15) concerns the same law on its two sides. All conclusions concern structural nonuniform size.
