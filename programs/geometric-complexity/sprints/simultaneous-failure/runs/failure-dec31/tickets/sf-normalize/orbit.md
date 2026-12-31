# A normalization on forward prices and the cost of approximate removal

**NORMALIZE · author structural lower bound.** A common summand can have unbounded width on the reverse rows in [the price charge](valuation.md) at `77820d999a1d9b22c89a977c11c90fa0aef377dc`. Averaging over cut symmetries absorbs those rows into the forward average with an explicit multiplier. This gives a cost test **unchanged under positive padding**, a second way to obtain the signed contacts, and a quantitative obstruction even to approximately recovering the target as a sum of arbitrarily many pieces. The input is the [BALANCE split](../sf-balance/prices.md#1-an-explicit-family-and-a-cost-for-excluding-it) at `8ea99ba25464ee6f14095bccf0e16c163ddc768d`. It has no independent verdict here.

## 1. The two averages

Use $`C=C_n`$, $D=n(n+1)/2$ and the symbols $`k,m,u,t,\kappa,\pi,\sigma,w_A,P_B^*,\bar w,\mu`$ from [Section 1](valuation.md#1-the-extra-input-on-the-reverse-prices). In particular $`\mu=\kappa(1+2t)(1+m+\binom m2)D^{-6}`$. Use the [cut coordinates](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/adaptive-triples/restriction.md#the-width-hypothesis-and-its-quantifiers) of revision `efd523625971d9726522bb4ba81aa54c25be3349`. These are $`y_{0i}=x_i`$, $`y_{ij}=x_i+x_j-2x_{ij}`$ for $`i,j\ne0`$. This is an invertible linear map, used on every body, with prices expressed in the dual coordinates. Vertices of $C$ are all cut indicators of $n+1$ labels.

Put $`o=(1/2,\ldots,1/2)`$. Let $G$ consist of label permutations and changes of signs on edges $ij$ by $`\epsilon_i\epsilon_j`$ with arbitrary vertex signs. Thus $`y\mapsto o+g(y-o)`$ preserves $C$ for $`g\in G`$. The linear parts are orthogonal and $`\mathbb E_g g=0`$ under the uniform law. Use independent uniform $g$ in the two support averages

```math
 \begin{aligned}
 A(X)&=\mathbb E_{g,A} h_X(gw_A),\\[0pt]
 B(X)&=\kappa\mathbb E_{g,B} h_X(gP_B^*)+
                    (1-\kappa)\mathbb E_g h_X(g\bar w).
 \end{aligned}
```

The arguments of $A(X),B(X)$ distinguish the functionals from the subsets. Both averages are translation invariant, Minkowski additive, continuous and nonnegative. In particular $A(X)=0$ only for a point. To see this, translate $X$ to contain zero. Vanishing forces every point to give zero at every tested row by the zero mean. The orbit of a single nonzero row spans the space. Averaging sign changes weighted by the product of the signs at the ends of a chosen edge isolates the coordinate on that edge by independence. Permutations supply all the edges.

Write the score of a row as $`-(\sum_i a_i x_i)^2`$ where the selector has coefficient one and $u$ data bits have coefficient minus one. Its cut coefficients are $`-a_i\sum_j a_j`$ on $0i$ and $`a_i a_j`$ on $ij$ with $`i,j\ne0`$. Consequently

```math
 \begin{aligned}
 T&=\|w_A\|_1=(u-1)(u+1)+u(u+1)/2,\\[0pt]
 c&=A(C)=(u^2-u+2)/4,\qquad
 K=B(C)-A(C)=\kappa\mathbb E_\sigma h_C(P_B^*)\ge\kappa t .
 \end{aligned}                                                            \qquad (19)
```

Indeed $`\mathbb E_g h_C(gw)=h_{C-o}(w)`$ by symmetry. The mean score on a uniform cut is $`w_A\cdot o=-c`$ by the independent bits. The maximum is zero at every row and at the mean. The centering terms in $B(C)-A(C)$ cancel since $`\mathbb E_\sigma P_B^*=\bar w`$. Use the selector-one word on $B$ for the last inequality.

## 2. Pay the reverse rows from the forward orbit

Let $q$ be the least power of two at least $u+2$. For a given row assign distinct binary strings $`b_i`$ of length $`\log_2 q`$ to the $u+2$ labels in its support including zero. For each binary string $a$ of that length switch by signs $`(-1)^{a\cdot b_i}`$, using arbitrary signs elsewhere and the identity for $a=0$. Write the linear parts as $`g_a`$. The sum of the resulting coefficients on every edge is zero by pairing strings at a position where its two endpoint labels differ. Therefore

```math
          -w_A=\sum_{a\ne0}g_a w_A,\qquad
          \mathbb E_{g,A}h_X(-gw_A)\le(q-1) A(X).
```

The inequality follows by subadditivity and uniformity of $`gg_a`$ at each fixed $A,a$. In particular the mean width over the orbit is at most $q A(X)$, even for bodies of unboundedly varying size.

Apply [equation (12)](valuation.md#2-a-linear-bound-on-the-whole-positive-cone) separately in each orientation. This changes no individual lift cost since it only transforms outputs. Put $`\omega=q\mu`$. For the entire closed cone $`\mathcal K_S`$ of sums of positive multiples and translates of bodies of individual lift cost at most $S$ we get

```math
                        B(X)\le(1+\omega S) A(X).                           \qquad (20)
```

The same price identity is available for a single array on this orbit with $S$ features. Label coincident rows separately. For each orientation use the proof of (10) on the original rows. All reverse weights there are nonnegative, and the old signed allocations already pair nonnegatively with every feature. Replace each reverse weight by that weight on the $q-1$ forward rows above. This preserves its assigned price and nonnegativity. Average over $g$, retaining the orientation in each output label. At every input label $(g,A)$ the total is exactly $`(1+\omega S)\pi(A)/|G|`$ because each $`g\mapsto gg_a`$ is a permutation. Thus the extra payment is explicit even at the level of a common allocation. This is a different input from the single panel in the brief.

## 3. How much error must a replacement incur?

For any compact convex $X$ write $E(X)$ for the mean, over the $`2^n`$ distinct cut vectors $v$, of $`\min_{x\in X}\|x-v\|_1`$ in cut coordinates. There is **no** hypothesis $`X\subseteq C`$, $`C\subseteq X`$, a common translation, or a bound on the number of summands. Then

```math
                    B(X)\ge c+K-(1+2\kappa t)T E(X)/D.                     \qquad (21)
```

For each price $p$ in the definition of $B$ before switching, fix any maximizing cut $v$ for $C$. Its image $v'=o+g(v-o)$ maximizes $gp$ and is uniform over the cuts, independently of the permutation part of $g$. Fix one closest $`x_{v'}`$ in $X$ for each cut, independent of that permutation. The support loss is bounded above by $`\sum_e |(gp)_e|\cdot |v'_e-(x_{v'})_e|`$. Given $v'$, the expected coefficient on every edge is $`\|p\|_1/D`$ by transitivity of permutations on edges. Now use $`\|P_B^*\|_1\le(1+2t)T`$ and $`\|\bar w\|_1\le T`$. This proves (21), including ties.

For $`X\in\mathcal K_S`$ with mean forward excess $`A(X)-A(C)\le1`$, (20) and (21) imply

```math
              (1+2\kappa t) T E(X)/D+\omega S(c+1)\ge K-1.                \qquad (22)
```

Thus at $`S=O(D^{3/2})`$ every such replacement has $`E(X)=\Omega(D/\log^2 D)`$. Conversely $`E(X)=o(D/\log^2 D)`$ at that excess requires $`S=\Omega(D^6/\log^5 D)`$, since $`\omega=O(k^3D^{-6})`$, $`c,T=O(k^2)`$ and $`\kappa t-1`$ tends to $1/5$. This uses the exceptional fraction in BALANCE (7) for arbitrary lists, which is uniform by its polynomial times exponential estimate. In particular the obstruction allows any number of individually small summands with **different** missing prices and passes to limits. It makes no claim that affordable lifts can be split into independent pieces after a coupled restriction.

As a comparison, [Braun, Fiorini, Pokutta and Steurer, v3, Theorems 1 and 6](https://arxiv.org/pdf/1204.0957v3#page=17) give a rank bound for a nested pair and an exponential bound for the specified correlation-polytope sandwich at fixed dilation. Equation (22) measures two mean errors and charges the largest individual cost in an unrestricted positive sum. No sandwich containment is used. The two approximation conditions here are essential to the stated inference.

## 4. The same joint records and a test invariant under padding

Use the one joint sequence and same minimum from [the overlap argument](overlap.md#1-one-joint-minimum-throughout), with $s=j(n)$ and physical total at most $2s$. On **any** retained face and projection giving $`R'=C_{n-d}+Y`$, use (19)–(20) at size $n-d$ with $n-d$ sufficiently large. In the notation of that argument, $I$ is zero on the retained positive columns. The surviving positive factorization uses at most $`s+e-|I|`$ terms. All constants and averages in the next display refer to the retained size. We have

```math
 \mathcal D(R')=\frac{B(R')-A(R')}{A(R')}
       =\frac{K+B(Y)-A(Y)}{c+A(Y)}
       \le\omega(s+e-|I|).                                                  \qquad (23)
```

This bound uses the positive block directly. It needs no estimate of the opposite rank. In particular, for $`n-d=\Omega(n)`$ and $e=0$, forcing $`\mathcal D(R')\ge c_0\omega n^3`$ with $`c_0\gt0`$ absolute on one such restriction per record would contradict the sequence. A vanishing or negative numerator need not give any saving.

For any repetitions $`Q_\tau=Q+\tau R`$, $`R_\tau=(1+\tau)R`$ the corresponding retained positive body at the same prices and maps is $`(1+\tau)R'`$. Its ratio in (23) is **exactly unchanged**. Face exposure commutes with positive scaling, including ties. A fresh positive presentation of any width $b$ must itself satisfy $`\mathcal D\le\omega b`$. If a common summand is removed and the body changes, the ratio must be recomputed. For a residual $C+Y$ one may translate to contain $C$, giving $E=0$. Equation (22) says that such a residual in the cone at subcubic individual costs still has $`A(Y)\gt1`$. Arbitrary width and a large value of $A(Y)-B(Y)$ can defeat the test. No cubic conclusion is drawn.

## 5. A minimum whose total uses only the prescribed price averages

There is an alternative normalization on those **same sizes**, potentially at a different pair. Use the joint cap $s=j(n)$ at the original size and replace the objective (2) of [the first proof](normalization.md#2-a-minimum-attained-without-a-diameter-bound) by

```math
 J_0(X)=(1+K/c)A(X)-B(X),\qquad
 J_0(X)\ge(K/c-\omega s)A(X) \quad(X\in\mathcal K_s).                     \qquad (24)
```

The inequality is (20). We have $`J_0(C)=0`$ and $`J_0(Q)=J_0(R)\ge K-\omega sc\gt1`$ eventually. Moreover $A$ bounds diameter up to a constant at each fixed size. The average of $`|p\cdot v|`$ over the forward row orbit is a norm by spanning. For any two points of $X$ this norm of their difference is at most the averaged width, hence at most $q A(X)$. Therefore a bounded objective gives bounded diameter at fixed size, by (24) on the paid bodies. The same finite vertex and closed rank argument attains a minimum.

All steps of [the deformation proof](normalization.md#3-two-signed-lists-with-exact-price-balance) use linearity, the attained minimum and $`J_0(C)=0`$. Include the tested rows and all required facet rows. The signed lists in (4)–(5), with the termwise joint signs, now have exact total equal to the coefficients of $(1+K/c)A-B$ and both payments exceed one in magnitude. This fixes the **difference of the two aggregate measures** in (4). It does not assign a single one of the tight terms an individual prescribed price. The allocation of Section 2 is feasible and may be strictly slack. The argument also does not imply nonnegativity of $`J_0`$ on arbitrary expensive summands. The all-summand removal statement uses the original $J$.

## Checks

[Orbit.lean](Orbit.lean) checks absorption of the width payment, the coercive scalar estimate, the mean error threshold and the invariant ratio. Lean 4.19.0 with [the pinned dependencies](normalization.md) prints only `propext`, `Classical.choice` and `Quot.sound`. [switches.py](switches.py) checks the score, norm, cut center and switch cancellation exactly on 16,380 binary words and 454 edge identities for $`1\le u\le12`$. These finite tests do not address the asymptotics. The averaging, cost and rank implications, compactness and signed lists are hand arguments.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-normalize
python3 -B "$d/switches.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Orbit.lean")
node graph/github_math.cjs "$d/orbit.md"
```
