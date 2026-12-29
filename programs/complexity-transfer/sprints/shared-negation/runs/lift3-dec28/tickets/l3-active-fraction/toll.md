# An activation test with a variable price

Use the [same experiment](order.md#exact-cost-of-using-the-two-counts) and let $`1\ll g\le\ell`$, $`M=\lfloor P/g\rfloor`$, $G=16g$. The target is a single bank with $T=16P$ positive pairs, joint price $`o(P^8)`$, equal counts on every $`y\in Y`$, and at least $`1+\lfloor b(x)/M\rfloor`$ hits on every $`x\in X`$. Assume both sides nonempty, since otherwise a constant suffices for the residual.

The criterion below has two versions. A linear charge gives this target and $`O(M\log_2(1+g))`$ levels. A quadratic charge gives the target and $O(M)$ levels. It allows test-dependent costs and false hits. The choice of test may depend on the challenged laws. There is no score or choice supplied to the final circuit.

## Test class and quantifiers

Fix any positive raw DAG of size $`s_0=o(P^8)`$ once before the laws, possibly empty. A trial adds $`s_i`$ binary gates and gives positive bits $`A_i,B_i`$ with $`B_i\le A_i`$ on the full cube. Write $`D_i=A_i-B_i`$. The subtraction describes the event, with no arithmetic assumed of the hardware. Choose a base price $`1\le S=o(P^6)`$ and charge $`c_i=\max(1,s_i/S)`$. Include the zero trial with charge one.

For **every** pair of laws $`\mu,\nu`$ on $X,Y$ ask for a trial with

```math
 P(\mu D_i-2\nu D_i)-G\mu B_i\ \ge\ c_i . \qquad (1)
```

Here $`\mu D_i`$ denotes expectation. For the stronger level bound replace (1) by the following test. For every such pair and **every** function $`\lambda:X\to[0,G]`$ with $`\mu(\lambda^2)\le1`$, require a trial with

```math
 P(\mu D_i-2\nu D_i)-2G\mu(\lambda B_i)
 \ \ge\ c_i(1-\mu(\lambda^2)). \qquad (2)
```

A trial can depend on all three objects. The right side lets a higher price consume more advantage. The two conditions use different charges, and only (2) is used for the stronger conclusion. The null trial handles $`\mu(\lambda^2)\gt 1`$ automatically. A sufficient version of (2) with no function as input is $`P(\mu D_i-2\nu D_i)\ge c_i+2G\sqrt{\mu B_i}`$, by Cauchy. This simplification can be more demanding than necessary.

## One common mixture

Thin each trial independently by running it with probability $`1/c_i`$ and using zero otherwise. This costs at most $S$ extra gates in expectation. In the test divide by $`c_i`$, so the hit and veto terms become the expected thinned values.

There is then one mixture of these thinned trials. Write $`p_z`$ for its hit probability and $`q_z`$ for its veto probability at an input $z$. For every $`x\in X,y\in Y`$ it satisfies

```math
 P(p_x-2p_y)\ge 1+f(Gq_x),\qquad
 f(t)=t\ \text{in (1)},\quad f(t)=t^2\ \text{in (2)} . \qquad (3)
```

For (1) this is finite minimax. For (2) use coordinates $(x,y,r)$ with $`0\le r\le G`$ and linear payoffs

```math
 P(D_i(x)-2D_i(y))/c_i-2G r B_i(x)/c_i-1+r^2.
```

Any law over these coordinates induces the two marginals and $`\lambda(x)=\mathbb E[r\mid x]`$, arbitrary on zero-mass points. Jensen gives $`\mathbb E r^2\ge\mu(\lambda^2)`$. The test supplies a nonnegative average. Apply finite minimax to any finite collection of constraints. Only finitely many trial pairs of Boolean functions occur for fixed order. For each keep the least cost because any constraint with positive right side permits replacing a successful trial by a cheaper identical one. The null trial covers the other laws. Compactness of the finite simplex now gives one mixture satisfying all constraints. Maximizing $`2rGq_x-r^2`$ at $`r=Gq_x`$ proves (3). Conversely any mixture of thinned trials with (3) implies the law test by averaging and the same tangent inequality. This converse concerns the chosen menu and charges.

## Compress the sampled list to linear length

Take $`N=4096P^2`$ independent draws from this mixture and count the resulting upper and lower bits as $`a_0,b_0`$, with $`d=a_0-b_0`$. A list of price at most $`s_0+4NS`$ simultaneously achieves

```math
 \begin{aligned}
 d(x)&\ge3Np_x/4,\qquad b_0(x)\le2Nq_x+N/P &&(x\in X),\\[0pt]
 d(y)&\le5Np_y/4+N/(16P) &&(y\in Y).
 \end{aligned}
```

Indeed the first lower tail costs at most $`\exp(-Np_x/32)`$ by the Bernoulli bound, with $`p_x\ge1/P`$. One can also use Markov on $`\exp(-d/4)`$ and $`1-e^{-1/4}-3/16\gt 1/32`$. For either upper tail use Markov on the exponential of one quarter the count. The log moment is at most $N$ times the individual rate times $`(e^{1/4}-1)`$, and $`e^{1/4}-1\lt 5/16`$. The probabilities are at most $`\exp(-N/(4P))`$ for the veto bound and $`\exp(-N/(64P))`$ for the negative hit bound. A union bound over at most $`2^P`$ words leaves room for the price exception of probability at most $1/4$ by Markov. The fixed list is deterministic. Common gates of the preselected DAG cost once. Additional gates were charged even when a sampled trial could have been reused.

Take the fixed integer $`d_0=\max_{y\in Y}d(y)`$ and step $R=N/(16P)=256P$. By (3),

```math
 d(x)-d_0\ge \frac{N}{4P}(1+f(Gq_x)).
```

Output exactly $16P$ pairs indexed by $`1\le j\le16P`$:

```math
 B'_j=[b_0\ge jR],\qquad
 A'_j=B'_j\lor[a_0\ge d_0+jR]. \qquad (4)
```

Thus $`b=\lfloor b_0/R\rfloor`$, and $a$ is the larger of $b$ and $`\lfloor(a_0-d_0)/R\rfloor`$. This forces equality on all $Y$, even if the trials had false hits. Counting both lists with two triangular tables and adding the ORs costs at most $2N(N+1)+16P$ binary gates. In particular the physical bank size is $`o(P^8)`$. Multiplicity and the shift of the thresholds do not require duplicated signed computations.

On $X$ put $`z=gq_x`$. Then eventually

```math
 b/M\le 64z+1,\qquad
 a-b\ge3+4 f(16z).
```

The first inequality uses $`M\ge P/(2g)`$ and $`16/M\le1`$. The second allows one floor loss. For (1) the difference strictly exceeds $b/M$. For (2) we have $`3+1024z^2\gt 1+64z`$ and $`3+1024z^2\ge1+(1+64z)^2/8`$. Thus (4) gives the exact active fraction requested in both cases. [The regional conversion](order.md#full-decision-at-the-literal-price) uses both $`F_-,F_+`$ and gives one correct decision on the full closures. By [the level estimates](order.md#linear-and-quadratic-requirements-on-the-same-wires), (1) reaches $`\ell-\log_2 g+\log_2\log_2 g+O(1)`$ and (2) reaches $`\ell-\log_2 g+O(1)`$. At a general base price $`S=O(P^a)`$, $`s_0=O(P^c)`$, the same calculation works at every fixed exponent above $`\max(a+2,c,4)`$. The estimates hold on precisely the orders supplying the respective law test.

## Supply trials by the paid controller

Use [the earlier signed supports](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/control.md) with control cut counts $`b_l`$ and weighted data budget $W$. Let $s$ now denote the score, taking $`b_*=1+\sum_l b_l+\lfloor W/w\rfloor`$ possible indices with $`w=\Theta(\ell)`$. [Removing large supports](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/mixed.md#restrict-a-few-arguments-instead-of-computing-large-compensation-lists) costs $`O(P^5 b_*)`$ for one positive simulation $`\widehat H_j`$ on $s=j$. The signed controller can change all later masks. A trial takes

```math
 B_i=[s\gt j],\qquad A_i=B_i\lor([s\ge j]\land\widehat H_j).
```

Its contribution to either law test is measured by the probability of $`s=j,H_j=1`$, and the cost in the left side is the mass of **all higher scores**, with the indicated weighting in (2). Different $j$ can use different $`H_j`$. Only their own cells must be correct for an individually sound application. No global positive classifier is required. For $`S=P^6/\omega`$ with $`1\ll\omega\le\ell`$, the charge above is at most $`\max(1,O(\omega b_*/P))`$. When the whole library was built in advance, even all $O(P)$ score tests on a single such controller cost $`O(P^5 b_*^2)=O(P^7)`$ and can be shared inside $`s_0`$. Its outputs can then be sampled at charge one.

This receiver uses the [earlier relative sampling argument](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) and compares different prices as in [the mixed trial report](https://github.com/amcnamara/research-complexity/blob/2b0c31bcc67911d01dc44a33ca699753f8fdcf50/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-023129-mixed.md#one-sufficient-inequality). Here the extra term weights positive-side veto activity. Coverage with these charges for every law on the full residual remains open.
