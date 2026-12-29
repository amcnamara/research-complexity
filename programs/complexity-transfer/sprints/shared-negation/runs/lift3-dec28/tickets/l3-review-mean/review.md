# One list of positive tests for all residual inputs

**Confirmed for the assigned implication.** With $`P=16v`$ and $`\ell=\log_2 P`$, let the integer $W$ tend to infinity with $`W=O(\ell)`$. Under the stated all-laws hypothesis, at each sufficiently large order there is one deterministic nonuniform circuit accepting every $U$ and rejecting every $V$. An independent construction below uses

```math
 O(P^8/W^2+P^6/W^4+P^4)=o(P^8)
 \quad\text{gates, with at most}\quad \ell-\log_2 W+O(1)\quad\text{NOTs}.
```

The distributional hypothesis itself remains open. I checked [the single-test implication](https://github.com/amcnamara/research-complexity/blob/b951727a038e543f3121502ad23d4a5438f932ac/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-linear-data/laws.md#one-ordinary-monotone-test-at-a-time) and [its joint cost](https://github.com/amcnamara/research-complexity/blob/b951727a038e543f3121502ad23d4a5438f932ac/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-linear-data/return.md#the-joint-physical-price) in `l3-linear-data` at `b951727a038e543f3121502ad23d4a5438f932ac`. The pin includes 17 files and the [result](https://github.com/amcnamara/research-complexity/blob/b951727a038e543f3121502ad23d4a5438f932ac/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-linear-data.json). This verdict excludes necessity, alternative score assumptions and other data or restriction claims.

I previously reviewed the regional outputs, residual merge, windows, proof reads and related score and selector arguments. My frozen test allowed changing best tests, correlated pairs, either sign of the weight difference, equality, slow divergence and empty sides. I used a deterministic weighted choice of tests and local recomputation at the chosen rank to check the two potentially expensive steps.

## What the advantage buys

Keep the [labelled ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), constants, split trees, requests, matching and first-core singleton charge fixed. Retain induced packing, Index lifting at $`q=2^{32784}`$ and connected rational Tseitin degree. The construction uses the fixed catalogue and the odd charge. It makes no new use of the three lower-bound arguments.

Use the actual regional outputs and $`Z=\{F_-=0,F_+=1\}`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. Take the residual answer $G$ constant zero if $X$ is empty and constant one if only $Y$ is empty. In all cases the last section of the construction supplies both regional outputs internally.

Otherwise put $M=P+W$, $D=2P+W$ and $`\rho=W/D`$. For every positive binary AND/OR circuit $T$ on raw ports and constants with at most $`P^5`$ gates define

```math
 s_T(z)=\frac{M T(z)-|z|}{D},\qquad
 h_T(x,y)=s_T(x)-s_T(y)\in[-1,1].
```

For any law on $`X\times Y`$ take its marginals $`\mu,\nu`$. The greatest expected payoff is $`(\Delta+M\delta)/D`$ with $`\Delta=\mathbb E_\nu|y|-\mathbb E_\mu|x|`$ and $`\delta=\max_T(\mathbb E_\mu T-\mathbb E_\nu T)`$. This identity uses additivity, even when the two inputs are correlated. There are finitely many test functions, so a maximizing test exists. The assumption gives expectation at least $`\rho`$ for some test depending on this law.

## An independent deterministic selection

Take $`\eta=\rho/8`$ and $`N=\lceil 64(P+1)/\rho^2\rceil`$. Initially give each pair weight one. At each round normalize these weights, choose a test with the guaranteed expected payoff, and multiply each weight by $`\exp(-\eta h_T(x,y))`$. All this takes place when choosing the circuit.

Write $`\Phi`$ for the sum of the weights. For $`|t|\le\eta\le1/8`$,

```math
 e^{-t}\le \frac{1}{1+t}\le 1-t+2\eta^2.
```

The first bound follows from $`e^t\ge1+t`$. For the second multiply by $1+t$ and use $`t^2\le\eta^2`$ and $`2(1+t)\ge1`$. Using the chosen test in the weighted sum gives

```math
 \Phi_{\mathrm{next}}\le\Phi(1-\eta\rho+2\eta^2)
 \le \Phi\exp(-3\rho^2/32).
```

Now $`|X\times Y|\le4^P\lt\exp(N\rho^2/32)`$. After $N$ rounds the total is strictly below $`\exp(-\eta N\rho/2)`$. Every individual weight is at most that total. Thus the fixed list has average payoff strictly greater than $`\rho/2`$ on **every** pair. [Uniform.lean](Uniform.lean) proves this from the marginal hypothesis and the displayed cardinality condition. Exact equality in the initial advantage is enough.

For the number $C(z)$ of passing tests, undoing the common scaling gives

```math
 \frac{M}{N} C(x)-|x|-\left(\frac{M}{N} C(y)-|y|\right)\gt W/2.
```

Choose $`b=\min(\lfloor W/2\rfloor,\lfloor c\ell\rfloor)`$ with fixed small $c$ specified below. For inputs in one bucket $`j=\lfloor |z|/b\rfloor`$ we have $`|y|-|x|\le b-1`$, so $`C(x)\gt C(y)`$. At bucket $j$ set the threshold to the minimum count of its positives, or $N+1$ when there are none. This handles the last partial bucket, a threshold of zero, and every empty bucket. [Buckets.lean](Buckets.lean) verifies this choice even with a weak score gap of $b$. [Criterion.lean](Criterion.lean) composes both proofs for nonempty domains. It starts with the two differences of expectations for bit tests, the weight and domain bounds, $`2b\le W`$ and $`64(P+1)\le N\rho^2`$, and produces one length $N$ list with all the correct bucket thresholds.

Compute the $N$ tests once and all thresholds of their count once. Appending a bit to a list updates each threshold by OR of the old threshold with the AND of that bit and the preceding threshold. The endpoints are constants. This costs at most $`N(N+1)`$ binary gates. Each bucket selects one wire or a constant. OR these answers masked by the shared flags to obtain $G$. The circuit contains no real arithmetic, distribution, label or random choice.

## One selector for the entire decision

Build all raw weight thresholds similarly for at most $P(P+1)$ gates. Put $`m=1+\lfloor P/b\rfloor`$ and $`k=\lceil\log_2 m\rceil`$. Use a balanced binary tree on $`2^k`$ bucket indices with the root active. At each depth OR the raw upper-half comparisons masked by their parent flags. Only one parent is active, so this bit selects its correct child. Complement the bit once and AND the two alternatives with each parent to get the child flags. Padded indices are never active. There are at most $`4(2^k-1)`$ gates in this tree, exactly $k$ of them NOTs. All subsequent computations use the same flags.

The [fixed catalogue](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) has at most $`P^{3/2}`$ regional and unit predicates, each on at most $`h=\lceil H\ell\rceil`$ local ports for fixed $H$. Choose $`0\lt c\lt H/2`$ with $`c\log_2(eH/c)\lt1/2`$. Then $`\sum_{i=0}^b\binom{h}{i}\le(eh/b)^b\le P^{1/2}`$ eventually, by monotonicity of the exponent up to $h$ and strict slack at the chosen constant. Since $`W=O(\ell)`$, $`b=\Theta(W)`$ even if the catalogue restricts the width.

Here is a direct check of the [regional computation](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#paying-for-the-two-outputs-together). Each local predicate $f$ is increasing. At each vertex use one coefficient per enabled tuple, summing to one for an affine hull or zero for a direction. The resulting binary linear combination gives the requested star. Force disabled coefficients to zero. With empty lists these constraints yield respectively infeasibility or just the zero direction. Internal edge equalities and the prescribed boundary constraints are linear too. Gaussian elimination gives a signed circuit of size $`O((h+1)^3)`$ by processing rows against pivot slots and conditionally updating a row at each slot. Produce both polarities gate by gate using De Morgan rules and wire swaps, with separate formal negative inputs. The resulting positive expression $R$ satisfies $`R(u,\bar u)=f(u)`$. Actual complements of raw bits still have to be accounted for.

For an input $z$ fix $a=jb$ by the flags of its **original** weight. For each subset $S$ of at most $b$ local ports, clear those ports to zero, giving $u$ of full weight $d$ and remaining width $`r=b-|S|`$. At this state build all weight thresholds of $u$. The flags select the guards at $a$ and $a+r$. Use the following positive computation.

* At $r=0$ return $`[d\ge a]`$.
* Otherwise return $`[d\ge a+r]\lor([d\ge a]\land R(u,v))`$. Use $`v_i=1`$ for $`i\in S`$ and the child at $`S\cup\{i\}`$ for each other local bit.

By induction this computes $`[d\ge a+r]\lor([d\ge a]\land f(u))`$. In the intervening interval, if $f(u)$ holds then deleting any absent bit preserves the input, so every required negative literal is true at its child. If $f(u)$ fails, deleting a present bit preserves failure and drops the weight below the child's high guard, so its negative literal is false. Monotonicity of $R$ gives the respective answers. The two outer guards settle the rest. At the root $`a\le |z|\lt a+b`$, giving $f(z)$ exactly.

There is one state per cleared set and $`O(P^2)`$ gates per state including the masked guard choices. This deliberately loose implementation spends $`O(P^4)`$ in total for the local answers and outer formulas. It introduces no extra NOTs.

## From the residual to both closures

A coherent assignment witnesses each free-boundary test, so $`F_+=1`$ on $U$. For an input contained in a common table word, write each edge table as $`p_e+s_e t`$ on addresses $t$. At each vertex the slope dot product on its hull has fixed value equal to its charge plus the incident offsets. It vanishes on directions. In a successful unit response, summing these dot products over its region gives zero because the internal contributions cancel and the boundary is zero. Thus the fixed value at that anchor would have to be zero. If every anchor succeeded, these values would sum to zero, contradicting odd total charge since every offset occurs twice. Therefore $`F_-=0`$ on $V$.

Output $`F_-\lor(F_+\land G)`$. On either promised closure, the circuit needs $G$ precisely in the residual case left undecided by the two local outputs. No other answers are constrained. The final two gates, test copies, shared count and all selector logic give

```math
 NP^5+N(N+1)+O(P^4)
 \quad\text{with}\quad N=O(P^3/W^2),\qquad
 k=\ell-\log_2 W+O(1).
```

These bounds count each binary AND, binary OR and unary NOT once, including input complements and all internal computations. Inputs, constants, wires, fan-out and depth are free. There is no replication of the list across ranks. This matters when $W$ grows so slowly that even a logarithmic overhead could spoil the size estimate.

## Audit of the pinned route

The parent uses finite minimax and sampling. The separating normal against the upper orthant must be nonnegative because the orthant is unbounded in each positive direction. A nonzero such normal normalizes to a pair law, covered by the marginal identity. Hence one mixture attains the simultaneous gap $W$ before sampling. For $`w=\lfloor W/2\rfloor`$, its sample size $`N_0=\lceil32(P+1)M^2/(W-w)^2\rceil`$ and tolerance $`(W-w)/(4M)`$ give a two-sided Hoeffding union bound $`2^{P+1}e^{-4(P+1)}\lt1`$ over the cube. The two errors together cost at most $`(W-w)/2`$ of score gap.

Subtract the maximum empirical negative score from the scaled empirical count, floor and clamp to $`[0,P+w]`$. On positives the pre-rounded value is at least $`|x|+w`$, an integer within range. On negatives it is at most $`|y|`$. Both inequalities survive. The nondecreasing lookup uses count thresholds and at most $`2N_0`$ additional min/max gates. When cut at $`(j+1)b`$, constants use prefix ORs of the shared bucket flags, costing at most $m$ in total. The cut lies strictly above the raw weight and at most $b$ above it, including the last bucket. Min and max each become one Boolean gate, and raw endpoints give the raw bits. The same width works in the [parent's unary implementation](https://github.com/amcnamara/research-complexity/blob/b951727a038e543f3121502ad23d4a5438f932ac/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-linear-data/return.md#the-joint-physical-price) of the regional outputs since reducing the bonus only shrinks the cleared-set bound. This verifies its cost without assuming free regional answers or a general merger at this size.

## Comparison, scope and replay

[Lipton and Young, Theorem 2](https://arxiv.org/pdf/cs/0205035#page=3) gives approximately optimal uniform lists logarithmic in the opponent's strategy count at fixed accuracy. [Arora, Hazan and Kale, Theorem 3.1](https://theoryofcomputing.org/articles/v008a006/v008a006.pdf#page=14) treats approximate finite games using a best response oracle on a rescaled payoff range. Here the choice can be nonuniform. Neither efficiency of finding a test nor an actual witness to the all-laws hypothesis follows. The [earlier two-law criterion](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md) uses a difference of two ordered tests with a relative penalty. This check uses one raw test and the actual mean weight difference.

I searched historical and program indexes including semantic matches for mean weight, multiplicative weights, minimax and shared thresholds. The history index flagged staleness. I checked the academic graph in both directions for `cs/0205035`, its [1994 proceedings DOI](https://doi.org/10.1145/195058.195447) and the [2012 survey](https://doi.org/10.4086/toc.2012.v008a006). Partial S2AG CS data were dated 2026-11-10 with citing years from 2020, arXiv snapshot 316 through 2026-12-25 and Crossref links through 2026-07. Outgoing reference coverage for these older works was incomplete. Priority is unresolved.

From the checkout root use the sibling Mathlib build.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-mean
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

[Replay](verify.py) uses Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and fatal warnings. The three new theorems and all five reports from [Laws.lean](https://github.com/amcnamara/research-complexity/blob/b951727a038e543f3121502ad23d4a5438f932ac/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-linear-data/Laws.lean) list only `propext`, `Classical.choice` and `Quot.sound`. Of the latter, `empirical_margin` checks the sampling slack here. The application treats the two signs as finite domains of total pair count at most the square of the cube size. Identifying the admissible circuit family, the catalogue, the physical gate implementation and the asymptotics remain hand arguments.

The [Python 3.14.0 checks](check.py) tested all 20 monotone three-bit functions with two exterior bits across six widths, giving 3,840 complete input evaluations. They checked 5,400 list comparisons, including 1,631 empty positive and 840 empty negative sides. A synthetic closure example attained the initial margin exactly with two coordinate tests even though neither alone worked on every pair. It passed all 33 positives and 11 negatives with two shared NOTs. For a separate library of three coordinates, every point pair reached four but a uniform positive law gave best payoff only $7/3$. These toy libraries test quantifiers, without drawing any conclusion about the full test class on the host. The [pinned law checks](https://github.com/amcnamara/research-complexity/blob/b951727a038e543f3121502ad23d4a5438f932ac/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-linear-data/law_checks.py) replayed 82,784 lookup words. Their other outputs concern auxiliary claims outside the verdict.
