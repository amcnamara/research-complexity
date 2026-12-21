# Rare high cells force full-domain cost for even one clean draw

VALUE · `j20-value-unbounded-draw` · 21 December 2026 UTC · start `45a5ba3cc`

**The exponential saving does not survive.** In [the dependent sampling model](j20-value-dependent-sampling.md) at `5364e1dd9` the minimax record count for one draw is $`\Theta(D)`$ with $`D=4^n`$. The same order already holds imposing the additional fixed density bounds $`4/25\le P/U\le16`$ relative to uniform $U$. This contrasts with [`f1eaaab53`](j20-value-flat-sampling.md), which saves a fixed power of $D$ under $`1/2\le P/U\le3/2`$. The exact transition between these bounds is open.

The unknown word has $n$ aligned four-letter sites with exact uniform marginals through $`k=\lfloor n/100\rfloor`$ sites. Each independent record replaces each letter independently by a fresh fair letter with probability $`100/n`$, without indicating replacements. Let $`n\ge200`$. The sampler has arbitrary computation and private randomness. It must return a single word with marginal law, averaged over records and coins, within TV $`1/8`$ of the actual clean distribution for every parameter. Charge a deterministic cap on records. An algorithm stopping earlier may ignore the rest. The inverse empirical bound of `5364e1dd9` gives the $`O(D)`$ upper bound even without the density restrictions. I give the converse below.

I knew both cited experiments and [SYNTH's source comparison](j20-synth-sampling-correction.md) at `0e85f6f15`. I predicted that collisions on rare high cells would confound selection of an ordinary cell. Instead of partitioning into prefixes, use independent latent levels on **all** words and correct the small marginals by a projection. The likelihood comparison must hold for whichever word the algorithm eventually chooses.

## A prior with exact marginals

Take independent levels $`S_i`$, one per word, with distribution

```math
 \Pr(S_i=0)=99/200,\quad \Pr(S_i=1)=1/2,\quad \Pr(S_i=10)=1/200 .
```

Then $`\mu=\mathbb E S_i=11/20`$ and $`\mathbb E S_i^j\ge1`$ for all integers $`j\ge2`$. Identify each letter with two bits and let $`\Pi`$ be orthogonal projection onto all Walsh characters involving at most $k$ sites, including the constant. Put

```math
 r=\mathop{\mathrm{rank}}\Pi=\sum_{j=0}^k\binom nj3^j
 \le100^k(1+3/100)^n\le D^{0.06},
 \qquad f_S=1+\tfrac32(I-\Pi)S .\qquad (1)
```

The diagonal of $`\Pi`$ is $`r/D`$, also the squared Euclidean norm of each row. Every entry has magnitude at most $`r/D`$. By Hoeffding and a union bound, the event $`\|\Pi S-\mu\|_\infty\le1/200`$ holds with probability tending to one.

Use the product prior conditioned on the larger event $`\mathcal G=\{\|\Pi S-\mu\|_\infty\le1/100\}`$. Then $`P_S=f_S U`$ is a probability law with exact required marginals by cancellation of all the indicated coefficients. Its density lies in $`[4/25,16]`$. With probability tending to one under this conditioned prior, every change to just one level stays in $`\mathcal G`$, since the change costs at most $`10r/D`$ in the projected supremum. Also at least $`0.499D`$ levels equal one with probability tending to one. On that event the clean law hits the ordinary cells $`E_S=\{i:S_i=1\}`$ with probability at least

```math
 0.499(1+1.5(1-0.56))\ge0.82 .
```

More precisely their mean fraction under the conditioned prior tends to $`1/2`$, so $`\mathbb E P_S(E_S)\ge0.83-o(1)`$. This event will separate the clean word from any proposed draw.

## Removing the signed correction inside a likelihood

Let $T$ be the doubly stochastic replacement matrix, output rows and input columns, so the noisy density is $`g_S=T f_S`$. Write $`L=T\Pi`$. For every column $i$,

```math
 \max_y T_{yi}=(1-75/n)^n\le e^{-75},\qquad
 \sum_y L_{yi}=1,\quad
 \max_y|L_{yi}|\le r/D,\quad
 \sum_y L_{yi}^2\le r/D .\qquad (2)
```

The last inequality follows by contraction in Euclidean norm. Conditioning on all levels except $i$ leaves the original three probabilities whenever all three completions belong to $`\mathcal G`$. Call these remaining levels admissible for $i$. In the rest of this calculation fix such levels. Put $`\alpha=3/2`$, let $`g_t`$ denote the noisy density at $`S_i=t`$, and define positive vectors

```math
 h_t=g_0+\alpha t T_{\cdot i},\qquad
 g_t=h_t-\alpha t L_{\cdot i},\qquad t\in\{0,1,10\}.
```

These $`h_t`$ are unnormalized. All are at least $`4/25`$. For $`m\le10^{-5}D`$ records $`Y_j`$ I claim that with conditional probability $`1-o(1)`$, simultaneously for every admissible index and every level,

```math
 \left|\log\frac{\prod_{j=1}^m g_t(Y_j)}{\prod_{j=1}^m h_t(Y_j)}\right|\le 1/100 . \qquad (3)
```

Here the probability bound is uniform conditional on the actual legal table $S$. To prove it let $s$ be its actual entry at $i$. For one observation,

```math
 D\,\mathbb E_{g_s U}\frac{L_{Yi}}{h_t(Y)}
 =1+\sum_y L_{yi}\frac{\alpha(s-t)T_{yi}-\alpha s L_{yi}}{h_t(y)}
 =1+O(r/D),
```

using (2) and $`\sum_y |L_{yi}|T_{yi}\le r/D`$. This calculation keeps the signs of the projection. Each summand in the random sum $`\sum_j L_{Y_j i}/h_t(Y_j)`$ has magnitude at most $`7r/D`$. Hoeffding at deviation $`10^{-4}`$ gives failure probability at most $`2\exp(-\Omega(D/r^2))`$ per choice for positive $m$, summable over $`3D`$ choices with total tending to zero. Thus the absolute sum is at most $`2\cdot10^{-4}`$ eventually on the good event. Expanding $`\log(1-u)`$ at $`u=\alpha t L_{Y_j i}/h_t(Y_j)`$ costs a total remainder $`O(mr^2/D^2)=o(1)`$ since the arguments are uniformly small. The linear term has absolute value at most $`15\cdot2\cdot10^{-4}`$, proving (3). No small TV approximation between entire training experiments was used.

## Why selection after the data cannot help

For fixed $i$, admissible other levels, and a fixed record sequence satisfying (3) at that index, divide the three products of $`h_t`$ by that of $`g_0`$. This gives the polynomial

```math
 F(t)=\prod_{j=1}^m(1+t a_j),\qquad
 a_j=\frac{\alpha T_{Y_j i}}{g_0(Y_j)}\in[0,1/100]
```

by (2). Put $`A=\sum_j a_j`$ and $`B=F(1)-1-A`$. All coefficients are nonnegative, so

```math
 2B\ge A^2-\sum_j a_j^2\ge A(A-1/100),\qquad
 \mathbb E_{t} F(t)\ge 1+(11/20)A+B ,
```

where the expectation uses the three original probabilities. These bounds imply

```math
 \frac12 F(1)\le\frac{13}{20}\mathbb E_t F(t) .\qquad (4)
```

Indeed the difference of the right side and left side is at least $`0.15-0.1425A+0.15B`$, strictly positive by the quadratic bound. The small sensor entries control the linear term through the compulsory contribution of distinct record pairs. Higher powers favor the rare level ten. A noiseless observation would allow one factor to have a large slope and this argument would fail.

Using (3) in both numerator and denominator of Bayes' rule gives

```math
 \Pr(S_i=1\mid S_{-i},Y_1,\ldots,Y_m)
 \le e^{2/100}\frac{13}{20}\lt\frac23 .\qquad (5)
```

For precision about conditioning, let $`H_i`$ be the event that $`S_{-i}`$ is admissible and all three comparisons (3) hold at this index. This event is measurable from $`S_{-i}`$ and the data, so (5) holds on $`H_i`$ without conditioning on any other good events. We proved $`\Pr(\bigcap_i H_i)=1-o(1)`$. Let $`p_i(Y)`$ be any sampler's probability of returning $i$ on the data. Then

```math
 \begin{aligned}
 \Pr(\text{output}\in E_S)
 &\le o(1)+\sum_i \mathbb E\left[p_i(Y)\mathbf 1_{H_i}\mathbf 1_{\{S_i=1\}}\right]\\[0pt]
 &\le o(1)+\tfrac23\sum_i \mathbb E p_i(Y)=\tfrac23+o(1).
 \end{aligned}
```

The first error is paid once. It would be invalid to reveal every other level for every index jointly to the sampler. Instead each summand uses only its own conditional expectation. Comparing to $`0.83-o(1)`$ proves a worst-parameter marginal TV loss above $`1/8`$, as required.

## What changes from the bounded narrow range

In `f1eaaab53` the affine power approximates a positive tangent to the identity over a narrow range, and the variance estimate justifies random normalization. The upper bound there never asserts that all bounded ranges permit this approximation. SYNTH's separate `j20-synth-walsh-truncation` control preserves relative mass concentration but shows how a single growing spike can defeat the particular positive powers even with vanishing squared density excess. That diagnostic concerns one construction. The proof here allows arbitrary nonlinear use of the records, and uses a positive fraction of level-ten entries instead of a diverging spike. In particular even a fixed upper bound on the second moment, if sufficiently large, cannot guarantee the saving.

The same prior-art distinction as [`0e85f6f15`](j20-synth-sampling-correction.md) applies. [Canonne, Gouleakis and Rubinfeld, v2 Definitions 3.1–3.3](https://arxiv.org/pdf/1504.06544v2#page=11) ask for class repair, which permits keeping this noisy distribution unchanged. [De, O'Donnell and Servedio, Theorem 1.1](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=2) use binary flip noise and atom estimation. Here even the constant uniform guess has atom error at most $`15/D`$ on the hard family, and the required decision is a single draw compared on its **whole marginal law**. The new obstruction within this comparison is the likelihood bound uniform over possible output indices after exact marginal correction. There is no extra learning claim.

## Checks

[Python](j20-value-unbounded-draw.py) checks 1,005 likelihood products with repetitions, and all 65,536 words grouped into 1,532 distance and xor classes at eight sites. This small instance uses retention $`1/10`$, one-site projection and a balanced xor table to check normalization, admissibility, column masses and the signed correction expectation. It does not simulate the asymptotic prior. [Lean](j20-value-unbounded-draw.lean) checks six scalar steps including (4), posterior comparison, density bounds and final margin with trust zero and standard axioms. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-unbounded-draw.py
file="$PWD/metrics/information-dec20b/j20-value-unbounded-draw.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The asymptotic proof is by hand. Independent review and priority remain open.
