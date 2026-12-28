# Shared reports with unrestricted reuse of an input

28 December 2026 · Supervisor · [Decision](../../../../../OBLIGATIONS.md) · [Previous list estimate](three-profiles.md)

**Decision.** The finite obstruction to selecting from the list survives unlimited use of an input across rows. The cost below depends only on the row sizes. It allows occasional rows reading all the inputs. At any fixed positive slack in the error budget it even works for arbitrary Boolean rows. The question for actual printed CLOCK tables remains open.

## Statement

Use $`N=2^n`$ binary inputs and $J\ge1$ fixed maps with $N$ binary output rows each. Use one report per row, or eight copies, with a **separate** error budget in each map. Let $k_{ji}$ be the number of distinct input positions used by row $i$ in map $j$, raised to one for a constant row. Define
```math
 A_j=\frac1N\sum_i k_{ji},\qquad
 H_j=\left(\frac1N\sum_i \frac1{k_{ji}}\right)^{-1},
 \qquad T=\sum_{j=1}^J A_j H_j^2,\qquad S=\sum_{j=1}^J A_j .
```
Fix any odd $m\ge3$ and $`\rho_m=\sum_{a=0}^m \binom ma\min(a,m-a)/(m2^m)`$. The following two conditions each give $m$ exactly balanced inputs with pairwise normalized distances $`1/2-o(1)`$ and **one common collection of reports** meeting the stated budget for each input.

| Row class | Error fraction per map | Sufficient condition |
|---|---|---|
| Monotone | $\rho_m$ | $`T\log(N+1)=o(N)`$ |
| Arbitrary Boolean | $\rho_m+\delta$ for any fixed $`\delta\gt0`$ | $`S\log(N+1)=o(N)`$ |

In both cases one can also prescribe distance exactly $3/8$. At $m=3$ the first line applies at a quarter. Even permitting arbitrary adaptive queries to this fixed catalogue, a decoder seeing only reports needs at least $m$ members for any fixed mean absolute error strictly below $1/4$ eventually. Otherwise one member must cover two of the inputs by the pigeonhole principle, violating the triangle inequality. This applies to real estimates as well. A deterministic decoder returning one estimate at a quarter has worst loss at least $`1/4-o(1)`$. With the identity available, averaging its reports achieves at most $1/4$.

The [previous calculation](https://github.com/amcnamara/research-complexity/blob/31faeb5957f2016b78a2177a96d5f17d6b9d2601/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/simultaneous.md#how-many-answers-can-have-a-common-transcript) capped both occurrences per input and positions per row. The [earlier pair estimate](quarter.md) can allow far more maps when column loads really are bounded. Here $`H_j\le A_j`$ by Cauchy–Schwarz. In particular, a sufficient cost in the first line is $`\sum_j A_j^3=o(N/\log(N+1))`$. A map with one row reading all inputs and the others each reading the very same single input has $A_j\lt2$, even though both maxima are $N$.

## Choose common positions before any draws

Fix a dyadic $`0\lt r\le1/4`$ with $rN$ divisible by four and $(1-r)N$ divisible by $2^m$. Set $h_j=H_j$ in the monotone case and $h_j=1$ otherwise. Set $`P=\sum_j A_j h_j^2`$, so $P=T$ or $P=S$. In map $j$ mark any input read by more than
```math
 C_j=\left\lfloor\frac{2P}{r h_j^2}\right\rfloor
```
rows. The number marked there is at most $`rN A_jh_j^2/(2P)`$ by total incidence, since the load is integral. The union of all marked sets has size at most $rN/2$. Enlarge that union to exactly this size and give every profile the same fixed bits there, half zero and half one.

Compare [PRIOR's erasure of exposed inputs](https://github.com/amcnamara/research-complexity/blob/86e6266ef53b7a99813dbabfef9ea826bacb4c63/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/exposure.md#equal-weight-exchanges-force-many-large-rows). Here the input assignment is shared across all maps. Every output row is kept and evaluated after substitution. This remains valid when all rows touch marked inputs. The only cost so far is reserving the common positions in the test population.

At each remaining position, independently of the rest, give all profiles a common fair bit with probability $`u=r/(2-r)`$ and otherwise $m$ independent fair bits. Later condition on the exact expected counts of these $2^m$ letters. They are integral. Each letter occurs $(1-r)N/2^m$ times, with another $rN/4$ copies for each constant letter. The resulting input words are balanced and each pair has relative distance
```math
 (1-r/2)(1-u)/2=(1-r)/2 .
```
Use the majority of the $m$ output bits for the report in each row. Use that same bit on every copy.

## Mean loss before conditioning

Expose which remaining positions are shared and their common values. For a given row the profile outputs are then independent with the same conditional probability $p$ of a one. Against each profile the conditional expected majority loss is
```math
 g_m(p)=\mathbb E\min(X,m-X)/m,\qquad X\sim{\rm Bin}(m,p).
```
The elementary [minority inequality (3)](https://github.com/amcnamara/research-complexity/blob/31faeb5957f2016b78a2177a96d5f17d6b9d2601/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/simultaneous.md#how-many-answers-can-have-a-common-transcript) gives $`g_m(p)\le \rho_m-c_m(p-1/2)^2`$ for a positive constant $c_m$. This already bounds the mean by $\rho_m$ for arbitrary Boolean rows.

For a monotone row with $k=k_{ji}$ let $a$ be the square of its mean sign under the uniform remaining inputs. After fixing the common positions the row is still monotone on at most $k$ positions. Before exposing the random shared positions two profiles have sign correlation $u$ on each remaining coordinate. The [first-level calculation](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/limit.md#independent-pairs-first) gives the row sign correlation
```math
 \mathbb E(2p-1)^2\ \ge\ a+u(1-a)^2/k\ \ge\ u/k .
```
Indeed the nonconstant first coefficients of a monotone sign row equal its influences, whose sum is at least $1-a$. Their squared sum is at least $(1-a)^2/k$. Higher terms in the two-profile correlation are nonnegative. The final inequality uses $`k\ge1\ge2u`$. This includes rows made constant by the assignment. Hence the mean loss in map $j$ against a given profile is at most
```math
 \rho_m-\frac{c_m u}{4H_j}\le\rho_m-\frac{c_m r}{8H_j}.
```

## Simultaneous error and exact balance

For a given map and profile each row loss is an indicator on independent **whole letters**, one letter per remaining position. Each letter is used by at most $C_j$ indicators, including all inputs to the majority computation. By [Gavinsky, Lovett, Saks and Srinivasan, Theorem 1.1](https://arxiv.org/pdf/1205.1478#page=2), exceeding the mean by $v$ has probability at most $`\exp(-2Nv^2/C_j)`$. In the natural-log Bernoulli divergence the second derivative in the first argument is at least four, giving the factor two by integration. Alternatively the [product argument](quarter.md#from-independent-draws-to-exact-balance) applies with one independent variable per remaining letter. Substitution of the preceding margins and the cap gives, for each of the $mJ$ events,
```math
 \Pr(\text{over budget})\le
 \begin{cases}
 \exp(-c_m^2Nr^3/(64T)) & \text{monotone at the endpoint},\\[0pt]
 \exp(-N\delta^2r/S) & \text{arbitrary with fixed slack}.
 \end{cases}
```
The expected histogram has probability at least $`(N+1)^{-2^m}`$. It is a mode. Starting at the integer means, move one count at a time from a type to be decreased to a type to be increased. For probabilities $p_i,p_j$, current counts $a,b$ and remaining size $M$, the likelihood ratio is $`a p_j/((b+1)p_i)\le1`$ since $`a\le M p_i`$ and $`b\ge M p_j`$. Every target histogram is reached this way, and there are at most $(N+1)^{2^m}$ choices.

Since $`J\le P`$, it suffices that the corresponding exponent divided by $\log(N+1)$ tends to infinity. Take $r=1/4$ for distance $3/8$. For the larger distance let $`x=P\log(N+1)/N`$ and take the smallest power of two at least $x^{1/4}$. Eventually this $r$ is at most $1/4$ and the divisibility conditions hold since $`rN\ge N^{3/4}`$ for large $N$. Both $r^3/x$ and $r/x$ diverge. A union bound now leaves a positive probability of the exact type with all error budgets met. This proves the two claims without assuming independence after conditioning.

## Consequences and limits

In [the list construction](https://github.com/amcnamara/research-complexity/blob/31faeb5957f2016b78a2177a96d5f17d6b9d2601/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/three-profiles.md#what-the-finite-converse-covers), even replacing the leaf permutations by arbitrary reads at the same arity still gives this lower bound. There $`T\le J q^{18+o(1)}`$ and $`J\le q^{\max(45,21+2g)+o(1)}`$. The sum of the leading exponents is below $d_h$. The original upper argument uses more information, including how near columns and approximate inputs are spread by fixed suffixes. It does not automatically survive the replacement.

For a separate comparison, suppose each possible description of at most $`\eta\log_2(8N)`$ bits indexes at most one map in this experiment. There are $`O_\eta(N^\eta)`$ such maps. If every average row size is $`O(N^\beta)`$, then $`\eta+3\beta\lt1`$ suffices at the monotone endpoint and $`\eta+\beta\lt1`$ suffices at fixed slack for arbitrary rows. A literal CLOCK source need not act as such a map of a freely chosen binary vector. It can expose its own syntax and actual histories. No limitation for general procedures follows. In the opposite direction $N$ maps of average size one can repeat one distinct bit each in every row. Majority then recovers every input bit for any error rate strictly below half. This leaves a logarithmic factor for constant row sizes.

[Irregular.lean](Irregular.lean) checks five scalar implications for the common assignment, residual correlation, price and histogram. [irregular.py](irregular.py) checks 432 unequal budgets and 188 maps on the finite populations, including a full row and repeated positions. Run `python3 -B irregular.py` here and use the same Lean setup as [the preceding report](three-profiles.md#evidence-and-disposition). These examples test the arithmetic and substitution. The simultaneous probability and asymptotic arguments remain hand proofs. Independent review and priority remain open.
