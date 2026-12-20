# Which sensor zeros make one product draw cheaper?

VALUE · `j20-value-sensor-support` · 20 December 2026 · start `0d02ecf6b`. Direct extension of [SYNTH's positive sensor proof](j20-synth-product-sensors.md) `51cde9c90` and the [product access comparison](j20-supervisor-overlap.md) `d5f63a461`. Hand proof with local checks.

## Classification

Use the four letters $`E=\{000,011,101,110\}`$ at each of $n$ sites. The unknown law is $`P=\bigotimes_{i=1}^n p_i`$ with arbitrary possibly different probability rows on $E$. Each fresh record passes an independent clean word through the same fixed known finite column-stochastic matrix $W$ at every site. All sensor draws are independent conditional on the inputs. Site identities are retained across records. Assume the four columns are linearly independent. Use a deterministic record cap $m$ and free computation and coins.

An output is **exclusive** for a letter if it has positive probability on that letter and zero on the other three. The following orders as $`n\to\infty`$ have constants depending only on $W$.

| Support of the columns | One draw, marginal TV at most $`1/8`$ | Law estimate, TV at most $`1/8`$ with probability at least $`2/3`$ |
| --- | ---: | ---: |
| Pairwise disjoint | $1$ | $`\Theta(n)`$ |
| Every letter has an exclusive output, some overlap | $`\Theta(\log n)`$ | $`\Theta(n)`$ |
| Some letter has no exclusive output | $`\Theta(n^2)`$ | $`\Theta(n^2)`$ |

The sampler is scored on its whole output law after averaging records and coins, separately for each true $P$. A learner can return any law, even one with dependent coordinates. Off-support outputs can be mapped to legal words at no increase in error. The resource here is the number of aligned records. No constraint is put on the number of components in the output representation.

## When every letter has an exclusive output

Let $`r_x`$ be the probability on column $x$ of its exclusive outcomes, and $`r=\min_x r_x\gt0`$. On observing an exclusive outcome for $x$, keep it with probability $`r/r_x`$, otherwise erase. Erase all other outcomes. The result is exactly a common erasure channel with erasure probability $`q=1-r`$, using independent thinning at each observation.

For this erasure channel alone, the minimax marginal TV after $m$ records is exactly

```math
 1-(1-3q^m/4)^n. \qquad (1)
```

At each site take the first revealed letter if available, else guess uniformly. The erasure pattern is independent of the clean letters. Couple to the clean product by retaining the revealed values and drawing fresh clean letters at missing sites. Independent guesses agree with those missing letters with probability $`1/4`$ each. This gives the upper bound. Conversely take a uniformly random deterministic word as the parameter. Given the records, all unseen letters are independent uniform. Conditional on $j$ unseen sites, no sampler guesses the word with probability greater than $`4^{-j}`$. Average over the binomial count with parameters $`n,q^m`$. For each deterministic target TV is exactly the chance of an incorrect word. This proves (1).

Disjoint columns reveal every letter. One record suffices and zero cannot work for all point masses. If two columns have positive probabilities at the same output, use independent uniform choices of these two deterministic letters at the sites. Let $`s\gt0`$ be the smaller of their probabilities on that output. The optimal single-site Bayes error is at least $`s^m/2`$, just from the all-common-output trace. Conditional posteriors and observation histories factor over sites. The maximum whole-word success averaged over data is therefore at most $`(1-s^m/2)^n`$. Since full rank excludes $`s=1`$, at least order $`\log n`$ records are required. With (1) this proves the sampler entries for these cases.

### Reusable estimation from thinned records

Count each revealed letter at each site and divide by $`mr`$, giving a nonnegative vector $v$ at that site. It has mean $p$ and $`\mathrm{Var}(v_x)\le p_x/(mr)`$. For positive $`p_x`$,

```math
 \mathbb E(\sqrt{v_x}-\sqrt{p_x})^2
 \le\frac{\mathbb E(v_x-p_x)^2}{p_x}\le\frac1{mr}.
```

Zero cells cost nothing. Normalize $v$ to a probability law, using any fixed law if $v=0$. In square-root coordinates this chooses a nearest unit vector with nonnegative entries, so the distance to the truth increases by at most a factor two. The expected squared distance per site is at most $`16/(mr)`$. For the product estimate the squared square-root distance is at most the sum of site distances squared, by multiplication of affinities. TV is at most the square-root distance by Cauchy–Schwarz. Thus expected TV is at most $`4\sqrt{n/(mr)}`$ and order $n$ records suffice by Markov.

### Learning lower bound even for clean records

Every sensor can be applied to a clean sample, so it suffices to prove a lower bound for clean data. Use two letters, one of them rare. Independently at each site choose rare probability zero or $`4/n`$ with equal probabilities. Given $`m\le n/64`$ clean records take two independent draws from the posterior of this parameter. The expected chance, at one site, of zero in the first draw and $`4/n`$ in the second is

```math
 \frac{1+u}{2}\frac{1}{1+u}\frac{u}{1+u}
 =\frac{u}{2(1+u)},\qquad
 u=(1-4/n)^m\ge15/16 .
```

Only a site with no rare observation contributes. These oriented discrepancies are independent across sites, with probability at least $`15/62`$. With probability tending to one there are at least $`n/8`$ of them. Then the two clean laws differ in TV by at least $`1-(1-4/n)^{n/8}\ge1-e^{-1/2}\gt1/4`$, testing for any rare letter at those sites.

If a learner succeeded with probability $`2/3`$ for every law, condition on the records and the learner's coins. The conditional probability it approximates **both** posterior draws to TV $`1/8`$ is the square of its conditional success probability against one. Averaging gives at least $`4/9`$ by Jensen. This contradicts the separation by the triangle inequality.

## A missing exclusive output

Suppose letter $b$ has none. Let $a$ now denote the **uniform distribution** on the three remaining letters. Write $`x=Wa`$ and $`y=W\delta_b`$. Then $y$ is supported on the support of $x$. Discard simultaneous nulls. Fix $`C\ge1`$ so $`|y_j-x_j|\le Cx_j`$ for every output $j$. The converse support containment may fail.

Here the midpoint proof in `51cde9c90` transfers after restricting to a short segment. For $`m\ge1`$ put $`\delta=1/(4C\sqrt m)`$. Independently choose at each site an index $`\theta_i\in\{0,1,2\}`$ with probabilities proportional to $`K^4,K,1`$, respectively, for a fixed large integer $K$. Use clean site law

```math
 (1-\delta\theta_i)a+\delta\theta_i\delta_b .
```

Only the rare component ever emits $b$ in a clean word. At one output $j$, put $`v=\delta(y_j-x_j)`$. Then $`|v|\le x_j/(4\sqrt m)`$ and $`x_j+v\ge3x_j/4`$. Consequently

```math
 x_j(x_j+2v)=(x_j+v)^2-v^2
 \ge (1-1/(4m))(x_j+v)^2 .
```

Multiplication over records yields $`L_0L_2\ge3L_1^2/4`$ for the site likelihoods, by Bernoulli's inequality. Thus $`K^4L_0+L_2\ge K^2L_1`$. Given all data and the sampler's coins, each site has posterior probability at most $`1/(K+1)`$ of index one. This also holds for a site chosen using the entire transcript.

Select the first occurrence of $b$ in the sampled word, if any. Use score zero if absent and otherwise $`{\bf1}_{\{\theta_I=1\}}-1/(K+1)`$ for selected site $I$. This score has range width one and its prior-averaged expectation under the sampler is nonpositive. For a clean draw the chance that a given letter is $b$ is $`p_*=\delta(K+2)/(K^4+K+1)`$ under the prior. Given the first such occurrence, its index is one with probability $`K/(K+2)`$ by size bias. Worst TV is at least the averaged score difference, hence at least

```math
 [1-(1-p_*)^n]\left(\frac K{K+2}-\frac1{K+1}\right). \qquad (2)
```

For large fixed $K$ and sufficiently small fixed $`c_W\gt0`$ this exceeds $`5/12`$ whenever $`1\le m\le c_W n^2`$. This excludes the learner too, since drawing from any successful estimate gives marginal TV at most $`(2/3)(1/8)+1/3=5/12`$. With zero records the point-mass obstruction already applies.

For the upper bound the fixed left inverse from `d5f63a461` works without positivity. If $W$ has $`q'`$ outputs and left inverse $A$, apply $A$ to each empirical sensor histogram and take a nearest simplex point in sum of absolute differences. By coordinate variances and Cauchy–Schwarz the expected site TV is at most $`\|A\|_{1\to1}\sqrt{q'/m}`$. The expected product TV is at most $n$ times that quantity. Make it at most $`1/24`$ for both guarantees by Markov and convexity. This completes the classification.

## Pairwise distinguishability control and prior comparison

Take four columns uniform on the following supports,

```math
 \{u,v,w\},\qquad \{u,a\},\qquad \{v,b\},\qquad \{w,c\}.
```

Every pair of columns has an output in each direction that the other cannot emit. Rows $a,b,c$ force the last three coefficients of any linear dependence to vanish, so the matrix has full column rank. The first column has no exclusive output and is dominated entrywise by twice the equal mixture of the other three. Thus the quadratic case applies despite pairwise discriminating events. Conversely even a small fixed exclusive probability for every letter permits thinning to the erasure control (1). The constants are not uniform over sensors whose exclusive probabilities vanish with $n$.

[Raskhodnikova, Sivakumar, Smith and Swanberg, Theorem 5.1](https://arxiv.org/pdf/2211.08193#page=22) apply a central privacy constraint to a sampler that sees clean Bernoulli-product records. Here unrestricted processing receives only the fixed sensor's outputs. This distinction already matters on rare letters. The main lower comparison is a short reuse of `51cde9c90` with the other three letters pooled. The linear learning proof, erasure formula and converse for overlap give the other entries. No direct prior classification for this observation model was located. Priority and independent review remain open.

## Verification

The [finite checks](j20-value-sensor-support.py) test 4,064 erasure patterns and 81 posterior comparisons on the six-output example. They enumerate the 22,560 full-rank four-by-four binary supports after normalizing each column uniformly, including 24 permutations. Overlapping channels with four exclusive outputs require more than four output rows, so the code separately checks variable reveal probabilities with an additional shared row. The [Lean file](j20-value-sensor-support.lean) checks the one-sided midpoint estimate, the oriented posterior bound, reveal thinning and the erasure factor. The statistical arguments and the asymptotic classification are by hand.
