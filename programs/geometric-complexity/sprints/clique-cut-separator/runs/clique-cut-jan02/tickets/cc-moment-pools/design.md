# One list of actual samples for all hidden exclusions

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** A fixed short list of sets can reproduce the uniform first and second moments after **any** small hidden exclusion, and can accommodate small nonuniform changes as well. Each surviving list weight changes by a bounded factor relative to a common scale. This lets the [pool lift](moving.md) handle arbitrarily many old blocks without learning them.

## Claim

Let $`v\ge8`$, $`2\le l\le v/4`$, $`0\le h\le v/4`$. Consider samples of size $l$ from $v$ labels, with a hidden $h$-set $H$ forbidden. Write

```math
    \mu=lh/v,\qquad p=\binom{v-h}l/\binom vl,\qquad
    e=1/(64v^6).
```

The list consists of $l$-sets $T$ with reference weights $`w_T\gt0`$ summing to one, constructed before $H$ is known. For **every** $H$ and every requested vector of pair masses on its complement within $e$ entrywise of the uniform $l$-subset probabilities, one can use just the members disjoint from $H$, at weights in

```math
            [15/16,17/16]\cdot w_T/p,                                  \qquad (1)
```

to give exactly that vector. In particular any law on allowed $l$-sets whose density relative to uniform lies in $`[1-e,1+e]`$ can be served. It may be a nonnormalized positive measure in this density range. Pair entries force the mass and singleton readings by division of their total by $`\binom l2`$ and of row sums by $`l-1`$. For $`l=0,1`$ use all samples and reproduce such measures directly, with the uniform reference weights.

A deterministic list of size at most $`\sum_{i=0}^{\min(v,t+4)}\binom vi`$ works for any positive integer $t$ satisfying

```math
                   \mu^t/t!\le pe.                                    \qquad (2)
```

It is constructed in time polynomial in that size and $v$. Thus inverse-polynomial $`\mu`$ gives a polynomial list. Polylogarithmic $`\mu`$ gives a quasipolynomial list. There is also a nonuniform list of size $`\mathrm{poly}(v)\exp(O(\mu))`$. For comparison at least $`\exp(\mu)`$ entries are needed for any one fixed list of nonzero nonnegative columns with support size at least $l$, even if the pair readings inside each support may change arbitrarily while keeping that positive support. The size comparison concerns an input-independent list and arbitrary continuous weights. It permits changing the realizing law.

## Exact repair after filtering

Take a reference measure on the full slice. We need just this property, simultaneously for every $H$ and every set $A$ of at most four allowed labels. Divide the original weights of disjoint samples by $p$ without further normalization. The mass containing $A$ must differ from the uniform probability on the allowed slice by at most $e$.

Use pair-incidence vectors $`b_T`$ on the $`m=v-h`$ allowed labels. Write $`G_0`$ for the expectation of $`b_T b_T^\top`$ under the uniform allowed law. Let $G$ and $x$ be the corresponding sums of $`b_T b_T^\top`$ and $`b_T`$ with the divided weights. With $`p_j=(l)_j/(m)_j`$ for falling factorials and $`A_0`$ the edge by vertex incidence matrix,

```math
  G_0=(p_2-2p_3+p_4)I+(p_3-p_4)A_0 A_0^\top+p_4\mathbf1\mathbf1^\top .
```

Check equal pairs, pairs sharing a label, and disjoint pairs. The last two terms are positive semidefinite and

```math
       p_2-2p_3+p_4=\frac{(l)_2(m-l)_2}{(m)_4}\ge v^{-4}.
```

This is also the probability of including two specified labels and excluding two others. The entrywise perturbation from $`G_0`$ to $G$ is at most $e$. Its absolute quadratic form on any vector $u$ is bounded by $`e\|u\|_1^2\le v^2e\|u\|_2^2`$. Thus $G$ has least eigenvalue at least $`1/(2v^4)`$.

Given the target $y$, put $`a=G^{-1}(y-x)`$. The difference has Euclidean norm at most $`2ve`$, so $`\|a\|_2\le4v^5e`$. Use the weights

```math
              (w_T/p)(1+b_T^\top a)\quad(T\cap H=\varnothing).
```

Since $`\|b_T\|_2\le v`$, these satisfy (1) and their exact sum of pair vectors is $`x+Ga=y`$. The correction need not be computed in a list generator. In the application it proves existence of weights in **one** joint linear lift.

## Deterministic lists

Use a weighted design matching uniform containment probabilities through degree $`t+4`$. To see the required property let $`J=|T\cap H|`$. The two truncations of $`\sum_{i\ge0}(-1)^i\binom Ji`$ at $`t-1,t`$ bracket the indicator of $`J=0`$. For $`J\gt0`$ the partial sum through $a$ is $`(-1)^a\binom{J-1}a`$, with impossible binomials zero. Multiply by the indicator for $`A\subseteq T`$. Expectations of both truncations agree in the design and full uniform law. Their distance is at most the uniform

```math
          \mathbb E\binom Jt=\binom ht\frac{(l)_t}{(v)_t}
                      \le\mu^t/t! ,
```

taking zero if $`t\gt\min(h,l)`$. Thus the two filtered measurements differ by at most $`pe`$ before division by $p$. The full uniform law conditioned on disjointness is uniform on the allowed slice. This proves the claim even if some surviving containment patterns are biased in the uncorrected design.

Construct the weighted design by [successive compression](../cc-rational-ordered/pools.md#producing-the-list) at `a6184c8e1a8934e23d83df33e5a0959fbb7a9790`. For clarity let $M$ count all containment rows through the stated degree, including the constant. Start at the empty set. From size $j$ adjoin a uniformly chosen unused label to each listed set. The probability of containing $A$ changes by $`\sum_{i\in A}(p_{A\setminus\{i\}}-p_A)/(v-j)`$, so the retained moments remain correct. Among more than $M$ columns use a nonzero integral dependence on at most $`M+1`$ by elimination and clearing minors. Subtract it at the largest nonnegative step keeping all weights nonnegative, dropping zeros. The constant row forces both signs. The common denominator grows by at most $v$ at each expansion and a factor of at most $`M!`$ per deletion by minor expansion. There are at most $`v^2 M`$ deletions. Deterministic tie rules and rational elimination by minors give polynomial bit and time bounds in $`v,M`$. If the degree reaches $l$ one can list all samples instead.

We have $`p=\prod_{i=0}^{l-1}(1-h/(v-i))\ge \exp(-4\mu)`$ by $`\log(1-x)\ge-2x`$ on $`[0,1/2]`$. Hence $`t=O(1+\mu+\log v)`$ suffices by the factorial bound $`t!\ge(t/\exp(1))^t`$. For $`\mu\le v^{-\delta}`$ with fixed $`\delta\gt0`$, a sufficiently large constant $t$ suffices. The list generator can choose the least sufficient $t$ in (2) by exact rational comparisons, stopping at $l$ for the full list.

## A size threshold for a fixed list

For the nonuniform upper bound sample independently from the full uniform law, retaining repetitions. For each $`H,A`$ the observed frequency of the event $`T\cap H=\varnothing`$, $`A\subseteq T`$ has deviation greater than $`pe`$ with probability at most $`2\exp(-2L p^2e^2)`$ for $L$ samples by [Hoeffding, Theorem 1](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf#page=4), applied also to the complementary indicator. There are at most $`2^v(v+1)^4`$ events. Thus $`L=O((v+1)p^{-2}e^{-2})`$ works by a union bound. Use one successful realization, combining duplicates in the reference weights. This pays polynomially many bits per entry when $`\mu=O(\log v)`$, with **no** asserted deterministic discovery of the short list in this regime.

Conversely each nonzero support on at least $l$ labels avoids at most a $p$ fraction of the $h$-sets, and $`p\le\exp(-\mu)`$. An exact positive representation of every uniform complement requires at least one usable support for each $H$, since the omitted singleton readings are zero. This proves the lower bound. Even arbitrary input-dependent **contents** with fixed positive support and arbitrary real weights have this constraint. It does not price a lift whose same slot can drop labels at will, or a generator seeing the actual input. In particular the deterministic upper and the lower agree on the quasipolynomial regime for a fixed list, and the nonuniform bounds agree on the polynomial regime.

## Verification and sources

[Design.lean](Design.lean) checks the three Gram coefficients, the positive outer term, finite perturbation bound, scalar correction estimate after Cauchy, exact finite correction sum and floor transfer. Use [the pinned command](probe.md#checks-and-comparison) with `Design.lean`. All six axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The spectral, generation, sampling and coverage arguments are hand proofs.

Run `python3 -B design.py` here. [The check](design.py) trades on five pairs of labels to give a strength-four design on five-sets of fourteen labels. For each of two hidden triples it keeps 460 of the 462 possible samples. The uncorrected pair error reaches one in counting units. The exact Gram correction restores every pair with relative factors between $`1773/1826`$ and $`171/166`$ in the uniform case. Twelve further tilted corrections support the [moving-set control](moving.md). These small direct tests exercise the correction outside the conservative sufficient bound (2). The script also checks constant sufficient strengths at three larger sizes.

The positive cubature principle is classical. Compare [Bayer and Teichmann, Theorem 2](https://arxiv.org/pdf/math/0502473#page=5) and [the publication](https://doi.org/10.1090/S0002-9939-06-08249-9). Relative weight control for least-squares quadrature is discussed by [Bělík, Narayan and Turnage, Section 2.5](https://arxiv.org/pdf/2609.09506#page=9), [preprint of 8 September 2026](https://arxiv.org/abs/2609.09506). I checked those primary passages and [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). The additional point here is simultaneous deterministic filtering on a slice and exact tolerances for moving exclusions. In [the earlier ordered completion](../cc-rational-ordered/pools.md) the hidden set is **selected**, and one preserves pool weights while adjusting subsequent choices. Here the excluded labels can be entirely absent and the output entries are the final samples themselves.

I searched the shared index for filtered designs and exclusions, and the offline academic graph for inclusion matrices, avoiding designs and cubature with deletions. Under `arxiv:math/0502473` and the publication DOI the graph returned some citing records but no S2AG references. It led to `arxiv:2609.09506`, with partial references and one citing record. I did not identify a separate journal version for that preprint. The 1963 DOI lacked a resolved S2AG record. See [snapshot dates and limits](probe.md#checks-and-comparison). No exhaustive priority search or independent review is claimed.
