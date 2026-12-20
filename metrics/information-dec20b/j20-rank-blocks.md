# A paired learner with a separate reference law inside each block

RANK · `j20-rank` · 20 December 2026 · [public prediction](j20-rank-context.md) at `0a66f1e95` · [variation learner](../information-dec20/i20-rank-oneshot.md) at `e6a4beb88`

## Claim

The following two hypotheses can hold on different parts of the same process. At the **interior** of a block, the full conditional law can be arbitrarily ill-conditioned. At the **boundaries**, no small predictor of the entire remaining word is assumed. There can be linearly many blocks. The argument does not multiply approximation factors or reference costs across blocks.

Assume the same observed originals and single independent sibling as in [the public predictor result](j20-rank-context.md). The learner can use a different predetermined cut for each independent original. The law $P$ on $N$ letters of alphabet size at most $q$ has ordinary rank at most $r$ at every full prefix cut. Supply a division into consecutive nonempty blocks. Assume the following.

1. For each **block marginal** alone supply a context update of width at most $D$, started from a fixed initial state for that block. Let $Q$ use the population frequencies for the block as in [the moment condition](j20-rank-context.md#a-sufficient-condition-using-whole-words). The block marginal $p$ satisfies $`\mathbb E_Q(p/Q)^3\le C`$, $`C\ge1`$. The probabilities and any hidden conditional states are unknown.
2. At each cut $i$ **between blocks**, let $`V_i`$ be the span of the true conditional suffix columns $`x_i(w)(u)=P(w\mid u)`$ in $`L^2(\pi_i)`$, where $`\pi_i`$ is the prefix law. Assume
```math
n_i(h)=\sum_w|\langle h,x_i(w)\rangle|\ge\kappa\|h\|_2
\qquad(h\in V_i),\qquad 0\lt\kappa\le1.
\qquad (1)
```

Then at full-word absolute sum accuracy $`0\lt\eta\lt1/2`$ and failure probability $`0\lt\beta\lt1/2`$ the learner returns a rational signed matrix product in sample count, description length and bit work polynomial in

```math
N,\ q,\ r,\ D,\ C,\ 1/\kappa,\ 1/\eta,\ \log(1/\beta)
```

and input lengths. If the full cuts have nonnegative rank at most $r$, use the [same paid transfer](j20-rank-context.md#bit-work-selection-and-deployment) with $`\eta=\varepsilon^2/10^4`$ and half the failure budget. This gives whole-word TV at most $`\varepsilon`$, $`0\lt\varepsilon\lt1/2`$, with work and quantum dimension polynomial in the corresponding parameters and $`2^r`$. All persistent labels are charged and time and horizon can select the instrument. No later sample of the unknown law is required.

The two endpoints of the result are a single long block and single-letter blocks with full observability. The intermediate assertion needs a way to treat a long block as a single observation with possibly exponentially many values, while keeping polynomial work on the letters and using one sibling. The conditional query model of [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) permits choosing histories. The [tensor sketch comparison](j20-rank-context.md#comparison-and-verification) uses rank requirements on chosen sketches. Neither operation is assumed here.

## Observability controls changes of measure

Index cuts by blocks from now on, with endpoints zero and $m$. At the endpoints take the constant probe and observe that (1) holds. On the positive prefix support,

```math
\|h\|_\infty\le\kappa^{-1}\|h\|_2,\qquad
P(X=x\mid u)\le\kappa^{-2}p(x)
\qquad (2)
```

for any $h$ in the starting space and any next block $X$. Indeed the conditional columns of all suffix functions bounded by one form a compact convex set in $`V_i`$ with support function $`n_i`$. By separation it contains the Euclidean ball of radius $`\kappa`$. All such columns are pointwise bounded by one, giving the first assertion. For a nonzero nonnegative block column $c$, use $`\|c\|_2^2\le\|c\|_\infty p(x)`$ with the first assertion. We work only on positive prefix supports.

For a segment $s$ of any number of letters let $`D_s f(u)=P(s\mid u)f(us)`$. The true-map estimate of [the variation learner](../information-dec20/i20-rank-oneshot.md#transport-across-a-run) gives $`\sum_s\|D_s f\|_2\le\sqrt r\|f\|_2`$ on the terminal column span of the segment. This follows by norming the outputs with unit vectors in the starting span. At any prefix, all their squared evaluations are bounded by the sum of squared evaluations of an orthonormal basis. Apply Cauchy–Schwarz under the joint law and integrate this latter sum to get the dimension bound. We use this estimate for entire segments of **true** maps, including the full suffix.

## A long block and a bounded terminal test

Let $L$ be an integer at least $`\max(10^6,N,q,r,D,C,1/\kappa,1/\eta)`$, rounded up from this maximum. Fix an already learned test $`g(w)\in[-1,1]`$ on the portion $w$ following the block. The desired vector at a block word $x$ is the column

```math
Z_x(u)=\mathbb E_P[\mathbf1_{\{X=x\}}g(W)\mid u].
```

We construct bounded-by-a-polynomial tests with true columns $U$, and a known rational vector-valued matrix product $`T(x)`$ satisfying

```math
\sum_x\|Z_x-UT(x)\|_2\le L^{-60},
\qquad
\sum_x\|T(x)\|_2\le qr .
\qquad (3)
```

There are at most $`qr`$ tests for this $g$. The learner never evaluates $U$ at an individual prefix.

Use the estimated reference $H$, survival event $G$ and nested suffix spaces of [the public predictor proof](j20-rank-context.md#right-spaces-measured-by-pairs), with length that of the block and local accuracy $`a=L^{-70}`$. In the Hilbert-space calculation use the base measure $`\pi_i\otimes H`$ on starting histories and block words. The signed density is

```math
Y(u,x)=\mathbf1_G(x)Z_x(u)/H(x).
```

All the cube bounds of that proof hold with $`A=4 C\kappa^{-6}`$, for **absolute values**. For the final word use (2) and domination by $H$ on surviving words. At an internal cut with partial block word $z$, the prefix ratio is $`P(z\mid u)/H(z)`$ on past survival and zero otherwise. Apply (2) summed over extensions and Jensen for the marginal block ratio. All estimates are under the indicated base measure. The lost part of the left side of (3) due to pruning is at most $`\kappa^{-2}p(G^c)\le\kappa^{-2}a/4`$ by (2).

At an internal cut the expanded basis and the remaining survival indicator depend only on the current context and the rest of the block. Multiply each clipped test by $g$ on the subsequent letters. Its conditional means given the entire prefix still have rank at most $r$ in each context by the **full** rank promise. The original and sibling have independent remaining blocks and continuations given that prefix, so their products estimate the required Gram as before. Equations (4)–(6) of [that proof](j20-rank-context.md#why-the-losses-add) now apply. The absolute cube controls clipping of the expanded basis even for signed $Y$. Use $`k=qr`$, $`b=a^2/(100N)`$, $`B=\lceil A(k/b)^{3/2}\rceil`$ and $`\zeta=b^2/(2AD k^2B^2)`$. In particular $`B\le L^{240}`$.

At the start of the block keep the entire expansion $`v_j(x)`$ as in that proof. Here no root averages are taken. Use auxiliary tests

```math
\mathbf1_G(x)[v_j(x)]_{[-B,B]} g(w)
\quad\text{and set}\quad T_j(x)=H(x)v_j(x).
```

The true columns $U$ are exactly the clipped expansion coefficients of $Y$ as functions of the earlier history. Hence the squared projection and clipping loss in $`L^2(\pi_i\otimes H)`$ is at most $`4Nb`$. By Cauchy–Schwarz in $H$ this contributes at most $`a/5`$ to (3). Orthonormality gives $`\sum_x\|T(x)\|\le\sqrt k`$. Both (3) and evaluation of $T$ follow. Importantly the **only observations at the start** needed later are pair products of tests on the full suffix. Those use fresh trajectories independent of the ones used for the internal Gram estimates. There is no use of a third suffix on any original.

## Keeping the number of terminal tests bounded

Use at most $`M=L^{10}`$ probes of modulus one or less per boundary, including a single constant at the endpoints. Suppose $`F_+`$ consists of tested columns at the next boundary. Concatenate (3) for its probes to obtain $U$ and a block diagonal rectangular $T$ satisfying

```math
\sum_x\|D_x F_+-UT(x)\|_{\rm op}\le L^{-50},
\qquad \sum_x\|T(x)\|_{\rm op}\le L^{12}.
\qquad (4)
```

The auxiliary dimension is at most $`L^{12}`$. All local Grams among columns of $U$ and the current bounded probes $F$ can be learned to entry tolerance $`L^{-1000}`$ on fresh pairs. Use symmetric estimates on diagonal blocks. The columns of $U$ can be large, so we first select a small bounded frame.

Denote the already learned next coefficients by $`b_+(w)`$, with final scalar one. At the present boundary use

```math
y(x,w)=UT(x)b_+(w).
```

The induction below gives **before selection** that

```math
\sum_w\|b_+(w)\|_2\le10r,\qquad
\sum_{x,w}\|y(x,w)-x_i(xw)\|_2\le L^{-40}.
\qquad (5)
```

Start with $F$ empty at internal boundaries. Put $`B_U=U^\top U`$ and $`C_U=U^\top F`$, where transposes on functions use the actual prefix inner product. Test the estimated matrix

```math
\widehat C_U\widehat C_U^\top -2\widehat B_U+L^{-34}I
\qquad (6)
```

for a strictly negative direction. Its operator error relative to the same expression with exact Grams is at most $`L^{-600}`$ by the size bounds above, in particular $`\|U\|_{\rm op}\le L^{246}`$ and $`\|F\|_{\rm op}\le L^5`$. If a rational negative direction $v$ exists, append the test

```math
g_{\rm new}(x,w)=\mathrm{sign}\!\left(v^\top\widehat B_U T(x)b_+(w)\right).
```

Use either sign at zero. If there is no negative direction, keep $F$. This uses the negative-direction idea of [the variation learner](../information-dec20/i20-rank-oneshot.md#discovering-the-tests) with the auxiliary tests replacing a list over block words.

**Stopping.** Suppose a unit $h$ at this cut has $`\|F^\top h\|\lt1`$. By (1), $`\kappa h`$ is a conditional column of a bounded suffix test. By (4)–(5) it is within $`L^{-40}`$ of $`Uv`$ for $`\|v\|\le10rL^{12}\le L^{14}`$, by summing $y$ against that test. Thus $`\|Uv\|\ge0.99\kappa`$ and $`\|F^\top Uv\|\le1.01\kappa`$. The regularizer costs at most $`L^{-6}`$ and the estimation perturbation at most $`L^{-572}`$, contradicting nonnegativity in (6). Thus the least singular value of $F$ onto the true space is at least one.

**Progress.** Normalize a detected direction to length one for analysis and write $`h=Uv`$. Then $`2\|h\|^2\ge\|F^\top h\|^2+L^{-34}/2`$, so $`\|h\|\ge L^{-17}/2`$. The scores inside the sign differ from $`\langle h,x_i(xw)\rangle`$ by total absolute error at most

```math
\|h\|L^{-40}+L^{-980}\,10rL^{12}\le\kappa\|h\|/10 .
```

By (1) the new column $f$ has $`\langle h,f\rangle\ge\kappa\|h\|/2`$. Thus $`\langle f,(I+FF^\top)^{-1}f\rangle\ge\kappa^2/12`$ by Cauchy–Schwarz. Each addition increases $`\log\det(I+FF^\top)`$ by at least $`\kappa^2/24`$, whereas the whole potential after $M$ tests is at most $`r\log(1+M)`$. This excludes exhausting the cap.

## Transport and bit work

After stopping use $`G=F^\top F`$ and the coefficient rule

```math
b_i(xw)=(\widehat G+L^{-120}I)^{-1}\widehat C_U^\top T(x)b_+(w).
```

This includes the scalar constant frame at cut zero. The exact ridge map applied to $y$ has norm at most $`\|y\|`$ and reconstruction error at most $`L^{-120}\|y\|`$ by the lower singular bound on the full true space. The computed coefficient matrix multiplying $T$ differs from the exact one by at most $`L^{-400}`$ in operator norm. Indeed the inverse norms are at most $`2L^{120}`$, the Gram errors at most $`L^{-980}`$ and $`\|C_U\|\le L^{251}`$, so the claim follows by subtracting inverses. By (4)–(5), the total local reconstruction loss relative to $`D_x F_+ b_+(w)`$ is at most $`L^{-45}`$, and $`\sum_{x,w}\|b_i(xw)\|\le10r`$ since the true columns have summed norm at most $`\sqrt r`$.

To verify (5) inductively, start with the final coefficient one. At each step, transport previously incurred local errors back by unbroken products of the true maps and use (4) once at the current step. The total error in $y$ is bounded by $`N\sqrt r L^{-45}+10r L^{-50}\le L^{-40}`$. Thus (5) indeed precedes the choice of $F$. At the empty prefix the signed answer has absolute sum error at most $`N\sqrt r L^{-45}\lt\eta`$.

All matrices are polynomial size. Each $T$ is a direct sum over at most $M$ rational block products, with width at most $`MDqr`$ by (3) and the context update. Joining the boundary coefficient matrices gives a signed matrix product without enumerating a block. Negative vectors and inverses use rational elimination as in [the earlier bit argument](../information-dec20/i20-rank-oneshot.md#complexity-normalization-and-verification-on-data). The observed pair products for the boundary Grams have modulus at most $`L^{480}`$. For entry error $`e=L^{-1000}`$ truncate to dyadics within $`e/2`$ and use at least $`8 L^{960} e^{-2}\ln(2J/\beta)`$ words per fresh batch. For all estimates one may take $`J=L^{60}`$ as a bound on the number of scalars by the displayed caps and the estimation counts of [the interior calculation](j20-rank-context.md#bit-work-selection-and-deployment). Give each estimated scalar failure budget $`\beta/J`$. Use ceilings and integer logarithm upper bounds throughout. The signs are computed on one block and one subsequent coefficient product. They involve no calls to the earlier data. Likewise each auxiliary test uses only a stored right basis and a bounded terminal test. Stored terminal tests are signs of rational products or constants. Bit lengths add polynomially along a path by clearing denominators per layer. On exhausting a cap or encountering a failed inversion, return a fixed fallback. All work is polynomial even if the bounds are violated.


## A dependent family outside both separate guarantees

Take $`2^d`$ blocks indexed by $i$, with $`d\to\infty`$. Use a separate first singleton block emitting a fair sign $`Z_0`$. Within block $i$ emit the following letters.

1. A pair $`(A_i,B_i)`$ of fair signs on two successive sites with correlation $`2^{-i}`$, independent of everything else.
2. The [precision and index experiment](j20-rank-context.md#tests-of-the-premise) with $d$ numbers of $d$ bits each, uniform index and Bernoulli readout. Take independent copies between blocks.
3. A sign $`Z_i`$ with conditional mean $`Z_{i-1}\chi_i/2`$ where $`\chi_i`$ is the parity sign of the $`d^2`$ number bits in this block. The update uses fresh randomness.

The sign at the preceding boundary remains uniform independently of the new independent variables. Each block marginal thus has a fair last sign independent of the rest. Use a public context that remembers the first sign through the second site and then resets to a single value. The only loss relative to the marginal is the index readout. The unconditional chance of a one is $`(1-2^{-d})/2`$, at least $`1/4`$. Thus the block ratio is at most four and $`C=16`$ suffices. Every internal boundary has column space spanned by one and $`Z_i`$. The next parity times the next boundary sign has conditional mean $`Z_i/2`$. Testing these two columns gives $`\kappa=1/3`$ in (1) since $`\max(|a|,|b|/2)\ge\sqrt{a^2+b^2}/\sqrt5`$. A classical instrument uses $`O(d)`$ states by keeping the index readout control together with a running sign and the single pair bit as needed. Thus full nonnegative ranks are $`O(\log N)`$.

The list of prediction vectors for the index readout at each block is still bounded by the public state count, irrespective of the earlier signs. The same grid count in [the public predictor test](j20-rank-context.md#tests-of-the-premise) shows that no polynomial-width public predictor achieves a polynomial global third moment. Nor is there an inverse-polynomial variation gap of the form [previously required at every cut](../information-dec20/i20-rank-oneshot.md#the-gap). Immediately after $`A_i`$, the suffix columns span the four orthonormal functions

```math
1,\quad A_i,\quad Z_{i-1},\quad A_i Z_{i-1}.
```

Indeed the associated bounded tests are one, $`B_i`$, $`\chi_i Z_i`$ and their product, with respective multipliers $`1,\delta,1/2,\delta/2`$, $`\delta=2^{-i}`$. These variables suffice for all predictions. Thus every unit vector has variation at least $`\delta/4`$, while $`A_i`$ itself has variation exactly $`\delta`$ by independence of the other variables. For any proposed inverse-polynomial strong threshold choose $i$ with $`\delta`$ at least one quarter of the threshold and strictly below it. The previous tiny weak threshold excludes any nonzero weak space. The full space then fails the strong threshold. The same construction permits unknown parity subsets in the update.

This example separates the **hypotheses**. It provides no lower bound against a different learning algorithm. The natural next question is how to find or bypass an observable boundary when long stretches lack both a good reference and the lower bound (1).

## Checks

[Python](j20-rank-blocks.py) checks signed block expansion, the distinction between a start sibling and a second suffix at an internal cut, repeated sign selection and composition on linked binary blocks. [Lean](j20-rank-blocks.lean) checks the scalar domination, sign test and progress arithmetic at trust zero. The projection theorem, exact span comparisons, elimination, bit bounds and induction are by hand. Independent review and priority are separate.
