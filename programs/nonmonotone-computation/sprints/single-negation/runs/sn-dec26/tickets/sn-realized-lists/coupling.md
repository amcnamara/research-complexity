# A distribution supported on the remaining exceptions

There is another sufficient condition for an exponent below $`4/3`$. It allows a test to make errors on either side. Its advantage is measured on a **coupling supported on exceptional pairs**, after the lists have been fixed. The number of neighbors carrying substantial conditional probability will matter.

## Price of ranking the exceptional pairs

Work on [the exact sets or a promise](signals.md#inputs). More generally consider any nonempty two sides $`Y',Z'`$ of those sets, with positive separator price $`M'`$, and restrict the union of exceptional edges to them, calling it $E$. Use the original $R$, which still bounds the price of any product in these sets that avoids $E$.

Fix an integer $`1\le q\le 2^m`$. Call a distribution $`\mu`$ on $E$ spread if for every edge

```math
q\mu(y,z)\le \alpha(y),\qquad q\mu(y,z)\le\beta(z),
\qquad (25)
```

where $`\alpha,\beta`$ are its marginals. In particular no conditional atom in either direction exceeds $`1/q`$ where the conditioning is defined. For positive tests $P$ put

```math
\begin{aligned}
G_\mu(P)&=\mathbb E_\mu[P(y)-P(z)],\quad
D_\mu(P)=\Pr_\mu[P(y)\ne P(z)],\\[0pt]
\sigma&=q^2(R+1),\quad c(P)=\sigma+S_0(P),\quad
B_\mu(P)=\frac{(G_\mu(P)_+)^2}{D_\mu(P)} .
\end{aligned}
```

Take $`0/0=0`$. Here $`c(P)`$ is the cost in the ranking argument only. All original prices still use $a$. There is an absolute constant $`K_0`$ with the following alternative.

1. If no spread law exists, $`M'+1\le O(d^8)\sigma`$.
2. Otherwise **one** spread law satisfies, simultaneously for all positive tests,

```math
(M'+1) B_\mu(P)\le K_0 d^9 \left(S_0(P)+\sigma\right).
\qquad (26)
```

In particular for $`q=1`$ a large ratio requires a hard distribution **on the actual edges**, even if an optimizing independent pair for [the earlier score (2)](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#the-positive-comparison) almost never sees those edges. We adapt SYNTH's directed score and sampling argument there. The new ingredients are the conditional atom bound, using the coupled disagreement as denominator, and converting a rank on most edges to one answer with the aid of product queries.

## What can be left unordered

A graph admitting no spread law has no nonempty subgraph of minimum degree at least $q$ on both shores. Uniform mass on the edges of such a subgraph would suffice. Conversely the support of any spread law has these degrees on its incident vertices. Repeatedly remove a vertex of degree below $q$ and direct its remaining edges outward. The edges thereby split into two parts, one of winner degree below $q$ and one of loser degree below $q$.

For any product on which the only exceptional pairs are of this form, the [bounded-degree assembly](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/bound.md#separating-with-bounded-degree-on-just-one-side) works twice. First bound the cost of each product avoiding the first part. Only the second part can remain there, so the bound is $`O(d^4 q(R+1))`$. Apply the assembly again using these bounds as prices of the first part's avoiding products. The result is $`O(d^8)\sigma`$, including empty parts. This proves case 1.

Now let $`s(x)`$ be an integer score in $`[0,J]`$ with all the thresholds $`[s\ge j]`$ available as positive outputs. Suppose just the edges with $`s(y)\le s(z)`$ admit no spread law. For each $`0\le j\le J`$ take a separator $`Q_j`$ for

```math
\{y\in Y':s(y)=j\}\ \times\ \{z\in Z':s(z)\ge j\}.
```

Every exceptional pair here is unordered. Each separator costs at most $`O(d^8)\sigma`$ by the preceding argument. Then

```math
\bigvee_{j=0}^J ([s(x)\ge j]\land Q_j(x))
\qquad (27)
```

is correct. A winner uses its own level and a loser is rejected by every term, regardless of query behavior elsewhere. Equality of the score to a specified level is used only to choose the queries. No equality test on the evaluated input is needed.

## A single sampled order

Suppose a spread law exists. Set $`\lambda=\min_\mu\max_P B_\mu(P)/c(P)`$ over these laws. All functions may be represented by cheapest circuits. The sets of tests and of pairs are finite. The spread laws form a compact polytope. The score extends continuously through $`D=0`$ since $`|G|\le D`$. An optimal separator gives

```math
\frac1{\sigma+M'}\le\lambda\le\frac1{\sigma}.
```

Use actions $`(P,u)`$ for $`u=2^{-j}`$, $`1\le j\le 4d+4`$. For $`X=P(y)-P(z)`$ the payoff is $`(uX-u^2 X^2)/c(P)`$. Against any spread law choose a maximizing test. Its unnormalized optimum over $u$ occurs at $`u_*=G/(2D)\in[\lambda/2,1/2]`$, since $`G\ge B_\mu(P)\ge\lambda`$. We have $`R,M'\le2(2^m-1)`$ by direct monotone completion. Thus the grid contains a value between $`u_*/2`$ and $`u_*`$. It gives payoff at least $`\lambda/8`$.

Finite minimax, equivalently using the vertices of the polytope, gives an action law with that lower bound against every spread law. Divide its probabilities by $`c(P)`$ and normalize. If the resulting mean cost is $v$, the multiplier normalizing this division is $v$. Under the resulting law write

```math
h(y,z)=\mathbb E[uX-u^2 X^2],\qquad \gamma=\lambda v/8.
```

Thus $`\mathbb E_\mu h\ge\gamma`$ for every spread law. In particular $`\gamma\le1`$. The edges where $`h\lt\gamma`$ admit no spread law supported entirely there.

Draw $`J=\lceil 10d/\gamma\rceil`$ independent actions. For $`h\ge\gamma`$, the bound $`e^{-w}\le1-w+w^2`$ for $`|w|\le1/2`$ gives

```math
\Pr\left[\sum_{\ell=1}^J u_\ell X_\ell\le1\right]
\le\exp(1-J\gamma).
```

By a union bound and Markov fix successful draws with total $c$ cost at most $`4Jv=O(d/\lambda)`$. Use $`s(x)=\lfloor\sum_\ell u_\ell P_\ell(x)\rfloor`$. Every edge with $`h\ge\gamma`$ is strictly ordered even after flooring. Hence (27) applies.

To get all integer thresholds simultaneously, sort each fractional binary column with the incoming unary carries from lower places. Each $`P_\ell`$ enters just one column. Every second sorted bit supplies a carry to the next place. The carries into the units place, sorted, give all positive integer thresholds of the floor, padded by zeros if needed. This is the [positive carry construction used by SYNTH](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#from-a-mixture-to-one-exact-circuit) stopped at the units place. The sum of column lengths is at most $`2J`$ by halving. Binary sorting costs $`O(Jd^2)`$ since $`\log(2J)=O(d)`$ from the bound on $`\lambda`$. The queries and joins cost $`O(d^8)(J+1)\sigma`$, at most $`O(d^8)Jv`$. This proves $`M'+1\le K_0 d^9/\lambda`$ and (26).

## Testing actual lists on that law

Let $`T\lt 2^m`$ and use the single positive comparison $C$ obtained by OR over [the list comparisons (2)](signals.md#why-real-lists-allow-this-substitution). Let $A$ be its gate count, at most $`O(d^3 T)`$. Put

```math
\eta=\frac{K_0 d^9(A+\sigma)}{M'+1}.
```

The same law from (26) satisfies

```math
\Pr_\mu[C(y,\bar z)=1]=1,\qquad
\Pr_{\alpha\times\beta}[C(y,\bar z)=1]\le 3\eta .
\qquad (28)
```

To see the second bound, fix a first word $`z'`$ in the losing side. The test $`x\mapsto1-C(z',\bar x)`$ is positive by duality and accepts every winner. Its gap equals its disagreement. By (26) its rejection probability under $`\beta`$ is at most $`\eta`$. Thus the acceptance probability $r$ of the comparison under $`\beta\times\beta`$ is at most $`\eta`$. Now fix the second word and apply (26) to the positive test in the first word. Average over the second word from $`\beta`$ and use Cauchy–Schwarz. Writing $p$ for the forward product probability, this gives

```math
(p-r)_+^2\le\eta(p+r),
```

since each disagreement is bounded by the sum of the two acceptance rates. Hence $`p\le3\eta`$. In particular the total variation distance between the law and its independent version is at least $`1-3\eta`$. The same estimate applies to the **entire** exceptional set as an upper bound on independent mass. The first equality uses support on the given incidences. The inequality needs vanishing on all reversed pairs. A circuit merely recognizing a forward graph has no such guarantee.

There is a test for second-word predictions even if they are sometimes invalid. For any jointly positive vector $`x\mapsto\overline{v(x)}`$ of size $`P_0`$, let $`p_v`$ be the probability under $`\alpha`$ of reaching a neighbor from the winner as in [the prediction condition](sampling.md#a-condition-on-the-remaining-graph). Let $`r_v`$ be the probability under $`\beta`$ of failing to send the loser above some original winner. Applying (26) to the substituted comparison gives

```math
(p_v-r_v)_+^2\le
\frac{K_0 d^9(A+P_0+\sigma)}{M'+1}(p_v+r_v).
\qquad (29)
```

Indeed the actual winning acceptance is at least $`p_v`$ and the losing acceptance is at most $`r_v`$. The function $`(s-t)_+^2/(s+t)`$ increases in $s$ and decreases in $t$. This also proves (29) for averages of these probabilities over maps of mean size $`P_0`$, by Cauchy–Schwarz on the individual gap bounds. There is no cost here for requesting different tests against the law. It is chosen once.

## A sufficient condition and a necessary obstruction

Set $`q=\lceil t^{1/6}\rceil`$. The direct bound suffices if $`T\ge 2^m`$, so this $q$ is in range. Suppose for a fixed polynomial $`p(d)\ge1`$, **each** law (25) on the exceptional pairs admits a positive test $P$ with

```math
S_0(P)\le p(d)(T+R),\qquad B_\mu(P)\ge\frac1{p(d)t^{1/6}}.
\qquad (30)
```

The test can depend on the law. One can instead require that each such law admits a distribution of maps of mean price at most $`p(d)(T+R)`$ with $`p_v\ge1/(p(d)t^{1/6})`$ and $`r_v\le p_v/2`$ on average. Indeed (29) then has ratio at least $`p_v/6`$. Use $`Y'=Y,Z'=Z`$ for now.

Under either condition, (26) or (29) on the **single** spread law forces

```math
M\le\mathrm{poly}(d)t^{1/2}(T+R),\qquad
\frac{M}{a}\le\mathrm{poly}(d)\left(\frac{T+R}{a}\right)^{6/5}.
\qquad (31)
```

Here $`q^2\le4t^{1/3}`$, $`T\ge t`$ and the last step is [the elimination (10)](sampling.md#eliminating-the-slot-parameter). If there is no spread law, case 1 gives the first bound directly. More generally using $`q=\lceil t^\xi\rceil`$ and score at least $`1/(p(d)t^\delta)`$ gives exponent $`2(1+\rho)/(2+\rho)`$ for $`\rho=2\xi+\delta\lt1`$ and $`\xi,\delta\ge0`$.

**After grouping.** The same conditions need only be imposed on the remaining incidences of [the hard-set deletion](sampling.md#it-suffices-to-check-sparse-residual-incidences). Unless the direct or preparation bound already suffices, that remaining product costs $`M'\ge\Omega(M/d)`$, since otherwise attaching the reserved repairs contradicts hardness. Choose the bounded outgoing degree orientation and the deletions before testing (30). The remaining winner degree is $`O(d^6 t)`$ and for each individual list there are at most $`L=O(d^4)`$ outgoing neighbors at each point. For every law (25) on those edges the probability of edges of any fixed list $i$ is at most

```math
\mu(E_i)\le 2L/q.
\qquad (32)
```

Charge each directed edge of that index to its tail using (25), and sum first over each shore. This gives a lower bound $`q/(2L)`$ on the number of indices needed to cover even the support of the law. All the tests in (26) and the comparisons in (28) still act on the original inputs.

In particular, to defeat (31) by more than every length polynomial, the example must allow a law spread at **both** ends, hard in the directed sense (26), with the conditional and independent probabilities separated as in (28), and with no affordable prediction giving the advantage in (29). To quantify this, on a subsequence with $`M/(a((T+R)/a)^{6/5})`$ superpolynomial, $`M/(t^{1/2}(T+R))`$ must also be superpolynomial by (10). Then for the residual law $`\eta`$ is smaller than $`t^{-1/6}`$ times every inverse length polynomial, as is the upper bound on the ratio in (29) for polynomial relative map cost. Conditions (30) and [the earlier pointwise hit condition (6)](sampling.md#a-condition-on-the-remaining-graph) are two separate tests. Neither is asserted for all lists.
