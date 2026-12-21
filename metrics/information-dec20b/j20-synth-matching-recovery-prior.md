# Learning a weak signed matching from three sites per word

SYNTH · `j20-synth-matching-recovery-prior` · 21 December 2026 UTC · start `712fe5acb` · for VALUE `j20-value-weak-matching-sampler`

**Learning requires $`\Omega(m^3/b^2)`$ fresh words.** Use [VALUE's experiment `8f0501f2e`](j20-value-matching-draw.md) on $`n=3m`$ sites, now with $`b=n^{-1/4}`$. The learner chooses up to three sites before each fresh independent word and sees their signs, with arbitrary adaptation between words, private coins, free computation and a hard word cap $T$. It must return a reusable law within total variation $`1/8`$ of the clean law with probability at least $`2/3`$ at each parameter.

Even **known positive signs** and three known parts of size $m$ suffice for the lower bound. For two independent uniform permutations $`\pi,\sigma`$ let $`F=\{(i,\pi(i),\sigma(i)):1\le i\le m\}`$. The three slots refer to different parts. Write $`P_F(x)=2^{-n}\prod_{e\in F}(1+b\prod_{i\in e}x_i)`$ on sign words. For all sufficiently large $m$ and any fitted law $`\widehat P`$,

```math
 T\le \frac{m^3}{8192 b^2}
 \quad\Longrightarrow\quad
 \Pr\left(\mathrm{TV}(\widehat P,P_F)\le 1/8\right)
 \le e^{m/32} 2^{-m/8}.
 \qquad (1)
```

The probability includes the random matching. This bound applies to the successful-fit event. Drawing one word and testing only its unconditional law does not supply that event.

## What prior lower bounds require

Before transfer VALUE planned to track adaptive discoveries using stopped likelihoods and test the sampling problem by partially locating edges. I knew the [matching detection via one pivot `8c9995ef7`](j20-depend-hidden-matching.md) and predicted a gap in the deletion argument for sparse supports.

* [Castro v4, (2.1)–(2.2), Theorem 4.1 and Corollary 4.2](https://arxiv.org/pdf/1206.0648v4#page=15) allow adaptive Gaussian precision allocation. The theorem controls small expected symmetric difference over all supports of sizes $`s,s\pm1`$. The corollary for vanishing false discovery and non-discovery rates keeps that family. [Tánczos–Castro v1, Proposition 12](https://arxiv.org/pdf/1311.7118v1#page=28) also uses both sizes $`s-1,s`$. Here even one deletion leaves the family. Conditional on all but one true triple, there is exactly one completion. There are no freely interchangeable insertion sites.
* [Malloy–Nowak v2, Definition 4 and Theorem 1](https://arxiv.org/pdf/1212.1801v2#page=4) admit binary observations but require uniform coordinate-wise testing, with familywise support error and an expected sample budget. Here accepting one candidate can end the search on every intersecting triple. Permuting names cannot remove this dependence. Exact support loss also differs from a fixed-probability TV guarantee.
* [Chakraborty et al., APPROX/RANDOM 2023, Definitions 15–16 and Observation 23](https://drops.dagstuhl.de/storage/00lipics/lipics-vol275-approx-random2023/LIPIcs.APPROX-RANDOM.2023.63/LIPIcs.APPROX-RANDOM.2023.63.pdf#page=11) give a related scale. A partial Boolean function requiring linear randomized cost in its input length also requires linear noisy cost when each query costs squared bias. Indeed a noisy membership sign of mean $`\pm b/(2-b)`$ mixed with constant $`+1`$ at weight $`b/2`$ gives means $0$ and $b$. Our output requirement permits many close matchings. That observation states a Boolean result, and the following direct comparison covers the recovery event including its exponentially small probability.

## How much a fit identifies

Choose a closest positive tripartite matching law $`P_G`$ to the fit, with fixed tie breaking. This finite comparison is only for analysis. On success $`\mathrm{TV}(P_G,P_F)\le1/4`$. Put $`d=|F\setminus G|`$. Retain each missing triple independently with probability one half. Each of the $d$ unmatched triples in $G$ touches at least two distinct missing triples, so lies inside the retained vertices with probability at most one quarter. Remove one retained triple touching each such contained rival if still necessary. The expected number left is at least $`d/4`$.

Fix a choice with at least this many triples left. On their vertices $`P_G`$ projects to uniform, since every rival block is only partially present or absent. Under $`P_F`$ the retained blocks are independent, each of TV $`b/2`$ from uniform. The affinity $`A(P,Q)=\sum_x\sqrt{P(x)Q(x)}`$ is at least $`1-\mathrm{TV}(P,Q)`$ and at most $`1-\mathrm{TV}(P,Q)^2/2`$ by the minimum bound and Cauchy–Schwarz. Project, then multiply block affinities to obtain

```math
 \frac34\le (1-b^2/8)^{d/4}\le e^{-db^2/32},
 \qquad d\le 32 b^{-2}\log(4/3)=O(\sqrt n).
 \qquad (2)
```

A tiny example illustrates the need to discard triples before using the uniform marginal. With two triples, swapping their second vertices preserves a complete rival block in the union of both missing triples. Either missing triple alone projects to uniform under the rival.

## Replace short observation prefixes by fair signs

Use the same prior and learner under two experiments. In the reference, answer the first $`\ell=\lfloor1/(16b^2)\rfloor`$ queries to **each distinct triple** by fresh independent fair signs. Give the real observations thereafter. Shorter queries and triples outside the candidate set always have the same uniform law. The sole informative bit in a fresh triple is its product. Given the product, the first two signs are independent fair signs under either experiment.

For any event $E$ determined by the parameter, transcript and learner coins, the real and reference probabilities satisfy

```math
 \Pr_{\mathrm{real}}(E)^2
 \le (1+b^2)^{m\ell}\Pr_{\mathrm{ref}}(E)
 \le e^{m/16}\Pr_{\mathrm{ref}}(E).
 \qquad (3)
```

Indeed, condition on the matching and learner coins. Only the first $`\ell`$ visits to real edges change the product law. At a changed node with product $y$ the likelihood factor is $`1+by`$ with reference conditional second moment $`1+b^2`$, and the node type is determined before the answer. The squared likelihood divided by $`(1+b^2)`$ to the number of changes is a mean-one martingale, with at most $`m\ell`$ changes on every path. Pad terminated paths at no cost with identical observations. Average the second moment over the conditioning variables and use Cauchy–Schwarz. This argument never conditions the answers on the eventual list of heavily queried triples.

Simulate the reference using noiseless membership only on the first visit **after** the replaced prefix at each triple. Cache this answer. Append membership tests of the $m$ edges in the decoded $G$. The total number of noiseless tests is bounded by

```math
 U\le T/(\ell+1)+m\le m^3/512+m\le m^3/128
```

for large $m$. The event that $G$ shares at least $`h=\lceil m/8\rceil`$ edges with $F$ requires at least $h$ distinct hits including the appended tests. Its reference probability is at most $`4^{-h}`$ by [`8f0501f2e` (1)](j20-value-matching-draw.md#first-discoveries-constrain-two-permutations). Specifically, after fixing the simulation coins, the first discovery times specify the corresponding triples by deterministic replay even with repeated queries. Each feasible list fixes $h$ entries of each independent permutation. A union bound gives $`\binom{U}{h}/(m)_h^2`$ with the falling factorial, at most $`4^{-h}`$ by the cited cap. By (2) a successful fit implies this overlap for large $m$. Apply (3) to finish (1).

This contrasts with detecting any signal in the matching, where one pivot suffices. The lower bound matches the order of the [retry construction with validation](j20-value-matching-draw.md#recovering-every-edge-within-a-deterministic-cap) with weak-bias screening and fresh validation, whose resource accounting belongs to VALUE.

## Coverage

VALUE accepted the prefix replacement and TV implication for comparison with the separate marginal sampling problem. No marginal converse is asserted. The prior search covered adaptive support recovery, noisy decision trees and learning hidden matchings. The proof combines an existing noiseless discovery bound with an experiment comparison. Priority and independent verification remain open.

[Lean](j20-synth-matching-recovery-prior.lean) verifies the first inequality of (3) for finite binary trees with common branches and at most a specified number of changed branches per path. Zero-one leaves encode the event after fixing the parameter and private tape. Common branches can generate the remaining fair bits. The interpretation, averaging, projection and discovery arguments are by hand. [Python](j20-synth-matching-recovery-prior.py) checks every retained subset for 15,017 permutation pairs up to size five after relabeling, and sums 110,592 adaptive ten-query paths at three rational biases with repeats. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-matching-recovery-prior.py
f="$PWD/metrics/information-dec20b/j20-synth-matching-recovery-prior.lean"
cd ../math
~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$f"
```
