# Numerical payments at shared prefixes

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Use [the active model](bounds.md#1-the-active-model) with $p=m$. The following estimate allows **arbitrary** mixed motion if the two pooled lower bounds are exact. They are the two label-constant masks at each position,

```math
                 V_{ab}\ge0,\qquad V_{ab}\ge X_a+Y_b-1 ,               \qquad (4)
```

where $X,Y$ here are the bank singles. All other masks may fail by any fixed $`\eta\lt1/2`$. This is an **additional hypothesis** when only selector-bank marginal bounds and the equations are prescribed. No upper product bounds or bit complexity restrictions are needed.

Let $`r=4\sqrt{\ln(2m)}`$, $`C_m=(1+2r)^4+1`$. Then any lift of the sum satisfies

```math
 B\ \ge\ \frac{pm^2}{C_m}\,
       \frac{(1-2\eta)^2}{4(1+2\eta+4\eta^2)} .                        \qquad (5)
```

Thus the loss from cubic is at most two logarithms. An example in §5 shows why the estimate of a single normalized sum in this proof needs both. It gives no indication that the actual lift can save them.

## 1. The same earlier bits at all labels

Order the mixed positions by row and then column and choose one $v$ surviving successive minimizations of the entries on $H$. Take the same preimages of $`c(j,x,y)+v`$ throughout. At target $(a,b)$ fix two prefixes $`\alpha=x_{\lt a}`$, $`\beta=y_{\lt b}`$ **common to every label**. Minimize the earlier masks of [the prefix proof, §2](../mf-mixed-motion/prefix.md#2-one-translate-and-a-family-of-faces) at `81c6d816d11722ce51576c148fd810c5cf6df6aa` successively. At an earlier $(i,k)$ use the mask identically $`1-\alpha_i`$ if $`i\lt a`$, and identically $`1-\beta_k`$ otherwise. Only (4) is needed for these earlier forms to be nonnegative. On $A$ every atom at these prefixes survives, and on $H$ the fixed $v$ survives.

Restrict the lift to the resulting face by free equations. Now minimize (1) for any independent target mask $u$ there. The outer minimum lies in $`[-\eta,0]`$ by hypothesis and a surviving atom missing the target. The added minimum is attained at $v$. The exact slack on eligible translated atoms is

```math
 S=M+\delta,\qquad M=[x_a=y_b=u_j],\qquad
 0\le\delta=\delta(a,b,\alpha,\beta,u)\le\eta .
```

The earlier equations can depend on the row. The inequality slacks on the fixed preimages cannot. Dualizing on each restricted face gives a common factorization on these partial entries, by functions $`f_{ab}(\alpha,\beta,u)g_j(x,y)`$, both nonnegative, for each of $B$ terms. No bound on the readings at other columns or on ratios between their scales is used.

The proof also applies directly whenever such a partial table is obtained with shifts bounded by $`\Delta\lt1/2`$, replacing $\eta$ by $\Delta$ in (5). In particular [Bounds, §3](bounds.md#3-a-cubic-bound-at-positive-tolerance-for-controlled-prices) works with common prefixes too. For an ordinary mixed permutahedron one may therefore drop (4) and take $`\eta=c/m^2`$ with any fixed $`0\le c\lt1/2`$ to get the same order, since $`\Delta=c`$ suffices.

## 2. A conditional version of the mask estimate

Use counting measure on $a,b,j$ and independent uniform probability on $x,y,u$. The prefixes in the row are taken from $x,y$ before the new bits. Write $`\mathbb E_{ab}`$ for conditional expectation in the words given their two prefixes. Put $`\xi_a=(-1)^{x_a}`$, $`\psi_b=(-1)^{y_b}`$ and $`G=(g_1,\ldots,g_p)`$. For one term $`R=fg`$ define

```math
 D_{ab}=\mathbb E_{ab}(G\,\xi_a\psi_b),\qquad
 P_{ab}=\mathbb E_{ab}\|G\|^2,\qquad
 J=\sum_{a,b}\mathbb E\frac{\|D_{ab}\|^2}{P_{ab}} .                  \qquad (6)
```

Take all ratios with zero denominator as zero. Vector norms are Euclidean. We claim
```math
                \langle 2M-1,R\rangle\le \sqrt{J}\,\|R\|_2 .           \qquad (7)
```

At fixed prefixes use [RED, Masks §2](../mf-red/masks.md#2-a-rank-one-inequality-for-the-half-unit-threshold) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1` conditionally. To see the calculation, let $`A_0,A_1,C`$ be the conditional masses of $`g_j`$ on bit pairs $00$, $11$ and the remaining pairs. Let $`F_0,F_1`$ be the masses of $f$ on $`u_j=0,1`$ under uniform $u$. The signed contribution from $j$ equals

```math
 (F_0-F_1)(A_0-A_1)-(F_0+F_1)C
 \ \le\ |F_0-F_1|\,|D_{ab,j}|,
```

since $`D_{ab,j}=A_0+A_1-C`$. The differences $`F_0-F_1`$ over labels are orthogonal sign coefficients of **one** function of $u$, so the sum of their squares is at most $`\mathbb E_u f^2`$. Apply Cauchy–Schwarz first over labels, then over positions and prefixes with weights $`P_{ab}`$ and their reciprocals. The first resulting squared norm is $`\sum_{a,b}\mathbb E[P_{ab}\mathbb E_u f^2]=\|R\|_2^2`$. This proves (7). Conditional denominators in (6) preclude simply citing unconditional orthogonality again.

## 3. Self-normalization with no precision bound

For independent fair signs $`\epsilon_1,\ldots,\epsilon_m`$ and real $`h_i`$ determined by the preceding signs, put $`Q^2=\sum_i h_i^2`$. For any $`r\gt0`$,

```math
 \Pr\left[\left|\sum_i\epsilon_i h_i\right|\gt(1+2r)Q\right]
 \le 2m(1+\lceil\log_2 m\rceil)\exp(-r^2/2).                           \qquad (8)
```

Indeed for fixed $i$ and positive $b$ known just before step $i$, the probability of a suffix sum of absolute value at least $rb$ with suffix square sum at most $`b^2`$ is at most $`2\exp(-r^2/2)`$ conditionally. Use $`\lambda=\pm r/b`$ and iterate $`\cosh z\le\exp(z^2/2)`$ to bound the mean of the exponential of the signed suffix times $\lambda$ minus half its square sum times $`\lambda^2`$. This is the elementary symmetric case of de la Peña, Klass and Lai [Lemma 1.4, v1, 5 October 2004](https://arxiv.org/pdf/math/0410102v1#page=5) ([Annals of Probability](https://doi.org/10.1214/009117904000000397)).

On a path with $`Q\gt0`$ take the first $i$ with $`|h_i|\ge Q/m`$. The earlier absolute sum is at most $Q$. Some $`b=2^\ell |h_i|`$ with $`0\le\ell\le\lceil\log_2 m\rceil`$ lies in $`[Q,2Q)`$. Union bound the suffix tests over **all** $i,\ell$, ignoring zero scales. Each individual scale is known at its step. The pathwise choice of $i$ need not be a stopping time. This proves (8).

For any vector array $`h_{ab}`$ determined by the two earlier prefixes define
```math
 F=\sum_{a,b}\xi_a\psi_b h_{ab},\qquad W=\sum_{a,b}\|h_{ab}\|^2 .
```
Then $`\mathbb E(\|F\|^2/W)\le C_m`$. Condition first on the whole word $y$. Apply (8) to the sum in $a$ for each $b$ and each component $j$. Next condition on all $x$. The resulting coefficients $`\sum_a\xi_a h_{ab,j}`$ only depend on the earlier $y$ bits. Apply (8) in $b$ to each component. Take an unconditional union bound over the $`p(m+1)`$ events. For $p=m$ and the stated $r$ the failure probability is at most $`m^{-2}`$ by $`1+\lceil\log_2 m\rceil\le m`$. On success the ratio is at most $`(1+2r)^4`$ after squaring both bounds and summing over components. It is always at most $`m^2`$ by Cauchy–Schwarz. This proves the claim.

## 4. Closing the estimate

Take $`h_{ab}=D_{ab}/P_{ab}`$ in §3. Two evaluations of (6) give

```math
       \mathbb E\langle G,F\rangle=J=\mathbb E[\|G\|^2 W].
```

For the first identity condition each term on its prefixes. For the second do the same for each squared coefficient in $W$. Cauchy–Schwarz with weights $W$ and its reciprocal gives $`J^2\le J C_m`$, since $F=0$ whenever $W=0$. Therefore $`J\le C_m`$ without a lower cutoff on the positive values of any column function.

For the sum of the $B$ nonnegative terms, (7), Cauchy–Schwarz and nonnegative cross terms yield $`\langle 2M-1,S\rangle\le\sqrt{BC_m}\,\|S\|_2`$. Conditional on the row and label exactly one quarter of word pairs hit. The signed mean is $`(1-2\delta)/4`$ and the second moment $`(1+2\delta+4\delta^2)/4`$. Use the worst permitted shift in both bounds to obtain (5). In particular the earlier faces can change the numerical scales arbitrarily and the estimate still applies.

## 5. Two logarithms in the single-column estimate

Let $`k\ge1`$, $`h=2^k`$ and $`m=kh`$. Split the sign word into $h$ successive blocks of length $k$. Define $U(x)$ to be $`(2h)^{-\ell}`$ if block $`\ell`$, numbered from zero, is the first all-plus block. Return zero if none succeeds.

At step $t$ of block $`\ell`$, for $`0\le t\lt k`$, consider prefixes with no earlier success and $t$ initial plus signs in the current block. Their probability is $`(1-1/h)^\ell 2^{-t}`$. The conditional probability of success in this block is $`s=2^t/h`$. In units of its payoff, the later payoff after failure has mean $`u\le1/(2h)`$ and second moment $`v\le1/(2h)^2\le s`$. It depends only on the later blocks. The conditional coefficient of the next sign is therefore $`s(1-u)`$, and the second moment is $`s+(1-s)v`$. The squared coefficient over the second moment is at least $`s/8`$. Summing with the prefix probabilities gives the one-word estimate

```math
 \sum_a \mathbb E\frac{\mathbb E(U\xi_a\mid x_{\lt a})^2}
                             {\mathbb E(U^2\mid x_{\lt a})}
 \ \ge\ \frac{k}{8}\big(1-(1-1/h)^h\big)\ \ge\ k/16 .
```

For $`G=(U(x)U(y),0,\ldots,0)`$ the conditional expectations in (6) factor by independence, so $`J\ge k^2/256=\Omega(\log^2 m)`$. This proves sharp order along a sequence for the uniform upper bound on (6). It leaves open stronger inequalities using joint information about several terms or the payment constraints.

## 6. Coverage

[Haar.lean](Haar.lean) verifies the conditional scalar inequality, local pairing identities including the zero denominator convention, the lower estimate in §5 and the last absorption of $J$. All four declarations passed with only `propext`, `Classical.choice` and `Quot.sound`. [haar.py](haar.py) uses exact fractions. At $`m=2,3,4`$ it checked the conditional sign bound on sample functions and the two pairing identities on all words with $`9,49,225`$ prefix cells respectively, including $`1,9,49`$ zero cells. The §5 recurrence agreed with direct enumeration at $`k=1,2`$ and passed the lower bound through $`k=5`$. At the last size $`m=160`$, $`J\approx10.15281`$. These checks leave the face construction, probabilistic estimates and general implications to the hand proof. No independent verdict or priority is claimed.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-near-masks
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Haar.lean")
python3 -B "$d/haar.py"
node graph/github_math.cjs "$d/haar.md"
node --test graph/test_markdown_math.cjs
```
