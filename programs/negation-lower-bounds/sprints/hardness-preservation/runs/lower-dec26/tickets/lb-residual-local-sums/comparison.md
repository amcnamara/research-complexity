# Simultaneous comparison for thresholds of local sums

Use [the fixed K3 polynomial image seed and scale](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/result.md#the-model-and-the-cost) $h$ on the $m$ positions of one raw word. Fix integers $`r,t\ge1`$ and reals $`\sigma,A\gt0`$. For each of $t$ readers take an arbitrary increasing Boolean function $`F_j`$ of at most $`m-\sigma k`$ slots. A slot is constant or a threshold of [a nonnegative sum of increasing Boolean functions of arity at most the fixed bound (6)](tables.md). The functions, overlaps, orders, real weights and quotas may all vary across slots and lengths. A separate control $`g\le h`$ on the whole cube has a nonuniform binary positive circuit with at most $`n^A`$ physical gates and unlimited sharing and depth.

**Claim.** At every sufficiently large length there are two words with

```math
h(P_*)=1,\quad h(N_*)=g(P_*)=g(N_*)=0,\quad
F_j(P_*)\le F_j(N_*)\quad(1\le j\le t).
\qquad (21)
```

This orders all the final answers on one pair. Intermediate slot comparisons will use a different winner for each reader.

## A fixed scale away from one point

Take the density $`\rho`$ sufficiently small for the private rows and (29) below. Use [the constants in (8) and estimates (9)–(11)](tables.md#portions-and-probabilities). For any score $Q$ as in (6) and any sufficiently large **fixed** integer $u$, define a deterministic level $`L_u(Q)`$ and an increasing test $`J_u(Q)`$ on at most $`r^2(u+D)`$ bits in its supports. With $E,R$ the relabelled witness and background, they satisfy

```math
\begin{aligned}
\Pr[Q(E)\gt L_u(Q)]&=O_{\rho,r}(1/(mu)),\\[0pt]
\Pr[J_u(Q)(R)=1]&\ge \rho^{r^2u}(2\tau)^r,\\[0pt]
\Pr[J_u(Q)(R)=1,\ Q(R)\lt L_u(Q)]&\le r m^{-32}.
\end{aligned}\qquad (22)
```

Apply (7) at scale $u$. Require every cover bit in $A$ present and the test in (11) on this portion. Set all cover bits to one **in the residual only**, giving

```math
Q^+(X)=\sum_e(w_e-d_e)f_e\big((X\cup A)\cap S_e\big),\qquad
Q(X)\le a+B(X)+Q^+(X).
\qquad (23)
```

Equality holds for $`A\subseteq X`$. The arity falls on every remaining term, including an OR that can become constant. Recurse on this one score at the same scale, add $`a+\tau M`$ to its level and conjoin its test. For a constant use that constant and the true test. There are at most $r$ splits. Equation (9) and a union bound give the first line of (22) with a constant uniform in $u$. For the second, at most $`r^2u`$ cover bits are required, and the other tests use at most $`r^2D`$ positions. All events are increasing. Positive association for product bits follows by induction conditioning on the last bit, since two increasing conditional means have nonnegative covariance on that bit. Apply it repeatedly. For the last line use equality in (23) at each forced cover and the **unconditional joint** error bound in (11).

## A deletion that preserves a passing slot

Use the [table (18) and bounds (19)](tables.md#a-monotone-bound-from-a-possibly-decreasing-table) for the original score $P$ at the growing scales (12). Sort **all** of $Z$ by decreasing $`U(\{x\})`$, breaking ties deterministically. With $Z$ empty there are no tests and no protection. Otherwise write $p$ for the first point. Form the original score restricted at that bit,

```math
Q(X)=P(X\setminus\{p\}).
```

In particular keep the zero branch of an OR. Simplify the functions so no support contains $p$. Fix $`T_0`$ sufficiently large for (22). At cutoff $`T\ge T_0`$ protect $p$ just when

```math
b\le U(\{p\}),\qquad
\max_{T_0\le u\le T} L_u(Q)\lt b ,
\qquad (24)
```

where $u,T$ are integers. This is decreasing protection as $T$ grows. The order of $Z$ is independent of $T$.

Suppose (17) holds. For a deletion $`x\in E`$ different from any protected point we seek

```math
N\supseteq R\cup(E\setminus\{x\}),\quad P(E)\ge b
\quad\Longrightarrow\quad P(N)\ge b.
\qquad (25)
```

There are two rules.

1. **Reserved slot.** Use only if $p$ is protected. When $`p\in E`$, (19) pays $`U(\{p\})`$ since $`p\in N`$. Otherwise a pass requires $`Q(E)\ge b`$, with probability $`O_{\rho,r}(1/(mT))`$ by (22) and (24). Exclude this latter event. The reserved rule works even with many hits in $Z$.
2. **Local slot.** If $`x\notin Z`$ then $`E\cap Z\subseteq N\cap Z`$, so (19) and the increase of $U$ suffice. For $`x\in Z`$ require $`E\cap Z\subseteq\{x\}`$. Then a pass implies $`b\le U(\{x\})`$. At rank $`l\ge2`$ test that $R$ contains an earlier point. Its singleton level pays the quota by (19). At $`x=p`$ with $`b\le U(\{p\})`$, (24) failed. Choose deterministically a witnessing $`u\le T`$ with $`L_u(Q)\ge b`$. Test $`J_u(Q)`$ on $R$, discarding the last exception in (22). We have $`P(N)\ge Q(R)\ge b`$. Otherwise no test is needed.

All tests omit $x$. For fixed $T$ each reads $`O_{r,T}(K+D)`$ positions by (16) and (22). At rank $l$ its negative log success probability is at most $`C_T/l^2`$ for a constant independent of length. Indeed (22) gives a positive lower bound for the first rank. At later ranks use $`1-(1-\rho)^{l-1}`$, since earlier points are distinct. The factor $`l^2`$ times the negative log of this quantity is bounded.

## Charges and the two cutoffs

Assume an infinite sequence of counterexamples to (21). Let $`q_j(T)`$ count positions unprotected for reader $j$, meaning the complement of the union of its protected points. A slot protects at most one point. To protect $`m-q_j(T)`$ different points requires at least that many slots, so

```math
q_j(T)\ge\sigma k,\qquad
\#\{\text{slots of reader }j\text{ without a protected point}\}
\le q_j(T)-\sigma k.
\qquad (26)
```

Pass to subsequences successively for the fixed number of readers, as in [the two-cutoff argument](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/comparison.md#one-charge-per-root-position).

* If some fixed $`T_j\ge T_0`$ gives $`q_j(T_j)\ge\delta_j m`$ on a subsequence for some constant $`\delta_j\gt0`$, use it and treat all slots locally.
* Otherwise $`q_j(T)=o(m)`$ for each fixed $`T\ge T_0`$. Set $`T_j=T_0`$ and reserve every slot with protection at that cutoff. Treat the rest locally.

Always take candidates only from the $`q_j=q_j(T_j)`$ unprotected positions. There are at most $`C_j q_j`$ local slots for some fixed $`C_j\ge1`$, using (26) in the second case.

At each occurrence of a candidate in a local slot list $Z$, charge $`1/l^2`$ for its rank $l$. A point has just one rank per slot, even if it occurs in several branches or at several depths. The total charge is at most $`2C_jq_j`$. At least $`q_j/2`$ candidates have charge at most $`4C_j`$. For such an eligible candidate $x$, the conjunction $`J_{jx}`$ of its tests satisfies

```math
\Pr[J_{jx}(R)=1]\ge v:=\min_j\exp(-4C_j C_{T_j})\gt0,\qquad
|\mathop{\mathrm{supp}}\nolimits J_{jx}|\le O\big(K^2(K+D)\big).
\qquad (27)
```

The first bound uses positive association. Every charged occurrence costs at least $`K^{-2}`$, proving the second bound. This is polylogarithmic for every fixed $r$. All constants may depend on the extracted subsequence, never on the current length.

## One experiment

Draw disjoint lists $`H_j`$ of eligible points, of size $`h_0=\lfloor\sigma k/(4t)\rfloor`$, independently of the other randomness. Draw successively and uniformly from the remaining eligible points of the respective reader. At least $`q_j/4`$ choices remain at each draw, so $`\Pr[x\in H_j]\le4h_0/q_j`$. At any fixed lists the expected fraction passing in each list is at least $v$. The fraction thus reaches $`v/2`$ with probability at least $`v/2`$. By positive association all lists do so simultaneously with probability at least $`(v/2)^t`$.

Use $`a=(t-1)2^t+1`$. Take a sufficiently large fixed $L$ and sample $L$ images of independent uniform polynomials of degree below $c$, with union $V$, and an independent product background. Before relabelling choose the witnesses and private sets by [the common minimization over the background](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background), independently of the lists. Use empty sets on failure in the estimates. Relabel once by an independent uniform invertible affine map. This preserves the seed by postcomposition. From here write $`V,R,E_i,K_i`$ for the relabelled union, background, witnesses and private sets.

With probability bounded below by a constant $`\kappa\gt0`$, there is a word $`R\subseteq X\subseteq R\cup V`$ with winning $`E_i\subseteq X`$ of size at most $k$. The disjoint private sets $`K_i\subseteq E_i\setminus R`$ of size at least $`k/3`$ miss the other witnesses. On varying just these sets inside $X$, the seed accepts exactly when at least one set is full. At least $a$ retained rows have

```math
x_{ij}\in K_i\cap H_j,\qquad J_{j x_{ij}}(R)=1
\quad(1\le j\le t).
\qquad (28)
```

Indeed [the embedding (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) applies for every fixed choice of lists and every sufficiently large private subset of a successful row, using (27), $`h_0=\Theta(k)`$ and the simultaneous passing probability. The [incidence estimate, final paragraph](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/incidence.md#subtract-the-actual-mean) allows **any fixed power** of $`\log m`$ in the support outside $x$. In its notation the error is at most $`k^{3/2}(\log m)^{O_r(1)}`$ before division. The constants are uniform over the lists, so averaging preserves the lower bound.

The relabelled $R,V$ retain their original independent joint law. Conditional on $R$ use [positive transfer (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) on $`z\mapsto g(R\cup z)`$ with an independent mask of density $`\rho`$. Its size condition holds eventually since $`\log n=o(c)`$ and $L$ is fixed. The union of the two masks has density at most $`2\rho`$. Each qualifying image has at least $`s=\lceil k/2\rceil`$ points and there are at most $`m^c`$ images. Thus

```math
\Pr[g(R\cup V)=1]\le m^c(2\rho)^s+O(m^{-2})=o(1)
\qquad (29)
```

using $`g\le h`$ and choosing $`\rho`$ small enough before $L$, since $`c\log m=O(k)`$.

## Discarding the exceptional cases

Keep the experiment unconditioned until the end. The failures of (17) already sum to $`o(1)`$. There is at most one chosen test from (22) per local slot, with its scale determined before sampling. The joint lower errors cost $`O(mr m^{-32})`$.

If some listed point of reader $j$ is in $`E_i\cap Z`$ and the local single-hit condition fails, then $Z$ intersects $`H_j`$ and contains two distinct points of $`E_i`$. The former costs at most $`4Kh_0/q_j`$. The latter costs at most $`\binom K2 k(k-1)/(m(m-1))`$ by affine two-transitivity conditional on the original words. These two events are independent because the rows and map were sampled independently of the lists. Summing over the $L$ original rows and the local slots costs at most

```math
\sum_j LC_jq_j\,O\left(\frac{K^3 h_0}{m q_j}\right)
=O(K^3/k)=o(1).
\qquad (30)
```

In the second cutoff case only, consider the reserved slots at $`T_0`$. The event to exclude is $`Q(E_i)\ge b`$ in any such slot and row. Fix any larger constant integer $T$. At most $`q_j(T)-\sigma k=o(m)`$ of these slots have lost protection by $T$. Use (22) at $`T_0`$ on them, costing $`o(1)`$. Use it at $T$ on those still protected, costing $`O_{\rho,r,t,L}(1/T)`$. The event, first vertices, lists, $L$ and $`\kappa`$ are independent of the choice of auxiliary cutoff. Take the limsup along the retained sequence and then let $T$ grow. This gives $`o(1)`$ without needing any uniform passing probability for growing cutoffs.

## One common loser

Choose an outcome with (28) and none of these failures, including none in (29). Relabel the retained rows by $`[a]`$. For each assignment $`f:[a]\to[t]`$, delete from $X$ all private sets of unretained rows, then delete $`x_{i,f(i)}`$ from each retained row. The resulting $`N_f`$ loses and contains $`R\cup(E_i\setminus\{x_{i,f(i)}\})`$ for each retained $i$, by privacy. All these words and all witnesses have zero control by monotonicity. By (25) and the increasing readout,

```math
F_{f(i)}(E_i)\le F_{f(i)}(N_f)
\quad\text{for every retained }i\text{ and every assignment }f.
\qquad (31)
```

Color each witness by its vector of $t$ answers. At least $t$ share a color since $`a\gt(t-1)2^t`$. Assign each reader one distinct row of that color, completing $f$ arbitrarily. With this single $`N_f`$, any one witness of that color gives (21) by (31). This is the [witness coloring step](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md). The contradiction excludes the infinite sequence. In particular the proof never requires one pair to order the union of the supplied words.
