# A necessary local condition even when the selected bits are biased

Use the [same arbitrary pair of partitions](faces.md) with $`D=\max_{x\in Y} I_A(x)`$. In the ideal experiment activate each position independently with probability $`p\in[a/B,2a/B]`$ for $`a=\lceil n^{1/4}\rceil`$ and the dyadic precision in [the sampling step](faces.md#making-the-input-cheap-without-any-global-independence-claim). Put independent fair bits on active positions and zeros elsewhere to obtain $X$. The tests are fixed before this experiment.

In a left part $U$ let $z$ denote its sampled word and $J$ its active positions. For $`T\subseteq J`$ freeze the rest to $z$. Let $`c_U(T,z)`$ be the smallest binary polynomial degree for a function on $T$ equal to one at the sampled word and supported on words preserving that left answer. This cost is zero when all changes in $T$ preserve the answer, and at most $`|T|`$ by the point indicator. We compute the cost separately for each realization.

**Necessary condition.** If $`D=O(L)`$, then for each fixed $`0\lt\eta\lt 1/2`$ there is a fixed bit $`b_e`$ at every position on the left such that
```math
 \sum_U\mathbb E\!
 \max_{T\subseteq\{e\in J:z_e=b_e\}}
 \left(\eta |T|-c_U(T,z)\right)=O(L).
 \qquad (18)
```
The same statement holds with sides interchanged. The empty set gives zero. In particular, if **every** orientation of the bits gives a sum growing faster than $L$ on just one side, no choice on the other side keeps the isolation price low. The number of positions and the choices of $T$ can both depend on the local word. We impose no covering or uniformity condition on the resulting faces. Unlike the criterion using [fractional face weights](faces.md#the-deterministic-parameter), (18) allows a polynomial cost and tests only one prescribed direction per position.

## The entropy estimate

Consider any rule, independently randomized per left part, that chooses $`T_U\subseteq J`$ after seeing its local activations and word. Write $`T=\bigcup_U T_U`$ and define
```math
 r_{eb}=\Pr(e\in T,\ X_e=b), \quad
 R=\sum_{e,b} r_{eb}, \quad C_*=\sum_U\mathbb E c_U(T_U,X|_U).
```
Let $`h(u,v)=(u+v)H_2(v/(u+v))`$ for binary entropy $`H_2`$ in bits, with $`h(0,0)=0`$. Fix $`0\lt t\lt 1/2`$, $`\lambda=-\log_2(1-t)`$, $`\beta=\log_2((1-t)/t)`$. Then every such rule satisfies
```math
 \sum_e h(r_{e0},r_{e1})-\lambda R-\beta C_*
 \ \le\ \beta D+O(L)+O\!\left(\sqrt{a^3 L(D+L)/H}\right).
 \qquad (19)
```
Constants may depend on $t$ and the fixed bound on parts per $L$. The left side uses only individual position probabilities and left costs. Its validity for arbitrary right intersections uses [the second moment bound](concentration.md).

For any realization, freeze the exterior of $T$. Let $`d_V`$ be the isolation degree on the resulting local right fiber in each right part $V$. Multiply a joint isolator by the chosen left polynomials after restriction. At the sampled point the product remains one, and on the rest of the product of the right fibers it is zero. The [product identity](faces.md#from-a-random-face-to-a-product-of-fibers) gives
```math
 I_A(X)+\sum_U c_U(T_U,X|_U)\ \ge\ \sum_V d_V .
 \qquad (20)
```
The [local sampling comparison](faces.md#making-the-input-cheap-without-any-global-independence-claim) transfers this inequality in expectation to
$`D+C_*\ge \sum_V \mathbb E d_V-o(L)`$
under the ideal law. In detail, on the cheap law the first term in (20) is at most $D$. Each left cost is bounded by $B$ and determined on a fixed part with independent local coins. On the right, discard contributions with more than $`20a`$ active bits in that part before comparison. For each specified active subset, only its left neighbors and the right part are needed, regardless of the selection rule. The same variation and ideal tail bounds as in (15) apply. We never need entropy approximation for the joint law of cheap tables.

In the ideal experiment give each right part the information $`W_V`$ consisting of its active set, selected set and all its unselected values. Define
$`K_V=\mathcal H(X|_{V\cap T}\mid W_V)`$,
where the selected string is in position order. In this notation $`X|_{V\cap T}`$ is a restriction. The [supervisor's monomial mass argument](../../reports/2026-12-27-113944-isolation.md#paying-for-the-selected-test) with bias $t$ gives
```math
 K_V \le 2+\lambda\,\mathbb E |V\cap T|+\beta\,\mathbb E d_V .
```
Indeed for fixed information, send the right color in two bits. Within that fiber and on $m$ selected bits, assign distinct monomials to the words in order of increasing isolation degree, always using monomials of degree at most that degree. This is possible by independence of their point indicators. Give a monomial of size $j$ mass $`(1-t)^{m-j}t^j`$. The assigned masses sum to at most one, so entropy conditional on the color is at most the mean negative binary log mass, bounded by the displayed costs.

### Loss inside an intersection

Independence over left parts splits $`K_V`$ into the sum of the analogous conditional entropies on cells $`U\cap V`$. For each position $e$ in a cell let $`F_e`$ indicate that at least one **other** position of that cell is active. Put $`r_e=r_{e0}+r_{e1}`$, $`\delta_e=\Pr(e\in T,F_e=1)`$ and $`\Delta=\sum_e\delta_e`$. When $e$ is selected and $`F_e=0`$, that cell's information is fixed by this event. The contributions from these events in one cell are disjoint. With zero terms omitted, the entropy chain rule therefore gives
```math
 \sum_V K_V
 \ge \sum_e \left(h(r_{e0},r_{e1})-
             r_e H_2(\delta_e/r_e)-\delta_e\right).
```
Indeed the unconditioned bit entropy given selection is at most the entropy of the extra flag plus the conditional bit entropy given the flag. Charge at most one bit on the bad event. Summing the losses costs $`O(\sqrt{R\Delta})`$ by $`H_2(u)=O(\sqrt u)`$ and Cauchy–Schwarz.

Now $`R\le pN\le 2aL`$. For intersection sizes $`m_{ij}`$ the matching proof of (16)–(17) gives $`\sum m_{ij}^2=O((D+L)B^2/H)`$ even without assuming low degree. Independent activations give
```math
 \Delta\le p^2\sum_{i,j}m_{ij}^2
 =O\!\left(a^2(D+L)/H\right).
```
Combine these estimates with (20) and the entropy upper bound to obtain (19).

## Choosing one direction before seeing the word

Suppose $`D=O(L)`$. The right side of (19) is $`O(L)`$ since $`a^3/H=o(1)`$. Maximize the left side over the local rules, replacing each entropy term by $`h(r_{e0}+\epsilon,r_{e1}+\epsilon)`$ for $`\epsilon=B^{-3}`$. This changes the sum by $`O(N\epsilon\log(1/\epsilon))=o(L)`$, by the continuity bound for $`u\log u`$ on a bounded interval. The feasible probabilities and costs form a compact convex set since each local rule can mix its choices independently. The maximum exists.

At a maximizer, write
```math
 \pi_e(b)=\frac{r_{eb}+\epsilon}{r_{e0}+r_{e1}+2\epsilon}.
```
In the direction of any other rule the derivative is nonpositive. Since the partial derivatives of $h$ are $`-\log_2\pi_e(b)`$, **every** rule with probabilities $`r'_{eb}`$ and cost $`C'_*`$ satisfies
```math
 \sum_{e,b} r'_{eb}\left(-\log_2\pi_e(b)-\lambda\right)
 -\beta C'_*\le O(L).
```
The value of this linear expression at the maximizer is at most the smoothed objective there, since the omitted $`\epsilon`$ terms have nonnegative log loss.

Choose $`b_e`$ with $`\pi_e(b_e)\le 1/2`$. On the positions in (18) the coefficient is at least $`1-\lambda`$. Take $t$ sufficiently close to $`1/2`$ from below so $`(1-\lambda)/\beta\gt\eta`$, possible since the ratio tends to $`1/2`$. Apply the linear bound to the rule taking the local maximum in (18) and divide by $`\beta`$. This proves the necessary condition.

## A use and two limits

Let the left parts have size $B$ except for a possible last part. Give each full part a threshold bit for weight at least $`\lfloor pB/2\rfloor`$ and a second bit of binary degree at most $`a/16`$ on every restriction with at most $`20a`$ active positions and zeros elsewhere. This permits arbitrary behavior at weights above $`20a`$. For **every** right partition and choice of tests,
```math
 D=\Omega(aL).
```
On the threshold's high side select all active zeros. On the low side select all active ones. All changes on the selected set maintain the threshold. Pay only for agreement with the second bit, discarding the part when more than $`20a`$ bits are active. Conditional on one position being active with either value, the other ones have law $`\mathrm{Bin}(B-1,p/2)`$. The probability of being on the side that selects this position is $`1/2+o(1)`$ by the binomial central limit theorem, and the discard probability is $`o(1)`$. Thus $`r_{eb}=(1/4+o(1))p`$ on full parts, $`R\ge(1/2-o(1))aL`$ and the sum of entropies is $`(1-o(1))R`$. Use $`t=1/3`$, $`\beta=1`$ and $`C_*\le aL/16`$ in (19). If $`D\le aL`$ its square root error is $`O(a^2L/\sqrt H)=o(L)`$, giving the bound. The other case already suffices. Taking parity as the second bit forbids all nontrivial monochromatic coordinate faces of the joint left answer.

The entropy loss is essential to the conditional estimate. Selecting all zeros of an active word always leaves a known selected string. For an all-zero background and an OR reader on the other side, its isolation degree is zero regardless of the selected length. A rule keeping only zeros contributes zero marginal entropy in (19).

Finally (18) is a test on the **left functions alone**. It misses a pair whose difficulty is already known. If every left reader gives weight modulo three, take every $`b_e=0`$. Restriction to any $m$ selected zeros leaves the fiber of weights divisible by three. By [exact interpolation](interpolation.md), zero there has isolation degree $`\lfloor m/3\rfloor`$. Multiplying the isolator by a supporting polynomial gives the point indicator on the full cube, so the cost is at least $`m-\lfloor m/3\rfloor`$. Thus every score in (18) vanishes even though [the hybrid argument](hybrid.md) rules out low isolation against **every** right side. Any sufficiency claim for the local condition would be false.
