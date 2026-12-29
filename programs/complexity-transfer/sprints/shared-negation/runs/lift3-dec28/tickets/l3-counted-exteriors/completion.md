# Adaptive exposure and the price of a positive completion

**GUARD · reuse · candidate.** Fix the [same admissible matrix and the same laws](slices.md) at the bottom and top of the mask window, before any choices below. Recall $`d=g-1`$, $`N=2M`$, $`c=2^{-16}`$ and $`g\to\infty`$ at most $\ell$. We enlarge the class of tests, without granting free gates to an implementation.

## A class of adaptive tests

At the start or after any number of tied cuts, a test can stop with a completion as specified below or make another cut. The choice of the next set and cutoff can use the **entire pattern** disclosed on all old ties, with both signs. Overlaps are allowed. Remove the previously exposed bits from the new count, subtracting their contribution from the cutoff. Write $n$ for the number of still undisclosed bits and $r$ for the fresh count length.

* If $`r\ge2n/d`$, allow an arbitrary answer, **even the true sign**, at equality, with acceptance forced above and rejection below. One can even allow an undecided band of $`1\le w\le dr/(2n)`$ consecutive counts as in (5).
* If $`1\le r\lt 2n/d`$, count, accept above, reject below and disclose all the bits at equality. More generally partition the $r$-cube into a down-set of forced rejections, an up-set of forced acceptances and an antichain for continuation. Thus a tied weighted count with any strictly positive coefficients qualifies. Reading no fresh bits can be collapsed into the next choice.

For a completion, fix the exposed pattern. Require an increasing Boolean function of the remaining bits, including away from the promise. No requirement of computing the entire span answer is imposed. For every fixing of at most $`cM/2`$ more bits, require the **remaining** function to have squared Fourier mass at degrees above $`b_0=\lfloor cM/4\rfloor`$ at most

```math
                              2^{-400g\log_2 M}. \qquad (14)
```

The norm is under independent uniform bits, with values zero or one and characters of modulus one. It suffices to impose this on the balancing restrictions used below. One may also allow any answers after total exposure first reaches $`cM/8`$. No bound on the number of possible histories, selector size or shared computations is needed for this negative result.

**Claim.** Every such test $F$ has

```math
                  \mathbb E_\mu F-\mathbb E_\nu F
                         \le M^{-\Omega(g)}.                 \qquad (15)
```

In particular no choice after these laws reaches $`1/(M g^{1/3})`$, even along a slowly diverging subsequence. The same upper bound holds for every probability mixture of tests. The restriction on terminal functions matters. A count of nothing followed by an unrestricted positive function includes the full question.

## Which completions are covered?

The [Fourier spectrum theorem of Tal, CCC 2017, Theorems 1 and 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.15/LIPIcs.CCC.2017.15.pdf#page=9) gives the following sufficient bound. Use an AND/OR circuit of depth $D$ and size $s\ge2$ with unbounded fan-in, allowing input signs even when the function is increasing. Use its actual layers and size after any required normalization, including any padding. In particular the theorem applies to layered alternating circuits with literals at the bottom. Freezing bits preserves that format by constants. A loose bound for mass above $`b_0`$ is

```math
                   2\cdot 2^{-b_0/(2^{20D}(\log_2(2s))^{D-1})}.
```

The passage from sign-valued functions to indicators only decreases nonconstant mass. Hence (14) holds when

```math
       2^{20D}(\log_2(2s))^{D-1}
                    =o\left(\frac{M}{g\log_2 M}\right).         \qquad (16)
```

In particular this covers arbitrary polynomial size through $`D\le(1-\delta)\ell/L`$ at any fixed $`\delta\gt0`$. At fixed depth $`D\ge2`$ it covers even $`s\le\exp(M^\gamma)`$ for every $`0\lt\gamma\lt1/(D-1)`$. A decision tree querying at most $`b_0`$ more bits has zero such tail by expanding its accepting leaves. These are sufficient descriptions, allowed to differ completely between leaves. In using a depth bound we impose it **only on the completion** after substituting all exposed literals. An unbounded fan-in circuit in this analytic class is not a unit-cost implementation in the physical basis.

## Changing product measure to a conditional sign law

Suppose that fewer than $`cM/8`$ bits are exposed, with a fixed common history at which we invoke a completion $H$. Conditional on a transcript, the old data impose just its pattern, because the choices are determined by earlier disclosed bits. Compare either sign law to its uniform slice on the remaining positions, of size $k$ among $n$ positions. Write $`j=|2k-n|`$. Force $j$ positions of the surplus bit, leaving the exact middle layer on the rest. More precisely choose those positions uniformly from the surplus-bit occurrences **of the actual draw**. This is for analysis. We have $`j\le cM/8+2d`$, so every such choice and the earlier pattern together use fewer than $`cM/2`$ bits. Under the uniform slice the positions form a uniform $j$-set. Under the sign law their distribution differs by relative error at most $`2^{-M/60}`$ by (3). Indeed the probability of a choice is proportional to the probability that its positions carry the surplus bit, with the same denominator for both laws. Given that choice the conditional law is exactly the original one restricted to those further bits.

On the remaining balanced coordinates the uniform slice has density at most $`N+1`$ relative to the product cube by the central binomial bound. The conditional sign law has density at most $`(N+1)2^{80g^2}`$ there by (3), since $`(7g+1)(9g)+3\le80g^2`$. Expand the restricted $H$ in the Fourier basis. The absolute contribution of the high part under each measure is at most

```math
                (N+1)^{1/2}2^{40g^2-200g\log_2 M}
```

by Cauchy–Schwarz on its density and (14). For the low part, each character mean changes by at most $`2^{-M/60}`$. The sum of absolute coefficients is bounded by the square root of the number of low characters by Parseval, and this number is less than $`2^{M/100}`$ as in (3). Thus the conditional sign expectation of $H$ agrees with its slice expectation to $`M^{-\Omega(g)}`$. Average over surplus choices, charging their small distributional error. Finally the two **uniform** slice expectations are ordered in the required direction by nesting and monotonicity of $H$. This proves the bound on completion advantage, uniformly after any eligible fixed history.

## Why an adaptive succession of ties cannot expose enough

Given a common history, the two uniform remaining slices couple by taking a uniform ordering and its prefixes of sizes $k$ and $`k+d`$. In any small fresh block their patterns are therefore ordered. On this block the two true conditional marginals have total variation distances at most $`2^{-M/60}`$ from their respective uniform versions by (3), since $`2N/d=o(M)`$. Couple the pattern draws to the nested ones except with probability at most $`2\cdot2^{-M/60}`$, by matching their common mass separately. This step couples only the next block. The remaining bits can be redrawn conditional on the corresponding pattern under their own laws. No conditional comparison on an unobserved subset of a pattern is assumed.

For ordered patterns the smaller word can win over the larger one only if both continue and their disclosed patterns agree. This follows from the two forced sets and the antichain. If one side continues alone, the other side is already forced favorably for the upper bound. If there is a common continuation, use the same argument from that history. A large cut has conditional advantage at most $`M^{-\Omega(g)}`$ by [the count estimate](counts.md). The estimate on a terminal $H$ holds at every eligible history by the preceding argument.

There is a fixed $`\kappa\gt0`$ such that the probability of continuation under the smaller uniform slice on a small block of length $r$ is at most $`(1+r)^{-\kappa}`$. Conditional on its weight the pattern is a uniform set. A uniform maximal chain of the $r$-cube meets an antichain at most once, so this probability is at most the maximum hypergeometric atom. For $`r=o(n)`$ and $`k/n\in[0.49,0.51]`$ that atom is $`O(1/\sqrt{r})`$. To see this use independent Bernoulli draws of parameter $`k/n`$ conditioned on total $k$. Multiply the two binomial atoms for the block and remainder and divide by the total atom at its mean. Stirling gives the claim since $`n-r\ge n/2`$. For every bounded positive $r$ the limiting binomial atoms are uniformly bounded away from one in that parameter interval. Decrease $\kappa$ to cover them too.

Put $`R=\lceil2N/d\rceil`$ and $`\alpha=\kappa\log(1+R)/R`$. Concavity gives $`(1+r)^{-\kappa}\le e^{-\alpha r}`$. Charge exceptions to the pattern coupling separately. On all other common continuations the expected mass times $`e^{\alpha a}`$ for the cumulative number $a$ of exposed positions cannot increase at a step. Stop a history on reaching the exposure budget, taking a large cut, or completing. Summing across the tree, the chance of reaching $`cM/8`$ exposed positions without an exception is at most

```math
                  \exp(-\alpha cM/8)=M^{-\Omega(d)} .
```

Equivalently one can induct from the leaves with the remaining exposure budget, bounding the contribution of unreached branches by zero. At most $N$ steps can have positive fresh length, so the total exception cost is at most $`2N\,2^{-M/60}`$. At a terminal or large cut use the conditional advantage bound once, weighted by the incoming mass. This proves (15). Identical selection of a favorable continuation using hidden, uncounted bits would not have the stated transcript property.

**What a successful test would have to do.** If all other restrictions hold but (14) may fail on some leaves, the mass of those reached leaves on the positive law must be at least the attained advantage minus $`M^{-\Omega(g)}`$. This follows by charging one rather than the small bound there. In particular even a mixture of tied policies needs expensive or spectrally different completions on actual histories. The conclusion is about the class and the needed approximation. It does not infer a supercubic size requirement for unrestricted-depth positive gates.
