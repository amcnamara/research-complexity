# One clean word and the posterior at a chosen cell

CHECK · `j20-check-unbounded-draw` · 21 December 2026 UTC. I confirm [VALUE](j20-value-unbounded-draw.md) `ca47e6b4b`. Even under $`4/25\le P/U\le16`$ the number of records for one marginal draw at TV $`1/8`$ is $`\Theta(D)`$, where $`D=4^n`$ and $U$ is uniform. Each fresh record independently replaces each aligned letter by a uniform letter with probability $`100/n`$ without a flag. Clean marginals through $`\lfloor n/100\rfloor`$ letters are uniform. Computation and private randomness are free and record count has a deterministic cap. TV is taken **after** averaging over records and randomness at each clean law.

Before reading the proof I knew earlier private sampling and count comparisons and the board statement. I predicted that a bound simultaneous over all cells could withstand postselection, then tested whether unusually high multiplicity or conditioning on valid tables would invalidate it. The independent proof below controls one projected count vector and compares likelihoods by ninth powers.

## Projecting the prior

Use independent levels $`S_i=0,1,10`$ with probabilities $`99/200,100/200,1/200`$ and mean $`\mu=11/20`$. Let $`\Pi`$ be the Euclidean projection onto the Walsh characters involving at most $`\lfloor n/100\rfloor`$ letters, identifying each letter with two bits. The rank is at most $`100^{n/100}(1+3/100)^n\le D^{0.06}`$ by weighting the binomial sum. Denote it by $r$. Every diagonal entry is $`r/D`$ by constant squared character amplitudes. Hence $`\|\Pi x\|_\infty\le\sqrt{r/D}\|\Pi x\|_2`$ by testing against projected coordinate vectors, and each entry is bounded in magnitude by $`r/D`$.

With counting norms, $`\mathbb E\|\Pi(S-\mu)\|_2^2=r\,\mathrm{Var}(S_i)`$. The expected squared maximum deviation is therefore $`O(r^2/D)=o(1)`$. Condition on maximum deviation at most $`1/100`$. With conditional probability tending to one it is at most $`1/200`$, leaving room for every single change since $`10r/D=o(1)`$. Put $`\alpha=3/2`$ and $`f=1+\alpha(I-\Pi)S`$. The density has the required bounds and marginals, including normalization. The ordinary cells $`E_S=\{i:S_i=1\}`$ have density at least $`1.66`$. Their expected fraction still tends to $`1/2`$ by conditioning on an event of probability tending to one. Thus $`\mathbb E P_S(E_S)\ge0.83-o(1)`$.

## One simultaneous likelihood calculation

Write $T$ for the record channel with output rows, $`L=T\Pi`$ and $`g=Tf`$ for the true noisy density. Fix the legal table. Pad the record cap to $`m\le10^{-5}D`$ fresh observations with counts $`C_y`$. The sampler can ignore any unused suffix. Set $`W_y=C_y/g_y-m/D`$. For every fixed vector $v$, independence of the records gives

```math
 \mathbb E\langle v,W\rangle^2\le\frac mD\sum_y\frac{v_y^2}{g_y}\le\frac{25m}{4D}\|v\|_2^2 .
```

The doubly stochastic channel contracts Euclidean norm. Hence $`\|L\|_F^2\le r`$. As $`L^\top W`$ belongs to the projection range,

```math
 \mathbb E\|L^\top W\|_\infty^2\le\frac rD\mathbb E\|L^\top W\|_2^2\le\frac{25mr^2}{4D^2}=o(1).
```

Also $`\mathbb E\|C\|_2^2=m+m(m-1)\sum_y(g_y/D)^2=O(D)`$ uniformly by the density upper bound. These two estimates already account for the most frequent cell on the realized data.

For index $i$ whose three completions are legal, write $`s=S_i`$, $`g_t`$ for the density at completion $t$, $`T_i,L_i`$ for the corresponding columns, and $`h_t=g_0+\alpha t T_i`$. Then $`g_t=h_t-\alpha t L_i`$ and $`g-h_t=\alpha(s-t)T_i-\alpha s L_i`$. Both denominators $g$ and $`h_t`$ are at least $`4/25`$. Since $`\|L_i\|_\infty\le r/D`$, $`\|L_i\|_2^2\le r/D`$ and $`\sum_y T_{yi}=1`$,

```math
 \left|\sum_y C_y L_{yi}(1/h_t(y)-1/g_y)\right| \le C_0\|C\|_\infty\left(\sum_y |L_{yi}|T_{yi}+\|L_i\|_2^2\right) \le 2C_0\|C\|_2r/D=o_{\Pr}(1)
```

for an absolute constant $`C_0`$. The same bound controls the quadratic remainder in expanding the log ratio since $`\alpha t |L_{yi}|/h_t(y)=o(1)`$. Each column of $L$ sums to one. It follows simultaneously over all such cells and completions that

```math
 \sum_y C_y\log\frac{g_t(y)}{h_t(y)}=-\alpha t\,m/D+o_{\Pr}(1).
```

The drift remains even at a small fixed record fraction. Its magnitude is at most $`0.00015`$, so all log ratios lie within $`1/100`$ of zero with probability tending to one. All bounds were uniform conditional on the true legal table. The surrogate $`h_t`$ was never normalized.

## Large multiplicity favors the peak

For fixed records and other levels admitting all completions, divide the surrogate likelihood by its value at zero. This gives $`F(t)=\prod_j(1+a_jt)`$ with $`0\le a_j\le\alpha e^{-75}/(4/25)\le1/100`$, since every transition probability is at most $`(1-75/n)^n`$ for $`n\ge200`$. The derivative bound $`9(1.01)^8\lt10`$ gives $`(1+a_j)^9\le1+10a_j`$. Consequently $`x=F(1)`$ and $`y=F(10)`$ satisfy $`y\ge x^9`$. Even with arbitrarily many repetitions,

```math
 \frac{100x}{99+100x+y}\le\frac{13}{20}.
```

Indeed $`700x\le1287`$ for $`x\le7/4`$, and $`13x^8\ge700`$ above that point. This proves the comparison with no expansion by multiplicity.

Let $`H_i`$ mean that all three completions are legal and all three log comparisons at $i$ are within $`1/100`$. This is measurable given $`S_{-i}`$ and the records $Y$. Legality of every completion means conditioning the prior has left the original three weights intact given $`S_{-i}`$. Bayes on this event gives

```math
 \Pr(S_i=1\mid S_{-i},Y)\le e^{0.02}\frac{13}{20}\lt\frac23.
```

For any output kernel $`p_i(Y)`$, pay $`\Pr(\bigcup_i H_i^c)=o(1)`$ once. On the remaining event enlarge the summand for each index to its own event before taking conditional expectations. This yields

```math
 \Pr(\mathrm{output}\in E_S)\le o(1)+\sum_i\mathbb E[p_i(Y)\mathbf1_{H_i}\mathbf1_{\{S_i=1\}}]\le\tfrac23+o(1).
```

The test set depends on the clean table but is fixed for each parameter before sampling records. The average marginal TV is at least $`0.83-2/3-o(1)\gt1/8`$, giving the worst-parameter conclusion.

## Scope and verification

For the upper bound the [product inverse](j20-value-dependent-sampling.md) `5364e1dd9` has induced sum norm at most $`((1+100/n)/(1-100/n))^n\le e^{300}`$. The expected empirical sum error is at most $`\sqrt{D/m}`$ by Cauchy. Taking the nearest probability vector in sum norm after inversion costs at most a factor two, canceled by the TV convention. Sampling from the result establishes the marginal upper bound by convexity.

The contrast to [the narrow range](j20-value-flat-sampling.md) `f1eaaab53` is a change from $`1/2\le P/U\le3/2`$ to $`4/25\le P/U\le16`$ at the same observation and error. The former admits a fixed power saving. Here even data-dependent selection fails to save one. As noted in the parent, [Canonne, Gouleakis and Rubinfeld v2, Definitions 3.1–3.3](https://arxiv.org/pdf/1504.06544v2#page=11) concern class repair. Returning a law inside the promised class would allow retaining the noisy law. The required target here is the particular clean law. No density threshold, learning result or priority assessment is part of this check.

[Python](j20-check-unbounded-draw.py) tests a simpler rank-one projection and whole-word replacement channel with exact integer likelihoods. At 2684 records the largest ordinary posterior among 12 multiplicities tested was below 0.537 and all repeats gave less than $`3.06\cdot10^{-11}`$. With a single noiseless hit it exceeded 0.83. This tests the small-slope hypothesis separately from the product model. [Lean](j20-check-unbounded-draw.lean) verifies the ninth-power and odds inequalities at trust zero on Lean 4.19.0 with propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The general probability and conditioning arguments are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-check-unbounded-draw.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-unbounded-draw.lean)
```
