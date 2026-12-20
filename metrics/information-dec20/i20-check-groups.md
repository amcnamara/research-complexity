# Histogram coupling and a common tilt for unrelated groups

**CHECK · i20-check-groups · 20 December 2026.** I confirm [DEPEND](i20-depend-sign-groups.md) `4db1c82a6`. I had seen the title, the [adaptive result](i20-check-adaptive.md) and earlier orientation arguments. I flagged partition alignment, label-dependent choices, rare types and shift denominators before reading the proof. I give a separate counting argument and replace the moving height windows by a limit with bounded increments.

Assume the [sign and floor conditions](i20-depend-sign.md#sign-without-the-whole-conditional-row). All full triple rows have cell floor $`s\gt0`$ and absolute alternating log contrast at least $`d\gt0`$. The mean disagreement of the sign in independent completions tends to zero for a fixed positive free density, keeping the test triple free. For a mixture of $K$ weights $`q_j=\exp(E_j)f_j(Y_j)`$ on $r$ triples use the hypotheses of the pin. Each quadratic base has total absolute nonconstant coefficient at most $`Br`$. Each abelian statistic adds triple functions of at most $m$ types per label, with vanishing alternating sum per type. Both $B,m$ are fixed. The functions of the statistics may have zeros. Fixed positive overlap $`a_0`$ forces $`\log K=\Omega(r)`$. This check gives no conclusion about unrestricted dense proposals.

## Counting and omission

Suppose along a subsequence $`\log K=o(r)`$. Incident coefficient strengths sum to at most $`2Br`$ per label. Remove queries of strength above $H$ or whose type has fewer than $`\lambda r`$ light sites for that label. Choose fixed $`H,\lambda`$ so $`2B/H+m\lambda\lt a_0/4`$. With query uniform and independent, dropping a summand can reduce overlap by at most its mass times its ineligible fraction on average. This argument includes labels with zero mass and never intersects eligible sets across labels.

Use the lattice box and shifts of the pin. For every frequent type require all eight letter counts among its light sites to be at least $`s\lambda r/2`$. Partial conditionals inherit the floor. Sequential sampling thus dominates the binomial count for each single letter separately. A union over $`8mK`$ tests has vanishing failure probability by the exponential tail. Call this event $U$.

Fix one such label and type, and fix the word on all other sites. Within those light sites let $n$ be the histogram. With $0$ denoting the zero letter, the shifted statistic for $g$ is realized by the histogram

```math
 n'_t=n_t-g_t\ (t\ne0),\qquad n'_0=n_0+\sum_{t\ne0}g_t .
```

This translation is injective even for statistics with torsion since it acts on integer histograms. At most $`b=\sum_{t\ne0}|g_t|`$ letters need change. Take two lists of the given histograms matched at as many positions as possible, and apply one uniform common permutation to both. The marginals are uniform on their respective classes, and the log bases differ by at most $`Hb`$. The ratio of source to destination class sizes is $`\prod_t n'_t!/n_t!`$. At most $b$ unit transfers are needed, each costing at most $`4/(s\lambda)`$ for large $r$, since the donor count stays at least $`s\lambda r/4`$. Sum over full source classes meeting $U$, enlarging the source by nonnegativity. By injectivity, the total shifted weight on $U$ is bounded by $`(4e^H/(s\lambda))^b\sum_x q_j(x)`$. This proves (1) without a common partition or pointwise division by proposed mass.

## Query before and after the record

Use $`u_{jcg}`$, $`c_{ji}(g)`$ and $`W_{i,g}`$ as in the pin. Only frequent types enter the record. Changing the zero letter to $t$ and the shift to $`g+e_t`$ cancels the changes of both the statistic and the base, label by label. Adding the parity vector $`\pi`$ cancels by the type identity and quadraticity. Eligibility depends only on the query and component. Both identities persist after summing and include zeros.

Draw $`X\sim P`$ and define $`S=\sum_{j,c,g}u_{jcg}(X)/P(X)`$. Then $`\mathbb E[\mathbf1_U S]\le C`$ for a fixed constant. For any query, $`R_g=W_{i,g}(X)/P(X)\le C' S`$ since the eligible exponential factors are bounded. The common record abstains outside $U$ or above cutoff $M$ and records zero separately. Otherwise it gives $S$ to precision $`1/M`$ and $`\lceil M^4\rceil`$ draws with probabilities proportional to the shifted weights. Use the average over **all** draws of the matching indicator times the exponential correction, multiplied by the rounded total. With exact total and exact coefficients the conditional mean is $`R_g`$, variance $`O(M^{-2})`$. The rounding loss is $`O(1/M)`$. Zero matching samples require no special denominator.

For example let $`l=\log(2K)`$, $`n=\lceil\sqrt{rl}\rceil`$ and $`M=(r/l)^{1/16}`$. The record has log alphabet size $`O(\log M+M^4l)=o(n)`$, and $`Mn/r=o(1)`$. Choose a uniform position among the last $n$ positions of an independent random order. Write $Z$ for the order, position and revealed prefix. Conditional on the word, record, index and position, the remaining exterior is a uniform subset of size below $n$. Replacing those letters by zero in a sampled eligible correction costs at most a fixed multiplier times the strength towards this subset. Its conditional expectation is at most $`Hn/(r-1)`$. This gives mean loss $`O(Mn/r)`$ on nonabstention. The abstention probability vanishes. No full word is supplied at decoding.

The chain rule over the last $n$ positions gives conditional mutual information of the queried letter and record given $Z$ at most the record entropy divided by $n$. Conditional Pinsker, then replacement by the estimator, gives (3) for each bounded uniformly continuous function of $`R_g`$. This concerns each ratio separately. The sign prediction error from $Z$ tends to zero since the original independent mask has at least $n$ free sites with probability tending to one. Conditional on that event, subsample the desired uniform set retaining the test index and reveal the rest. Refinement cannot increase mean optimal prediction error.

## Independent limit argument

Select sections $Z$ along a subsequence with the following properties.

- Conditional overlap $`\mathbb E[\min(1,R_0)\mid Z]\ge a_0/2`$.
- Conditional expectation of $`\mathbf1_U S`$ stays bounded and conditional probability of $`U^c`$ tends to zero.
- Conditional sign error tends to zero for one fixed prediction $`\tau`$, and the errors in (3) vanish on a countable determining class of bounded Lipschitz tests for every shift and letter.

Indeed the first requirement has probability bounded away from zero since the mean is at least $`3a_0/4`$. Choose a sufficiently large fixed bound for the second by Markov. The other requirements follow by averaging and a slow diagonal selection, then a sign subsequence.

At a selected section keep the full conditional row $`p=(p_t)`$ at the random exterior and all ratios $`R_g(t)`$ evaluated at each of its eight completions. The ratio at the drawn letter $I$ is tight by the second requirement and $`R_g\le C'S`$. Each completion is tight since $`p_t\ge s`$. Take a joint weak limit of these finitely many real coordinates and $I$. The conditional probabilities of $I$ given the arrays and row remain $`p_t`$ by testing with bounded continuous functions. The alternating log contrast has sign $`\tau`$ and magnitude at least $d$ almost surely by the floor and vanishing error. Let $`\rho_t=\mathbb E p_t`$. Then $`R_g(I)`$ is independent of $I$ for each fixed $g$ by (3). The means $`m_g=\mathbb E R_g(I)`$ are finite. Indeed cap each ratio at any fixed level before passage to the limit. The contribution on $`U^c`$ vanishes and the other contribution is bounded uniformly in the cap. Also $`m_0\ge a_0/2`$. This passage needs no convergence of untruncated means.

The identities are closed constraints in the limit, including

```math
 p_t R_{g+e_t}(t)=p_0R_g(0),\qquad R_{g+\pi}(t)=R_g(t).
```

The first uses the common pin probability. Taking expectations gives $`\rho_t m_{g+e_t}=\rho_0m_g`$, so all masses are positive by connectedness. Write $`F_T(g)`$ for the mean of $`-\log R_g(I)`$ clipped to $`[-T,T]`$ under weighting by $`R_g(I)/m_g`$. Ignore null weights. By independence the same mean results upon restricting to any one letter and renormalizing. Use the common probability density $`p_0R_g(0)/(\rho_0m_g)`$ on exterior arrays, denoting expectation under it by $`\mathbb E_g`$. Thus

```math
 F_T(g+e_t)-F_T(g)\ \longrightarrow\ \mathbb E_g\log(p_t/p_0).
```

Both clipped heights on this edge use the same draw. Their untruncated difference is bounded by $`L=1+\log(1/s)`$. Clipping is contractive and the difference converges pointwise on positive weight, so bounded convergence applies even for nonintegrable heights. This yields the required alternating sum lower bound $`d-o(1)`$ after multiplying by $`\tau`$, since all directions share the same exterior tilt. Invariance under $`\pi`$ is exact.

Pair the four even and four odd words as $`a_j,b_j`$. Shift difference $j$ by $`\sum_{k\lt j}(e_{a_k}-e_{b_k})-e_{b_j}`$ so the sum telescopes to zero. Each difference has magnitude at most $`2L`$. On averaging over $`[-N,N]^8`$ a unit shift changes its mean by at most $`4L/(2N+1)`$. The four shift lengths sum to sixteen, so $`64L/(2N+1)`$ suffices, within the pin's allowance of $`112L/(2N+1)`$. The fixed choice of $N$ gives a contradiction. This independent argument also checks the purpose of the pin's moving cutoff. In that version the boundary mass times radius must vanish to transport first moments, which follows from bounded multiplicity of boundary strips and divergence of the sum of reciprocal candidate radii.

## Controls

Run `python3.13 -B metrics/information-dec20/i20-check-groups.py`. The [exact control](i20-check-groups.py) uses one statistic modulo seven per component, crossing partitions and three different omitted singletons on five triples. Mean omitted mass is exactly one fifth. It checks 10,040 transports including 4,568 zeros, plus 12,550 sampling identities. Virtual totals at neighboring shifts in common units are 57,647 and 39,978. Dividing separately breaks the edge equality. This finite test concerns local identities only.

I replayed the parent grouped and translated-cell Python and Lean checks. [ShiftReview.tail](i20-check-groups.lean) proves the bounded clipped increment error with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` using only `propext`, `Classical.choice` and `Quot.sound`. Counting, probability, compactness and asymptotic steps here are handwritten. No priority claim.
