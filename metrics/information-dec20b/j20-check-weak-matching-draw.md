# One draw with adaptive revisits to a weak matching

CHECK · `j20-check-weak-matching-draw` · 21 December 2026 UTC · start `35bd4e400`. **Confirmed the middle line of [VALUE (1), `d64c99951`](j20-value-weak-matching-sampler.md).** Exposure before review included the board statement, hidden matching detection and earlier sampling comparisons. I challenged changes of measure at path-dependent deletions, late revisits, missing ranks and transcript-selected outputs. My independent check replaces the chronological sum (5) by one product martingale. The upper check uses elimination by halves.

For $`n=3m`$ signs, let $F$ partition the sites into triples with fixed unknown signs $`\epsilon_e`$. Define $`\chi_e(x)=\prod_{i\in e}x_i`$. For $`b=n^{-1/4}`$ the target is
```math
 P(x)=2^{-n}\prod_{e\in F}(1+b\epsilon_e\chi_e(x)).
```
Each step chooses at most three sites before observing their values on a new independent word. Based on these replies and free randomness the sampler emits a word. Uniformly over parameters, marginal TV at most $`1/8`$ costs $`\Theta(n^3/b)=\Theta(n^{13/4})`$ words with a deterministic cap. Below this order by a vanishing ratio the worst TV tends to one.

## Worst path budget

Flag vertices independently with probability $`q=1-(1-b)^{1/3}\le b`$. Given the correct edges and signs at flagged vertices, merge duplicates and draw uniformly subject to the corresponding parity constraints. Fill all unused bits independently and fairly. Each triple is hit independently with probability $b$, so averaging over flags gives exactly $P$.

At a flagged vertex there are $`N=\binom{n-1}2`$ candidate triples, just one biased. At stage $`j\ge1`$ take $`\lceil32(j+1)/b^2\rceil`$ fresh observations per remaining candidate and keep the upper half by absolute mean product, rounding up. While the true edge survives, its probability of dropping below $`b/2`$ and each fair candidate's probability of reaching $`b/2`$ are individually at most $`2e^{-4(j+1)}`$. Conditional Markov bounds the chance of at least half the current field passing falsely by twice this. Summing the two failure bounds over stages costs less than $`1/3`$. The number tested at stage $j$ is at most $`2N/2^{j-1}`$ until one remains. The total is $`O(N/b^2)`$ on every path.

Validate the winner afresh using $`\lceil8\ln(16384n)/b^2\rceil`$ replies at threshold $`b/2`$, also reading its sign. Failure including erroneous rejection costs at most $`1/(8192n)`$. Repeat attempts upon rejection. Success probability per attempt is at least one half conditional on any history. Hence expected attempts before truncation are at most $`2nq`$. Cap at $`\lceil128nb\rceil`$ and default to uniform on overflow or inconsistency. The coupling to the ideal draw loses at most $`1/64+129/8192\lt1/8`$. This charges even the largest flag set and gives the claimed deterministic budget.

## Freeze statistics, continue likelihoods

Restrict the prior to three parts of size $m$, independent uniform permutations $`\pi,\sigma`$ specifying $`(i,\pi(i),\sigma(i))`$, and independent fair edge signs. Include all private randomness in the path, padding to cap $T$. Only the queried tripartite products $Y$ need be generated from the parameter. Other bits can be supplied by independent coins. Under a reference law $Q$ all products are fair. At every fixed path the conditional likelihood given the parameter is the product of $`1+b\epsilon_eY`$ on true queries. Choices introduce no further factors since they are functions of the past and coins.

Write $`a=\mathop{\mathrm{arctanh}}b`$ and freeze $`d_e=a\sum Y`$ at the first crossing of absolute value one in each cell, so $`|d_e|\le2`$ eventually. Let $S$ be the set of crossed cells. Use the parent's good event $G$ given by
```math
 \sum_e d_e^2\le B,\quad \max_{u,v,w\in\{0,\pm1\}^m}\left|\sum_{ijk}d_{ijk}u_iv_jw_k\right|\le B,\quad B=4m+a^2T+6a\sqrt{nT}.
```
Under the true experiment fix the parameter. True cells contribute at most $`4m`$. On fair cells the square increments before freezing have drift $`a^2`$ and centered absolute bound $`2a`$. For a fixed multilinear form the centered absolute bound is $a$. Predictability, Azuma and a union over $`3^n`$ forms give failure at most $`2e^{-9n/2}+2\cdot3^ne^{-18n}`$ for positive $T$. Zero queries are immediate. On $G$ there are at most $B$ crossed cells. When $`T=o(m^3/b)`$, $`B=o(bm^3)`$.

Given path and matching, the independent prior signs update independently by their full likelihoods, including all queries after crossing. The output $x$ is fixed by the path. Let $`s_e`$ sum every product observed at cell $e$ and put $`Z=\sum_{e\in F}\chi_e(x)\tanh(a s_e)`$. This is the posterior mean alignment. We bound the actual expectation of $`\mathbf1_G e^Z`$ by integrating under $Q$.

### Two normalization factors

At a fixed path specify $`J=F\cap S`$ of size $h$. Intersections of incompatible triples contribute zero. The fraction of prior permutation pairs containing feasible $J$ is $`1/(m)_h^2`$ with $`(m)_h=m!/(m-h)!`$. Before weighting by likelihood and imposing exact intersection, the remainder ranges uniformly over two independent bijections on size $`r=m-h`$. For each uncrossed cell its sign-averaged likelihood times its alignment factor is bounded by
```math
 A_e=\cosh(d_e)\exp(\chi_e(x)\tanh d_e).
```
This drops a factor $`(1-b^2)^{t_e/2}\le1`$ for $`t_e`$ visits. Set crossed entries in the residual array to the same positive expression **in place of zero**, since exact intersection excluded them. This never substitutes a frozen likelihood for a full crossed likelihood.

[Carlen, Lieb and Loss v1, Theorem 1.1 and (1.4)](https://arxiv.org/pdf/math/0508096v1#page=1) bound a permutation average by the product of row root mean squares after transposing. At fixed first bijection use the matrix with rows $`A_{i,\pi(i),k}`$. The second application uses $`C_{ij}=(r^{-1}\sum_k A_{ijk}^2)^{1/2}`$. For $`r\ge1`$ this gives
```math
 \mathbb E_{\pi,\sigma}\prod_i A_{i,\pi(i),\sigma(i)} \le \prod_i\left(r^{-2}\sum_{j,k} A_{ijk}^2\right)^{1/2}.
```
Taylor on the compact interval gives $`A_e^2\le1+2\chi_e(x)d_e+C d_e^2`$ and $`A_e\le e^3`$. For $`r\ge m/2`$, use $`\ln t\le t-1`$ and zero the output vectors on the deleted coordinates. The log of the bound is at most $`(2+C)B/(2r^2)`$ on $G$. This holds for any output selected by the path. For $`h\gt m/2`$, even the crude bound has log at most $`3m\le6h`$, including the empty product. Thus a single bound for the residual is $`\exp(C'B/m^2+6h)`$.

### One product for all crossing sets

For each crossed cell define
```math
 L_e=\tfrac12\sum_{s=\pm1}\prod_{\text{visits strictly after crossing}}(1+bsY).
```
Each signed likelihood through the crossing is bounded by $`e^2`$ since the overshoot is at most $a$. Its alignment factor is at most $e$. The full signed average times alignment is therefore at most $`e^3 L_e`$. The same sign persists through all later visits.

Use $`(m)_h\ge(m/e)^h`$ by comparing geometric means to all $m$ factors. Put $`\lambda=e^{11}/m^2`$. Combining prior fraction, residual and crossed costs and summing also over infeasible subsets bounds the pathwise integrand on $G$ by
```math
 e^{C'B/m^2}\sum_{J\subseteq S}\prod_{e\in J}\lambda L_e =e^{C'B/m^2}\prod_{e\in S}(1+\lambda L_e).
```
Under $Q$ the running product of $`(1+\lambda L_e)/(1+\lambda)`$ over crossed cells is a mean-one martingale. A new factor enters as one, even though entry depends on the reply. Any subsequent revisit changes just one existing factor, with unchanged conditional mean by fair averaging of each signed likelihood. The decision to revisit is predictable. This covers skipped ranks, simultaneous incompatible candidate edges and arbitrary returns. On $G$ pay at most $`(1+\lambda)^B`$ for the normalization, then drop $G$ from the nonnegative normalized expectation. Hence
```math
 \mathbb E[\mathbf1_G e^Z]\le\exp((C'+e^{11})B/m^2)=\exp(o(bm)).
```
This proves (2) directly. In the parent's (5), averaging signs against the fair post-crossing processes is also valid since every unavailable rank has empty likelihood until entry. The posterior permutations themselves need never be independent.

By Markov, $`Z\ge bm/4`$ has probability tending to zero. Test the output by requiring alignment $`\sum_{e\in F}\epsilon_e\chi_e(x)\ge bm/2`$. Under the target its failure probability is at most $`e^{-mb^2/8}`$. Under the prior experiment conditional on matching and path with low $Z$, the independent posterior signs pass with probability at most $`e^{-mb^2/32}`$. Averaging the parameter-specific test gaps lower bounds worst marginal TV by a quantity tending to one. This argument applies on any subsequence of vanishing budget ratio.

## Scope and checks

The permanent step is a direct application of the published inequality. The additional cost calculation combines it with adaptive path likelihoods to test a single emitted word. [Earlier detection check](j20-check-hidden-matching.md) and [reusable recovery](j20-synth-matching-recovery-prior.md) have different success criteria. This review establishes the sampling step alone with unknown signs. No priority finding or extension to known signs follows. Archive searches included hidden matching and normalized permanent.

[Python](j20-check-weak-matching-draw.py) tests 4,096 fair paths at $`b=1/2`$ with up to four crossed cells, including incompatible ones, and 3,496 paths with a delayed revisit. It checks both normalization factors on integer arrays after deletion. At test weight $`3/7`$ the exact normalized process has mean one, whereas maximizing the post-crossing sign in hindsight yields $`81914083/65536000`$. [Lean](j20-check-weak-matching-draw.lean) verifies the subset normalization, entry, predictable update and large-deletion arithmetic at trust zero with `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean also replayed. The probabilistic and asymptotic arguments are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-weak-matching-draw.py
p="$PWD/metrics/information-dec20b/j20-check-weak-matching-draw.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
