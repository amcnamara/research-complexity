# What changes if the coefficient varies?

Write $`\gamma_N`$ for required pointwise signed advantage and $`a_N=\gamma_N N/\log_2 N`$ for its coefficient. Use [the source classes and conventions](universal.md#decision) with $`0\lt\gamma_N\le1`$. A polynomial degree is always independent of length. Unless specified otherwise there is no uniformity or computability assumption on a sequence of targets.

## On one given sequence of bits

Suppose first that $`1/\gamma_N`$ is polynomial. Set $`W=\lfloor 1/\gamma_N\rfloor`$. The following bounds use [the sampled score and one-NOT implementation](calibration.md) directly.

* A polynomial-mean law gives polynomial positive cuts of width at most $W+1$. Indeed $`\gamma_N-1/(W+2)\gt1/((W+1)(W+2))`$. Use that inverse-polynomial gap in the sampling argument with crossing $1/(W+2)$. This uses the score calculation for arbitrary integer crossings, prior to rounding the number of records up to a power of two.
* Thus there is an exact circuit with at most $`\lceil\log_2(W+2)\rceil`$ NOTs. Conversely any exact target with budget $q$ and $`2^q`$ polynomial gives a one-NOT internal solution with $q+1$ fair bits and advantage $`2^{-q}`$ by (2). For a positive target just use that target.
* One can also avoid power-of-two rounding of the rank range. A score of width at most $W+1$ gives an internal one-NOT law with advantage at least $1/(W+2)$ with logarithmically many fair inputs. Take a power of two $`H\ge2(W+1)(W+2)`$ as small as possible, and the largest even $`w\le H/(W+1)`$. Then $`w/H\gt 1/(W+1)-2/H\ge 1/(W+2)`$. This loses at most $`2\gamma_N^2`$ in signed advantage. Thus the leading coefficient is preserved for vanishing advantage, up to relative error tending to zero.

**When the threshold itself must be met.** If $`\gamma_N-1/(W+1)`$ is bounded below by an inverse polynomial, the sampled width is at most $W$. This hypothesis holds for a rational with polynomial denominator, including any fixed positive rational times $`\lfloor\log_2 N\rfloor/N`$. The [supervisor's positive fair-input correction](https://github.com/amcnamara/research-complexity/blob/dabc78c709af6f74a0fba0d04d528ee5d9b83064/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-063558-fair.md#from-positive-cuts-to-fair-inputs) then gives **at least** $1/W$ at one NOT for increasing answers, using $`2(N+1)+\lceil\log_2(32W)\rceil`$ fair inputs for $`W\gt1`$. This invokes the correction candidate with $b=1$ on a combined positive DAG for all cuts. At width at most one decode exactly. This sharper statement depends on that separate construction. If $`\gamma_N`$ is dyadic with polynomial denominator, (2) already suffices at **twice** its reduced denominator $`H_0`$, since $`2H_0\gamma_N`$ is even and $`W\gamma_N\le1`$. No analogous exact-threshold conclusion is inferred here for arbitrary real schedules arbitrarily close to a crossing. The class-level equivalence for arbitrary fixed real coefficients in [the universal result](universal.md) has no such slack premise.

## The scale for an unbounded saving

At a single length an external guarantee with $`N\gamma_N\ge1`$ and mean size $s$ gives a polynomial in $N,s+1$ with NOT count at most

```math
\left\lceil\log_2(2/\gamma_N+1)\right\rceil
\ \le\ \log_2 N-\log_2(N\gamma_N)+O(1). \qquad (10)
```

Simply retain half the empirical advantage, then bisect. Conversely from an exact circuit with at most $`L+1-d_N`$ NOTs, where $`L=\lfloor\log_2 N\rfloor`$, the internal construction gives $`N\gamma_N\ge2^{d_N-1}`$ with at most $`L+2-d_N`$ coins. These deductions use the same function. A bounded $`N\gamma_N`$ needs no new idea for universal upper bounds. The ordinary weight score and fixed savings from [Kardeş, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) cover every such fixed factor eventually.

In particular **the universal unbounded-saving question is equivalent to some guarantee with $`N\gamma_N\to\infty`$**. It suffices even to start on one $`V_{a,k}`$ at $`a\gt1`$, with a fixed polynomial mean bound. Indeed for $`N=m^b`$ in [(7)](universal.md#transferring-the-advantage-directly), the smaller bit has polynomial positive cuts with width $o(m)$. Bisection gives $`\log_2 m-\omega(1)`$ NOTs. A guarantee with $`a_N\to0`$ but $`N\gamma_N\to\infty`$ would therefore change the unbounded-saving decision. The bound (10) need not reach a fixed margin in that range. At the other end, $`\liminf a_N\gt0`$ supplies the fixed-margin conclusion directly by (7).

Even if every nonuniform source family separately has its own degree and its own divergent rate, a common degree and some common divergent lower rate exist on each fixed source class. To see this in the random model, for each integer degree $B$ take the worst bit at each length for the supremal $`N\gamma`$ achievable at cost $`N^B`$. If none of these sequences tends to infinity, each $B$ has a constant bound on infinitely many lengths. Visit each degree infinitely often, always choosing a later such length and a bad bit. On this family no fixed degree gives divergence. Conversely, with a diverging worst-case supremum use half its value, so attainment is unnecessary. The same diagonal works for the number of NOTs saved. It uses arbitrary nonuniform families.

## A single conditional control against coefficient drift

Take [the reviewed margin family](https://github.com/amcnamara/research-complexity/blob/3556959265758eadf9f1b580efc1b26075629f50/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md) with any fixed baseline degree $`a\gt1`$. Its premise is the existence of total increasing seeds at every sufficiently large length with a common ordinary polynomial degree and a common positive exponential lower bound on monotone size. No randomized hardness assumption is used. The review controls exact budgets. The following application to the random models is a deduction. [The fourth-hour comparison](https://github.com/amcnamara/research-complexity/blob/dab3055f048090b2f44b79aaf80ba29b4f49f4b7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-cost.md) already gives the external tradeoff on its explicit family, and [the fair comparison](https://github.com/amcnamara/research-complexity/blob/dab3055f048090b2f44b79aaf80ba29b4f49f4b7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-083558-fair.md) deals with varying tapes there.

Use the reviewed family before choosing coefficients. It is essential throughout and its $`p_0`$ source eventually belongs to every $`V_{a,k}`$ with that degree and fixed $k$. Each fixed $`p_c`$ has a polynomial exact solution. Hence for every **bounded** sequence $`a_N`$ there is one polynomial internal one-NOT solution family meeting the requirement with $`p_0+O(1)`$ fair inputs.

For each proposed mean exponent $`B\ge1`$ choose a **fixed** nonnegative $`c_B`$ for which the reviewed exact lower exceeds $`N^{B+7}`$ eventually. A law at some such length with signed advantage at least $`2/K_{c_B}`$ gives, by (3) with gap $`1/K_{c_B}`$, an exact $`p_{c_B}`$ circuit of size $`O(N^{B+3}+N^6)`$ since $`K_{c_B}\le N`$. This is impossible at every sufficiently large length. By (6) we have for all those lengths

```math
\sup_{\text{mean size}\,\le N^B}\frac{N\gamma}{\log_2 N}\ \le\ 2^{c_B+2}, \qquad (11)
```

where the supremum is over pointwise external one-NOT laws for that bit. Therefore unbounded coefficients along a subsequence defeat **every single polynomial** as an eventual guarantee. If $`a_N\to\infty`$, the minimum cost exceeds every fixed power eventually. Oscillation with a bounded subsequence need not give eventual domination. Even the bounded side with an arbitrarily large fixed coefficient precludes demanding one polynomial degree uniform in all coefficients on this family.

This is why a lower bound excluding one coefficient chosen **after** the target exponent does not decide HOST's question. A lower bound against all exponents at **one fixed** coefficient would.
