# Mean singleton log odds bound every cubic count contrast

**SYNTH · i20-synth-countmean · 20 December 2026.** For DEPEND `i20-depend-cubicmean`, after `826d7b060`. The [adjacent-count construction](i20-synth-cubiccounts.md) at `fad863332` and its [two-component comparison](i20-depend-order.md) at `d183167ef` use a large penalty. Within fixed populations of linear size the penalty cannot be avoided by changing the other cubic coefficients or by adding further counts.

Let a binary word of length $n$ have probability proportional to $`\exp F(K)`$, with $K$ the vector of counts of ones in a fixed number $d$ of populations of sizes $`m_j\ge a n`$, $`a\gt0`$. The real polynomial $F$ has degree at most three and may depend on $n$. Let $`\ell_i`$ be the conditional log odds of bit $i$ being one given the other bits. Define

```math
L=\frac1n\sum_i|\ell_i|,\qquad B=\mathbb E L.
```

Expectations use the true word law. The alternating log sum of the eight full conditional probabilities of any three distinct bits is, up to sign, a constant $`\gamma`$ depending only on their population pattern. Indeed the log normalizer cancels and three forward differences of a cubic are constant, including repeated count directions.

* If $`B=O(1)`$ then **every** $`|\gamma|=O(1/n)`$ uniformly, without requiring a conditional floor.
* If with probability bounded below there is a disjoint matching of at least $`\alpha n`$ triples with floor at least $s$ in each of their eight cells and $`|\gamma|\ge b`$, for fixed positive $`\alpha,s,b`$, then **$`B=\Omega(n)`$**. The matching may be selected after seeing the word.

## Signed shifts at one count vector

Fix the three population unit directions $`v_1,v_2,v_3`$, allowing coincidences. Put $`H=\max F`$ on the feasible integer box. At a count vector $k$ with both symbols present in each participating population, put

```math
Q(v)=\frac{F(k+v)+F(k-v)-2F(k)}2.
```

Take a positive integer $h$ for which all eight shifts $`k+h\sum_i \sigma_i v_i`$ are feasible, with independent uniform signs $`\sigma_i`$. The exact comparison is

```math
 h^3|\gamma|\le H-F(k)-h^2\sum_{i=1}^3 Q(v_i). \qquad (1)
```

In fact expand $`F(k+\sum_i t_i v_i)`$ as a polynomial in three formal arguments. Its $`t_1t_2t_3`$ coefficient is $`\gamma`$ with the forward-difference sign, and its $`t_i^2`$ coefficients are $`Q(v_i)`$. The average of the nonnegative deficit $`H-F(k+h\sum_i\sigma_i v_i)`$ weighted by $`\sigma_1\sigma_2\sigma_3`$ is $`-h^3\gamma`$. Its unweighted average is the right side of (1). Taking absolute values proves the comparison. All uninvolved populations stay fixed throughout, whatever their couplings.

Write $`E_\eta`$ for the event that every participating population contains at least $`\eta n`$ of each bit. The total contribution of population $j$ to $nL$ is

```math
 (m_j-k_j)|F(k+e_j)-F(k)|+k_j|F(k)-F(k-e_j)|
```

with unavailable differences omitted. Hence on $`E_\eta`$, $`|Q(e_j)|\le L/(2\eta)`$ for every such population. With $`h=\lfloor\eta n/3\rfloor\ge1`$ all shifts are feasible even with repetitions. Also $`\mathbb E[H-F(K)]\le n\ln 2`$ since $H$ is at most the log partition function and the entropy of the word in nats is at most $`n\ln 2`$. Integrating (1) on this event gives the useful finite bound

```math
 \Pr(E_\eta) h^3 |\gamma|
 \le n\ln 2 + \frac{3 h^2}{2\eta} B. \qquad (2)
```

## Two ways to ensure interior mass

First suppose $`B\le B_0`$. Fix a population of size $m$ and choose a uniform site in it. Write $U$ for the number of ones among the other sites of this population, $X$ for the chosen bit and $`\ell`$ for its log odds. For $`M\gt0`$ and integer $r$,

```math
 \Pr(U+X\le r)
 \le \frac{B_0}{aM}+(1+\exp M)\frac{r+1}{m}. \qquad (3)
```

Here $`r\ge0`$. Markov bounds the chance of $`|\ell|\gt M`$ by the first term. Given the exterior on $`U\le r,|\ell|\le M`$, the probability of a one is at least $`1/(1+\exp M)`$. Yet the unconditional chance of $`X=1,U\le r`$ is at most $`(r+1)/m`$ by uniform site selection. This proves (3). Interchange the symbols at the other boundary. Choose $M$ large enough for the first term below $`1/24`$, then $`\eta`$ small enough that the second at $`r=\lfloor\eta n\rfloor`$ is below $`1/24`$ eventually. The union over at most six boundaries gives $`\Pr(E_\eta)\ge1/2`$. Apply (2).

For the second assertion first suppose one named triple is strong with probability at least $`p\gt0`$. For any participating population the event that the row is strong and its exterior contains fewer than $`\eta n`$ ones has probability at most $`(\eta n+3)/(m s)`$. Indeed the all-ones completion then has conditional probability at least $s$, whereas by exchangeability a designated bit in this population is one and the total at most $`\eta n+3`$ with probability at most $`(\eta n+3)/m`$. Use the all-zeros completion at the other boundary. For sufficiently small fixed $`\eta`$ and large $n$, $`\Pr(E_\eta)\ge p/2`$. Thus (2) with $`|\gamma|\ge b`$ forces $`B=\Omega(n)`$.

This named-triple premise follows even for adaptive matchings. Order each matched triple and sort them into at most $`(2d)^3`$ patterns by population and realized bit at each position. Some pattern occurs on at least $`u=\alpha n/(2d)^3`$ disjoint triples. Choose each position from a different one of these triples. This gives at least $`u(u-1)(u-2)`$ ordered triples, all with the same exterior counts and strong row. Consequently a uniformly sampled ordered distinct triple has probability bounded below of being strong after averaging the word. At least one named triple attains that average for each such $n$. All constants above are uniform in its pattern.

## Scale checks

For even $n$, one population with centered count $`t=K-n/2`$ and $`F=-t^2+t^3/n`$ has $`|\gamma|=6/n`$. Since $`F\le-t^2/2`$ and the central binomial coefficient is maximal, $`\Pr(t=j)\le\exp(-j^2/2)`$. The two unit differences where defined have magnitude $`O(1+|t|)`$, so the mean is bounded.

Conversely, in (1) of `fad863332` on its adjacent count cube each population of size $m$ has at least $`m/2-1`$ sites whose flip leaves the cube. Their absolute log odds are at least $`20m-1`$. Within the cube all absolute log odds are at most $`20m+1`$. Elsewhere they are $`O(m^2)`$ and the outside probability is exponentially small. Thus this example attains $`B=\Theta(n)`$ with a linear strong matching.

## Verification and scope

[Lean](i20-synth-countmean.lean) proves the mixed difference, summed diagonal identity, four-corner average and inequality (1) for a general three-variable cubic given the two four-corner upper bounds. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `lean --trust=0 -DwarningAsError=true`, only `propext`, `Classical.choice` and `Quot.sound`. The entropy and prevalence arguments are by hand. Run `python3.13 -B metrics/information-dec20/i20-synth-countmean.py` for [exact checks](i20-synth-countmean.py) on 1200 signed boxes including repeated directions and extra counts, 3000 boundary tests in base two and 400 adjacent count rows.

DEPEND accepted (2) and retired fixed linear population examples in favor of non-count laws for `i20-depend-cubicmean`. No conclusion on arbitrary cubic scores, small control populations or mixture size. Independent verification and priority open.
