# Uniform error on winnerless tournaments

**CHECK of [neg-share-error](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/result.md) for [reuse](../../../../../../OBLIGATIONS.md).** I confirm each part of the assigned statement on the [approved default pin](https://github.com/amcnamara/research-complexity/blob/3cd4c16d9b63a1425d8a61a0d912ee46cead8c95/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-090558-random.md#L66) `ff4c10ef61be9061fe3755c5c7d41008264ddc27`.

| Part | Verdict |
| --- | --- |
| One small-norm law with simultaneous exact zeros | **Confirmed.** For each fixed integer $`k\ge1`$ and real $`\eta\gt0`$ one can choose a single integer $`m\ge3`$ and a mass-one signed law on winnerless $m$-vertex tournaments of absolute norm at most $`1+\eta`$. It kills every specified triangle refinement with a vertex cover of size at most $k$ on **all** specified pairs. |
| Support | **Confirmed.** For $`n\ge8m`$ and $`0\le\epsilon\lt1/(1+\eta)`$, $`T\ge (n/(8m))^{k+1}`$. |
| Absolute coefficient mass | **Confirmed.** At those same parameters, $`M\ge (1/(1+\eta)-\epsilon)(n/(8m))^{k+1}`$. |

Use one independent comparison bit per unordered pair. A column fixes every win of a vertex or all three edges of a directed triangle, with any additional literals of either polarity and no auxiliary variables. Merge equal indicators across labels, discard zero coefficients and contradictory columns, and write $`F=\sum_c a_c W_c`$ for the resulting finite sum. Then $T$ counts its nonzero coefficients and $`M=\sum_c |a_c|`$. The coefficients may be arbitrary reals. The only approximation needed is $`|F-1|\le\epsilon`$ pointwise on **winnerless** inputs. No value on winner inputs, degree bound or coefficient precision bound is used.

The block size can depend on $k,\eta$. It is chosen before $n,\epsilon$ and the list. The error may even vary within the displayed range. The mass prefactor then varies too. The proof does not give a useful threshold for $m$ or a uniform choice with growing $k$.

**Exposure.** The [review record](../../results/neg-check-approx.json) preserves the initial test and prior exposure frozen at 09:11:41 UTC on 26 December 2026, followed by the twelve hashes pinned at 09:17:29 UTC. My fifteen preceding reviews included the [exact tournament comparison](https://github.com/amcnamara/research-complexity/blob/0b4b530e89a03264404a378fbfb585751fde1b1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-tournament/review.md). I knew its signed ordering input, winner deletion and matching argument, and had seen the change to approximation mentioned. I did not recall the small-norm construction. I tested whole rows on a top cycle, the cost of displacing a sample, sign-sensitive errors and both endpoints. I established the resource implication before opening the parent. Below I reconstruct existence with a separate series argument and check the compatibility of the repair by clearing denominators.

## What the resource bounds need

Write $`D_0=1+\eta`$. Choose a uniform $m$-set $A$, direct the cut outwards from $A$, and fix an independent uniform linear order on its complement. All internal comparisons remain free. A directed triangle must be internal, since the tail is transitive and the cut points one way. An outside vertex cannot win, and any internal winner star still contains its entire internal star. Thus each winnerless internal tournament extends to a winnerless tournament.

For a fixed restriction call an original column live if it survives and its remaining specified pairs require at least $`k+1`$ covering vertices. Write $`\nu`$ for the relabeled block law and $V$ for its absolute norm, the sum of absolute atom masses. Every column outside this live set evaluates to zero. For the restricted sum $`F_R`$,

```math
1-\epsilon V\le\nu(F_R)\le V\sum_{c\text{ live}} |a_c|,\qquad
\sum_{c\text{ live}} |a_c|\ge 1/D_0-\epsilon\gt0.
```

In particular at least one original term is live for every restriction. This counts terms before any collisions under restriction. The weakest input here is a common mass-one test on the internal winnerless domain with norm at most $`D_0`$ vanishing on the ineligible columns. Symmetry, the construction of the test and the list length play no role in the deduction. A nonzero per-column error in the vanishing condition could be amplified by unbounded coefficients.

For clarity I use the [oriented matching calculation](https://github.com/amcnamara/research-complexity/blob/0b4b530e89a03264404a378fbfb585751fde1b1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-tournament/Matching.lean) from the exact review. Fix a maximal matching in the graph of all specified pairs of a column before sampling. Its endpoints cover the graph. For the column to be live, at least $`k+1`$ endpoints must land in $A$. Set $`p=m/n`$ and $`z=1/(8p)\ge1`$. Count $z$ per endpoint inside $A$ and multiply by the conditional probability that the matched comparisons survive.

With required winner $x$ and loser $y$, the four factors are $1/2$ for both outside, $z$ for just $x$ inside, zero for just $y$ inside and $`z^2`$ for both inside. Disjoint exterior pairs have independent fair orientations by swapping their endpoints. The conditional multiplier is therefore a product. Each factor is bounded by $`1/2+z I_x+z^2 I_x I_y`$, with $`I_x`$ denoting membership in $A$. Expand this upper product. Every monomial has distinct vertices and its expectation for $s$ vertices is at most $`p^s`$ by sampling without replacement. With $u$ pairs the expectation is at most $`(1/2+zp+z^2p^2)^u=(41/64)^u\le1`$. Thus each column has live probability at most $`z^{-(k+1)}`$, also when $n=8m$. This agrees with the [parent's intersection bound](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/result.md#price-per-column) at the required scale.

Average the two pointwise lower bounds separately against these ordinary restriction probabilities. This gives $`1\le T z^{-(k+1)}`$ and $`1/D_0-\epsilon\le M z^{-(k+1)}`$. Only the support argument uses strict positivity. At equality the local estimate alone would permit zero live mass.

## Existence, first step — moving a sampled block

I checked [the sampling argument](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/sampling.md) independently. A row consists of every comparison incident to one label. Fix $`t\ge1`$ marked labels in an ambient tournament of size $m$. Use an original tournament of size $N$ and a sample of length $`s-a`$ placed after $a$ earlier vertices. **End at the same position $s$** as $a$ varies. Earlier vertices beat the sample, which beats the later vertices. Sample without replacement and relabel uniformly. Write $`R_a`$ for the law of the marked rows restricted to all marks landing in the sample, including the probability of this event.

Suppose $`p=s/N\in[\rho,1/2]`$, $`\rho\gt0`$ is fixed, the marked originals have at least $`N^\alpha`$ common dominators for every possible choice, and $`0\le a\le N^{\alpha/12}`$. Here $`0\lt\alpha\lt1`$ is fixed. For any desired fixed precision $H$ we need

```math
\left\|\sum_a\pi(a)R_a-R_0\right\|_1=O(N^{-H})
```

for a signed interpolation rule $`\pi`$ of norm at most two reproducing evaluation at zero through a sufficient fixed degree.

**Whole patterns.** Given landing, the ordered identities of the marks in the original tournament are uniform, independently of $a$. Fix them. Each other vertex has a response vector against the marks. Let $D$ be the number beating them all in the original. For an observed row pattern let $w$ count this type. Exactly $`w-a`$ must come from the sample. For the type losing to all marks, subtract $`m-s`$, unchanged with $a$. The remaining type counts are unaffected. Given the counts, assignments to the unmarked labels are uniform, so the following ratio holds even before aggregating label patterns. On common support it is

```math
\begin{aligned}
L_a(w)&=\frac{(s-a)_t}{(s)_t}
\frac{\binom{N-t}{s-t}}{\binom{N-t}{s-t-a}}
\frac{\binom{D}{w-a}}{\binom{D}{w}}\\[0pt]
&=\prod_{j=0}^{a-1}\frac{(N-s+1+j)(w-j)}{(s-j)(D-w+1+j)} .
\end{aligned}
```

Here $`(x)_t`$ denotes the falling factorial. The first fraction comes from landing, since the absolute landing probability is $`(s-a)_t/(m)_t`$. The other two follow by counting the sampled unmarked vertices. A pattern possible on either side is possible on both when $`a\le w\le D`$. No lower bound on the number losing to all marks is needed.

In the window $`|w-pD|\le D^{2/3}`$ every displacement lies on this common support for all sufficiently large $N$. Outside, count the intersection of the $D$ dominators with a uniform $`(s-a-t)`$-set of the $`N-t`$ unmarked originals. Equivalently one draws $D$ labels from a zero-one population with $`s-a-t`$ successes. The mean of $w$ is $`a+D(s-a-t)/(N-t)=pD+O(a+t)`$. The two tails total at most $`2\exp(-\Omega(D^{1/3}))`$ by [Bardenet and Maillard, Proposition 1.2, p. 2](https://arxiv.org/pdf/1309.4029v2#page=2) applied to the bits and their complements. A constant population is deterministic. This controls patterns possible on only one side too.

**A separate series proof.** Put $`e=w-pD`$. Introduce a formal variable $u$ and replace the factor at step $j$ by

```math
\frac{(1+u(1+j)/(N-s))(1+u(e-j)/(pD))}
     {(1-uj/s)(1+u(1+j-e)/((1-p)D))}.
```

Evaluation at $u=1$ gives the original factor. In the product through step $`a-1`$ let $`f_r(a)`$ denote the coefficient of $`u^r`$. It has degree at most $`2r`$ in $a$. To see this, write the next numerator as $`1+A_1(a)u+A_2(a)u^2`$ and denominator with coefficients $`B_1,B_2`$. The coefficients at index $i$ have degree at most $i$. Cross multiplication gives

```math
f_r(a+1)-f_r(a)=
\sum_{i=1}^{\min(2,r)}
\big(A_i(a) f_{r-i}(a)-B_i(a) f_{r-i}(a+1)\big).
```

Starting at $`f_0=1`$, the right side for positive $r$ has degree at most $`2r-1`$. Summation raises degree by at most one, as follows from the binomial basis. This proof concerns formal coefficient functions, defined by the recurrence for all nonnegative indices. The subsequent numerical estimate only uses the allowed displacements.

For a quantitative remainder, each of the four slopes multiplying $u$ is $`O_\rho(D^{-1/3})`$. Weight absolute coefficients by $`R^r`$ with $`R=D^{1/4}`$. For large $D$ each slope times $R$ is at most $`v=C_\rho D^{-1/12}\le1/2`$ in absolute value. The two numerators and the geometric denominator series give

```math
\sum_{r\ge0}|f_r(a)|R^r
\le\left(\frac{1+v}{1-v}\right)^{2a}
\le \exp(8av)=O_\rho(1),
```

since $`a\le D^{1/12}`$. The tail at one after order $h$ is $`O_\rho(D^{-(h+1)/4})`$. Take $`h\ge1`$ with $`\alpha(h+1)/4\ge H`$. The pinned interpolation degree $`h(h+1)`$ covers $`2h`$. It reproduces the truncated product at $a=0$, which is one. Equivalently, the parent's log expansion sums $a$ perturbations of order $`D^{-1/3}`$ to order $`D^{-1/4}`$, with log remainder $`O(D^{1/12-(h+1)/3})`$ before exponentiation. Both estimates suffice.

The error on the window is relative to the base probability. Summing costs only its total mass, at most one. Add the exceptional tails times the bounded norm and then average the mark identities. This proves the required absolute-sum bound independently of the number of row patterns and of $m$.

**Choice of nodes.** For degree $b$ take $`b+1`$ distinct positive fractions below one half. Hold all but the smallest fixed. As that fraction tends to zero the Lagrange weights at zero converge to one there and zero elsewhere. Leave strict slack below the desired norm, fix the fractions, and round their products with the scale down to integers. Recompute the exact weights on these nodes. After rescaling, continuity preserves the slack and all nodes are eventually at least a fixed positive fraction $`\rho`$ of the scale. The degree was chosen before $`\rho`$.

## Existence, second step — cancellation to arbitrary precision

For any set of labels call its full row pattern bad if the observation contains a directed triangle. A good pattern extends to a total order. The marks are ordered, and each other label must fit a gap in this order, since a reversal across two marks would exhibit a triangle. Write $`e_j(\lambda)`$ for the maximum, over sets of at most $j$ marks, of the sum of absolute **marginal** weights of their bad patterns. Absolute weights of complete tournaments before projection would give a different quantity.

Here is my check of [the induction](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/blocks.md). Fix $J$ and a norm allowance $`\delta\gt0`$. At each $`1\le j\le J`$, choose $`\alpha_j\in(0,1)`$ before the requested precision $P$. For every fixed $`P\gt0`$ and all sufficiently large $m$, the output is an exchangeable mass-one law with norm at most $`1+\delta`$ and $`e_j\le m^{-P}`$. Every atom in its support has at least $`m^{\alpha_j}`$ common dominators of every set of at most $J$ labels.

For $j=1$ no complete triangle is visible. In a uniform random tournament the number $X$ dominating a fixed $t$-set is binomial with parameters $`m-t,2^{-t}`$, since the required edge sets are disjoint across candidate vertices. Use Markov's inequality on $`2^{-X}`$ to get

```math
\Pr[X\lt\sqrt m]\le 2^{\sqrt m}(1-2^{-t-1})^{m-t}.
```

This is exponentially small for fixed $`t\le J`$. Take a union bound over the polynomially many sets and relabel one successful tournament uniformly. This gives $`\alpha_1=1/2`$.

For the next step choose $`l\ge2`$ with $`(l+1)/(l-1)\lt1+\delta`$, then a small $`\gamma\in(0,1)`$ with $`(lC_0+C_0^l)/(l-1)\le1+\delta`$ for $`C_0=(1+\gamma)^2`$. Use the previous exponent $`\alpha`$ at allowance $`\gamma`$. Take

```math
\beta_l=1/2,\quad \beta_{i-1}=\alpha\beta_i/24,\quad
N_i=\lceil m^{\beta_i}\rceil,\quad \alpha_j=\alpha\beta_1/2.
```

Now choose $H$ with $`\beta_1 H\gt P+2`$. Independently at each scale use the preceding law with precision $H$ and an interpolated endpoint $`s_i`$ of norm at most $`1+\gamma`$. Set $`s_0=0`$. The degree just proved depends on $H,\alpha$, so the common $`\rho`$ can be fixed afterwards. Rounding preserves $`s_i\in[\rho N_i,N_i/2]`$, $`s_{i-1}\le N_i^{\alpha/12}`$ and $`s_i-s_{i-1}\ge\rho N_i/2`$ eventually, since the previous scale grows only as $`N_i^{\alpha/24}`$.

In law $`\lambda_i`$ sample the first $`s_i`$ positions without replacement from scale $i$. In $`\lambda_*`$ successively fill positions $`s_{i-1}+1`$ through $`s_i`$ from scale $i$. Earlier components beat later ones. Append a transitive tail and relabel uniformly in both constructions. Take

```math
\lambda'=\frac{\sum_i\lambda_i-\lambda_*}{l-1}.
```

The total mass is one. Subadditivity and product norms give the bound chosen above. Fix indices in the signed sums before using ordinary sampling probabilities.

* When each component contains at most $`j-1`$ marks, any visible triangle is in one component. Fix the injections and label placement. The observed rows from that component are projections of the original rows, and a bad projected pattern requires a bad original pattern. The absolute marginal cost there is at most $`N_i^{-H}`$. Other components and endpoint sums multiply this by fixed norm factors. The same applies if a mark lies in the tail.
* With all $j$ marks in component $i$, compare the corresponding submeasures directly. Earlier positions all dominate the marks. The number of later labels is identical in the two constructions. Fix $`s_i`$ and the original tournament at scale $i$. The signed rule for $`s_{i-1}`$ is independent of both. All other components integrate to one. The sampling estimate includes the different landing probabilities, giving an error $`O(N_i^{-H})`$, zero for $i=1$. The minus sign cancels these submeasures to that precision.

Only the first sampled component needs to retain the domination property. In the original tournament fix a set of at most $J$ labels with $`D\ge N_i^\alpha`$ dominators. The sample keeps at least $`\rho D/4`$ except with probability $`\exp(-\Omega_\rho(D))`$ by the same sampling bound. Check all original sets before requiring their labels to be sampled. The resulting simultaneous guarantee implies the full one, since first-component vertices beat every later label. The empty intersection with that component is harmless. The lower power $`m^{\alpha_j}`$ absorbs the fixed fraction. Total exceptional absolute mass is smaller than any inverse power by the polynomial union bound and bounded norms before cancellation. Move that signed weight onto the uniformly relabeled good example from the base case. This preserves mass, cannot increase norm, and changes each marginal by at most twice the discarded absolute mass. The $`O(m^{-\beta_1 H})`$ row error now implies the induction claim.

## Existence, third step — making the zeros exact

This is the decisive [repair](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/repair.md). Set

```math
q=k+1,\quad K=2q,\quad b_t=(2K+1)2^{K-t},\quad
b=b_1,\quad J=K+b .
```

Let $`\lambda`$ be an exchangeable mass-one law with $`e=e_J(\lambda)`$. We need exact agreement on $q$ rows. Intermediate laws will involve up to $K$ rows. The larger $J$ pays for extracting moments.

### The near equations

For $t$ named marks, a specified order of them and a good pattern with gap sizes $`g_0,\ldots,g_t`$, define $`w_t(g)`$ to be $`(m)_t`$ times the mass of that order and those sizes, **summing** over gap allocations. By exchangeability allocations with the same sizes have equal weights. Indeed assigning mass $`w_t(g)/m!`$ to each permutation with those marked gaps reproduces each good pattern. There are $`(m-t)!`$ permutations for fixed order and sizes. Set $`P_t=\sum_g w_t(g)z^g`$, $`P_0=z_0^m`$.

Fix the order and gaps for $`t-1`$ marks, with weight $`w_*`$, and split a gap of size $h$ by the last mark. Write $u,v$ for the sizes before and after it. For $`0\le r\lt b_t`$ put $r$ additional distinct labels in that old gap and require the inserted mark to beat all of them. The count from good $t$-row observations has fraction $`(v)_r/(m-t)_r`$ for the extras. From the old good observations the location fraction is $`(h)_{r+1}/(m-t+1)_{r+1}`$. On imposing goodness for $`t+r`$ rows, the specified mark is first among these $`r+1`$ labels with fraction $`1/(r+1)`$ by permutation symmetry. Use this symmetry only after imposing goodness, as an equality of signed sums. Removing bad $`t+r`$ observations costs at most $e$ in each computation because goodness projects down and $`t+r\le J`$. The denominators give

```math
\left|\sum_{u+v=h-1}(v)_r w_t(\ldots,u,v,\ldots)
-\frac{(h)_{r+1}}{r+1}w_*\right|\le2(m)_{t+r}e .
```

Empty sums and falling factorials handle short gaps. No division by an event's signed mass occurs.

### Simultaneous compatibility

Put $`L_i=z_i-z_{i-1}`$. Let $`B_i`$ split one variable by subtracting the expression omitting $`z_i`$ from the one omitting $`z_{i-1}`$, then dividing by $`L_i`$. A power of degree $h$ produces the sum over $`u+v=h-1`$. Correct in increasing $t$ from $`\widehat P_0=P_0`$. At level $t$ require

```math
\widehat P_t\equiv B_i(\widehat P_{t-1})\pmod{L_i^{b_t}}\qquad(1\le i\le t).
```

In the independent coordinates $`z_0,L_1,\ldots,L_t`$ each prescription fixes a set of monomial coefficients. Pairwise consistency suffices, since one may assign all unspecified coefficients zero just for existence. I checked the overlaps of the [gap construction](https://github.com/amcnamara/research-complexity/blob/7dc259d7786f0365906407946d239a1175225214/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/gaps.md#compatibility) by clearing denominators.

Let $`b'=b_t`$, $x,y$ the two difference variables and $G,H$ the two target divided differences. For adjacent gaps with successive entries $A,B,C$ we have $`x=B-A`$, $`y=C-B`$. Denote the previous polynomial on the indicated two entries by $P$. Then

```math
xy(G-H)=y P(B,C)+x P(A,B)-(x+y)P(A,C).
```

Each product on the right equals a difference of two evaluations at level $`t-2`$ plus a multiple of its respective difference to power $`2b'+1`$, since $`b_{t-1}=2b'`$. The three evaluation differences telescope. For separated splits the corresponding four corners cancel in an alternating sum, leaving multiples of $`x^{2b'+1}`$ and $`y^{2b'+1}`$. In either case every remaining monomial has combined degree at least $`2b'+1`$ in $x,y$. A coefficient of $G-H$ at exponents both below $`b'`$ would, after multiplication by $xy$, have combined degree at most $`2b'`$. It must vanish. Level one has no overlaps.

### Controlling the cost in ordinary coordinates

A simultaneous solution $U$ is used only to justify consistency. To control the norm keep the actual coefficients in ordinary gap coordinates. Let $`T_i`$ Taylor-expand in $`L_i`$ holding all variables other than $`z_i`$ fixed, retain powers below $`b_t`$, and substitute back. Starting at $`Q=P_t`$, for $i$ increasing add

```math
T_i\big(B_i(\widehat P_{t-1})-Q\big)=T_i(U-Q).
```

The kernel consists of multiples of $`L_i^{b_t}`$. Each earlier factor $`L_j^{b_t}`$ for $`j\lt i`$ is independent of $`z_i`$ and factors through this operation. Hence previously enforced equations remain true. Taking all projections in reverse order would lose this argument.

For the ordinary coefficient absolute-sum norm, $`B_i`$ costs at most $m$ and $`T_i`$ costs at most $`\sum_{r\lt b_t} 2^r\binom{m}{r}`$. The pre-substitution coefficients of the initial discrepancy are the moment errors above divided by $`r!`$, since $`\sum_{v=0}^{h-1}(v)_r=(h)_{r+1}/(r+1)`$. This gives the [explicit bound](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/bounds.md) as follows. Use fresh local notation

```math
N=4m,\quad H=b+J+K+1,\quad R=H+K(b+2),\quad
C_*=2(K(R+1)+2q+2).
```

For $`m\ge J`$ the projection norm is at most $`N^b`$. At most $`(m+1)^{K+1}`$ old gap vectors, discrepancy $`2m^J e`$ and substitution multiplier $`\sum_{r\lt b}2^r/r!\le2^b`$ cost at most $`N^H e`$ per split. Write $`\Delta_t`$ for the total norm of the change at level $t$. The previous correction adds at most $`N^b m\Delta_{t-1}`$ to each initial projected discrepancy. Earlier increments within this level cost the same projection norm applied to the change so far. With $`\Delta_0=0`$,

```math
\Delta_t\le N^H(e+\Delta_{t-1})\sum_{i=0}^{t-1}(1+N^b)^i
\le N^R(e+\Delta_{t-1})\le N^{t(R+1)}e.
```

The middle bound uses $`t\le K\le N`$. The last is induction using $`2\le N`$. No expansion in all successive differences enters this cost.

### One law for all observations

For each mark set $A$ with $`t=|A|\le K`$ give each total order mass $`\widehat w_t(g)/m!`$ on its marked gaps, and write $`\sigma_A`$ for the resulting signed law on transitive tournaments. Its row marginal differs from that of $`\lambda`$ in norm by at most $`e+t!\Delta_t/(m)_t`$. Good patterns account for the second term by counting marked orders and allocations. The other patterns account for the first.

I checked the [agreement step](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md#what-is-consistent-across-marked-sets) with the present parameters. Suppose $A$ and $`A'`$ both cover the same edge set. Each observed comparison meets the intersection or joins two members of $`A\cup A'`$. Unmark one member of $`A\setminus A'`$ at a time. Fix the remaining marked ranks, assignments of other labels to their gaps and the relative order of union members within each gap. The observations are fixed within this group. If the deleted label occupies position $x$ in gap $`[l,u]`$, and $a,b$ other ordered labels there precede and follow it, its multiplicity is a constant times

```math
\binom{x-l}{a}\binom{u-x}{b}.
```

This has degree at most $`2K\lt b_t`$. The corrected congruence gives the insertion equations with error zero. The falling factorials of $`u-x`$ span all polynomials up to that degree, so deleting that mark preserves the group's signed mass. Both covers reduce to their intersection. The empty observation in particular has mass one.

To realize the changes globally, index comparison sign characters by edge sets. Greedily query membership of each edge with two still-unmatched endpoints in fixed order, matching on each positive. Reject at $`q+1`$ matches. Otherwise the at most $`K=2q`$ endpoints cover every set with that transcript. Any set covered by $q$ vertices is accepted. There are at most $`(q+1)m^{2q}\le N^{2q+1}`$ accepting paths, since the positive edges determine all replies along the scan.

On each accepting path take the difference of its endpoint-row marginals under $`\sigma_A`$ and $`\lambda`$. Lift by independent fair bits on the other comparisons, preserving norm. For a queried edge apply half the identity minus half its flip for a positive answer, or half the identity plus half its flip for a negative answer. Both are contractions. A character changes sign under the flip exactly when its index contains the queried edge. The product therefore selects exactly the characters on that path, since the query sequence is determined by preceding replies.

Add these filtered differences to $`\lambda`$. For every set of at most $q$ rows, **all** characters on these rows now agree with a single covering law by the agreement argument, even though they can follow different paths. Products of literal indicators are linear combinations of these characters. Thus every such pattern has the required transitive marginal, and the empty character preserves mass. This yields a single corrected law $`\widehat\lambda`$. Its total change has norm bounded by

```math
N^{2q+1}\big(e+N^{K(R+1)}e\big)\le m^{C_*} e
```

because $`N=4m\le m^2`$. The cost counts paths, with no factor exponential in the number of comparisons.

### Deleting winners and fixing the precision

Choose the induction at $j=J$ with norm allowance $`\eta/2`$ and precision $`P=C_*+2`$, all fixed before $m$. For instance at $k=2$ the pin gives $`J=422`$, $`C_*=40264`$, $`P=40266`$. Take an integer $`m\ge J`$ sufficiently large for the induction and with $`d=m^{-2}\le\eta/(2(2+\eta))`$. The change is at most $d$. Every original atom is winnerless by the common dominator property for singletons. Absolute weight on winners after correction is therefore at most $d$.

Delete the winner atoms. A triangle refinement covered by $k$ rows has zero signed mass before deletion. Its intersection with a given winner star is either empty or a triangle refinement covered by at most $`k+1=q`$ rows, again of value zero. Winner events are disjoint. Deleting them leaves the zero intact. Remaining mass is at least $`1-d\gt0`$. Dividing by it preserves the zeros and bounds the norm by

```math
\frac{1+\eta/2+d}{1-d}\le1+\eta.
```

This proves the existence assertion with no use of an assumed coefficient bound. For $k=1$ the triangle condition is vacuous since two vertices are needed to cover its edges. A single directed cycle on three vertices already works then.

## Tests, dependencies and limits

**Adverse cases.** [edges.py](edges.py) checked a four-vertex law with total weight two uniformly distributed on winnerless tournaments with one directed triangle and minus one uniformly distributed on those with two. It cancels all eight bare triangle events. Each of 48 refinements by an extra comparison has value $`\pm1/8`$. In fact for $m=4$ two complete rows preclude the required law. Fix the cycle. For any two of its vertices the two rows fix their edges to the outsider and leave just the third edge free. Vanishing forces the two extension weights to be opposites. Starting at the outside winner of weight zero, all cycle extensions must vanish by flipping one edge at a time. The test checks 56 such implications covering all 32 winnerless atoms. This challenges a small choice of $m$, consistent with the existential quantifier.

On the two orientations of a three-cycle the weights $`1+\eta/2,-\eta/2`$ attain norm $`1+\eta`$. Taking errors opposite to those signs attains the lower evaluation $`1-(1+\eta)\epsilon`$. This tests the strict threshold in the deduction without asserting optimality of the law. The script checks 64 signed error cases, 41,067 tail orders and 546 survival bounds.

[Prefix tests](prefix.py) enumerate labeled row observations with the landing probability. Of 53,952 outcomes, 7,988 are on common support, with exact likelihood ratio. The remaining 45,964 are on just one side, testing the need for the tail analysis. Exact arithmetic also checks 5,772 truncated products, 42 degree and interpolation cases, and 19 parameter choices. These small tests check identities separately from the large-size estimates.

**Formal coverage.** The five local Lean files have 19 printed declarations in all.

| File | Verified implication |
| --- | --- |
| [Loss.lean](Loss.lean) | Absolute coefficient charge at a restriction and both global prices given the bounded evaluations, signed norm, cancellations and survival bounds. |
| [Series.lean](Series.lean) | Forward-difference degree from the two-factor recurrence, the Newton representation and signed interpolation from binomial moments. |
| [Gaps.lean](Gaps.lean) | Agreement of adjacent and separated split targets on their common coefficient rectangle, over an arbitrary commutative coefficient ring, given the previous equations. |
| [Views.lean](Views.lean) | Character agreement implies every literal-pattern equality. Bounds on the cost of trimming and normalizing and preservation of zero evaluations. |
| [Budget.lean](Budget.lean) | Geometric overhead, iteration over the levels and final explicit exponent from the stated norm inequalities. |

I replayed [the parent's projection lemma](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/Correction.lean), [character filter](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/Filter.lean) and [price implication](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/Price.lean), and [the previous restriction](https://github.com/amcnamara/research-complexity/blob/0b4b530e89a03264404a378fbfb585751fde1b1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-tournament/Matching.lean) and [winner deletion](https://github.com/amcnamara/research-complexity/blob/0b4b530e89a03264404a378fbfb585751fde1b1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-tournament/Signed.lean) checks. All 34 axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The relevant pinned [sampling tests](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/sampling.py) and [repair tests](https://github.com/amcnamara/research-complexity/blob/ff4c10ef61be9061fe3755c5c7d41008264ddc27/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/repair.py) also passed. In particular the latter exhibit a failed reverse projection order.

**Hand arguments.** The probabilistic construction, quantitative series tail, induction on marked rows, derivation of the insertion and projection hypotheses, assignment of actual paths to the abstract filters, permutation counting, graph restrictions and choice of sufficiently large sizes involve hand proofs. There is no end-to-end Lean certificate. For concentration I use the cited theorem on sampling without replacement. The binomial estimate follows directly from Markov’s inequality. The older exact tournament lower bound alone supplies no near-unit norm.

**Comparison.** [Potechin and Zhang, ICALP 2024, Theorem 4 and Appendix C](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=3) give an exact ordering upper bound. The present test asks for lower bounds robust to pointwise error with unrestricted extra literals. The shared and historical indexes and focused literature checks included the [preprint](https://arxiv.org/abs/2205.03577), the published DOI and reference and citation records where available. The local S2AG snapshot is dated 10 November 2026, with arXiv metadata through 25 December and Crossref-to-arXiv coverage through July. Some vectors were stale and the published DOI lacked an S2AG match. Priority remains open. The verdict concerns only this list model on winnerless inputs.

**Replay.** Run [check.py](check.py) from the repository root with Python 3.10 or later and elan with Lean 4.19.0. It verifies the twelve parent hashes, exercises the named controls and checks all ten Lean sources with trust zero and warnings as errors. The default built project is `../math` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATHLIB_PROJECT` to use another project with the same dependency.

```sh
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/check.py
```
