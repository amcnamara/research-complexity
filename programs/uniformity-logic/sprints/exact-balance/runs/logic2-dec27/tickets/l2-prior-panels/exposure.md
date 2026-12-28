# What regular monotone panels must spend

PRIOR · [decision](../../../../../../OBLIGATIONS.md) · adverse test for importing a code

A **panel** here means one map in [CLOCK's comparison (1)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md). Write $`N=2^n`$, $`q=2^b`$, and take $`b=\lceil\tau n\rceil`$ with $`0\lt\tau\le1/128`$ as in [the application (8)–(12)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md). A family of $M$ panels has $N$ Boolean rows each, all monotone in the same $N$ input bits. For each pair at distance at least $`1/q`$ some panel must separate them at relative Hamming distance at least $`\delta`$, a fixed positive constant ($`2^{-32}`$ there). Write $`\Delta`$ for relative distance. A panel need only work for some pairs. All panels are fixed before either input is known.

Two necessary costs follow. First, even on nested supports the number of panels must be at least $`\delta q`$. Second, under the given exposure and address bounds, equal-weight exchanges alone force **at least $`\delta qN/8`$ rows across the family depending on at least $`(\delta q/8)^2`$ distinct names each**, for all sufficiently large $n$. Thus the sum of the numbers of variables read, with one count per distinct name per row, is at least $`\delta^3 q^3 N/512`$. This gives a direct size check when importing a code from the literature. CLOCK allows up to $`q^4`$ leaves per row and many more panels. These bounds are consistent with its parameters.

## One metric versus separate reports

This first test adapts [Buresh-Oppenheim, Kabanets and Santhanam, Theorem 1, pp. 6–7](https://www2.cs.sfu.ca/~kabanets/papers/NPAmp.pdf#page=6). Use $q+1$ nested supports $`X_i`$ with $`iN/q`$ ones. Each row can rise at most once. In a given panel $F$,

```math
 \sum_{i=1}^q\Delta(F(X_{i-1}),F(X_i))\le 1 .
```

Summing over panels gives $`M\ge\delta q`$, or at least $`\log_2 q+\log_2\delta`$ bits for a fixed-length address. The same telescoping bound holds for any fixed probability mixture of panels, so some adjacent pair has **mean** distance at most $`1/q`$. A constant mean bound for every far pair would suffice for the maximum bound. This much stronger premise is impossible here. An average over random **pairs** does not guarantee the required worst pair either.

This distinction affects recovery. Use every second support to get a pair at distance $`2/q`$ with mean image distance at most $`2/q`$. Reporting all images of the first is compatible with the second under a single aggregate corruption allowance of $`2/q`$. No word is strictly within $`1/q`$ of both. The count uses ordinary weighted Hamming costs. It does not give an allowed error pattern for **separate** budgets on every panel of a separating family. Conversely, all separate budgets imply an aggregate budget without assuming a common set of erroneous rows.

For comparable inputs the image distance equals the increase in the fraction of ones. If that fraction is fixed independently of the input in each panel, even allowing different constants across panels, every row is constant. Even if the mean over a uniform input of each weight is prescribed to be the same across panels, the second test below obstructs separation when the common mean changes too slowly. An output balanced on an input **slice** alone is compatible with separation on that slice.

## Equal-weight exchanges force many large rows

Use at most $`2^{20b+O(\log^2(n+2))}`$ panels with at most $`q^4`$ dependencies per row. Dependence counts distinct inputs on which a row is a nonconstant function with the others fixed appropriately. An available upper bound on these sets, such as syntactic leaf lists, suffices for the following **exposure assumption**. In each panel any set of at most $`N/q^5`$ inputs touches at most $`\delta N/4`$ rows, eventually. It is enough to have this property for the sets chosen just below. The permutation property of (1) gives the stronger bound $`N/q`$ touched rows. For that property even multiple reads at different places count against at most $`q^4`$ visits per input. The weaker assumption allows irregular exposure. The assumption is uniform over sets of this size. A guarantee only on one known list of near labels would require checking the truncation step.

**Truncation.** For analysis only, erase the rows touched by the $`N/q^5`$ most exposed inputs in each panel, setting them to constant zero. The counts are integral for large $n$. The total incidence in a panel is at most $`Nq^4`$. Thus every remaining input touches at most $`q^9`$ retained rows, and the loss in any individual panel distance is at most $`\delta/4`$. The erased sets are chosen once per panel, independently of the test pair.

**Test distribution.** Let $`a=N/(2q)`$ and $`N/4+a\le w\le3N/4-a`$. Choose a uniform permutation of a pair of strings of weight $w$ whose supports intersect in $w-a$ positions. Their distance is exactly $`1/q`$. The intersection and union are uniform on their respective slices. The same permutation is used for all panels. Let $`Z_F`$ denote the distance of the two truncated images. A transposition changes the pair at at most two input positions and changes $`Z_F`$ by at most $`2q^9/N`$. Hence

```math
 \Pr[ Z_F-\mathbb E Z_F\ge\delta/4 ]
 \le \exp\!\left(-\frac{\delta^2N}{128q^{18}}\right).
```

For completeness, reveal the permutation one entry at a time. Two choices of next value have completions paired by a single swap. The conditional expectation martingale therefore has each difference bounded in absolute value by $`c=2q^9/N`$. For a centered difference in $`[-c,c]`$, convexity bounds its conditional exponential moment by $`\cosh(\lambda c)\le\exp(\lambda^2 c^2/2)`$. Multiply the conditional bounds successively and use Markov's inequality with $`\lambda=(\delta/4)/(Nc^2)`$. This is the bounded-differences argument of [Azuma, 1967](https://doi.org/10.2748/tmj/1178243286). Direct exposure at most $`q^4`$ would replace $`q^{18}`$ by $`q^8`$.

Since $`q^{18}\log(M+1)=o(N)`$, a union bound gives a test pair on which **all** truncated distances are at most their means plus $`\delta/4`$. Some original panel separates this pair. For that panel the expected truncated distance is at least $`\delta/2`$. The choice can depend on $w$. Thus averaging over equal-weight exchanges is necessary here after paying for concentration. This conclusion uses the small exposure and the limited address space.

**Width of the change in density.** Let $`\mu_j(f)`$ be the mean of one monotone row $f$ on the uniform slice of weight $j$. Pointwise, its disagreement on the two supports is at most its increase from their intersection to their union. The expected disagreement is therefore bounded by

```math
 \mu_{w+a}(f)-\mu_{w-a}(f).
```

For a row on $`t\le N/2`$ names this jump is at most $`2\sqrt{t}/q`$. Here is an exact finite derivation. In a uniform set of size $j+1$ from $N+1$ names use the extra membership bit $B$ and let $H$ count the selected names among the $t$ dependencies of $f$. Put $A=N+1-t$, $`p=(j+1)/(N+1)`$ and $`P=p(1-p)`$. Given the bits of those $t$ names the conditional mean of $B$ is $`(j+1-H)/A`$. On the other hand the mean of $f$ conditional on $B=0$ is $`\mu_{j+1}(f)`$ and that conditional on $B=1$ is $`\mu_j(f)`$. Comparing the two formulas for the covariance with $B$ gives

```math
 \mathrm{Cov}(H,f)=A P\,(\mu_{j+1}(f)-\mu_j(f)).
```

Each of the $t$ bits has variance $P$ and two distinct bits have covariance $`-P/N`$ by sampling without replacement. Consequently $`\mathrm{Var}(H)=tPA/N`$. Cauchy–Schwarz and $`\mathrm{Var}(f)\le1/4`$ give $`4N(APd)^2\le tAP`$ for $`d=\mu_{j+1}(f)-\mu_j(f)`$. Here $`P\ge1/8`$ and $`A\ge N/2`$, hence $`N^2d^2\le4t`$. Sum over the $`2a=N/q`$ unit steps to obtain the claimed jump. All these expectations use an actual finite distribution of **test strings**. No assumption about the distribution of a machine's truth bits enters.

**Sum over densities.** In the chosen panel, rows with $`t\lt(\delta q/8)^2`$ contribute at most $`\delta/4`$ in total after division by $N$. Therefore its large retained rows alone supply a normalized increase of at least $`\delta/4`$ on this interval. This argument also applies at $`w=N/2`$. Now take the $`q/2`$ consecutive intervals of width $2a$ partitioning $`[N/4,3N/4]`$, using their integer midpoints as $w$. For each interval sum the normalized large-row increase over all panels. The sum is at least $`\delta/4`$, since no increment is negative. In the other order of summation each large retained row contributes at most $`1/N`$ across all intervals. This proves the stated row count and total dependence bound. In particular at least $`\delta q/8`$ panels must have a large retained row. A common per-panel density profile would have to increase by $`\delta/4`$ on **each** interval, which eventually exceeds its range.

## Interpretation and tests

The test extends the single-encoding exchange argument in [Gopalan and Guruswami, Lemmas 17–18](https://www.cs.cmu.edu/~venkatg/pubs/papers/det-NP-journal.pdf#page=18). Those lemmas charge the size of a positive certificate. A row can have short certificates but many dependencies. Our square-root estimate concerns the latter. Compare [Mossel and O'Donnell, Proposition 1 and (4)](https://www.cs.cmu.edu/~odonnell/papers/monotone.pdf#page=3) for the monotone influence bound on the ordinary cube. The slice covariance calculation, simultaneous choice through concentration, allowance for a small exceptional set and telescoping charge across panels are deductions here. Priority is open.

[Exposure.lean](Exposure.lean) checks the rational slope estimate, the three error charges, the change of summation and the final resource inequality given their inputs. [exchange.py](exchange.py) checks 6,698 slope and covariance cases over monotone functions on up to four names. It also tests 120,960 permutations for a fixed eight-row panel at three slice weights, including the balanced slice, and a weighted chain with five panels. Run `python3 -B exchange.py` here. The concentration argument and the passage from dependencies to CLOCK costs are by hand. The examples only test the representation, even at a size selected by an easy arithmetic rule.
