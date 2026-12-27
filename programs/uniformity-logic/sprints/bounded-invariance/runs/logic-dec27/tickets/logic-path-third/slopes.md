# Separating the parts by changing the bias

Write $`N=2^{u^2}`$ and $`\tau=u!/N`$. Partition the labelled digraphs with loops into their relabelling orbits $`O_i`$ of sizes $`m_i`$. For any Boolean table let $\Delta$ be the probability of different answers on a uniform graph and its independent uniform relabelling. The two graphs are conditionally independent and uniform in the chosen orbit. If a table varies only within $`O_i`$ and is constant on each other orbit, then $`\Delta\le m_i/(2N)\le\tau/2`$.

Take a finite set of ranks partitioned into $L$ nonempty parts, with weights $`w_b`$ equal to the fractions of all ranks. Each evaluation knows only its rank and accesses the table through at most $d$ adaptive bit queries. Count repeated queries. For each fixed rank the program therefore gives a decision tree of depth at most $d$. Use the same program on two independent uniform ranks conditional on the common part. Denote their disagreement by $D$. Assume $`|D-\Delta|\le\epsilon\Delta`$ on every table, including invariant ones, with $`\epsilon=o(1)`$.

**Claim.** For each fixed positive integer $d$, on any sequence with $`L=o(N)`$, one can assign almost all the weight to individual orbits. Precisely, one can choose one orbit $`i(b)`$ and a number $`s_b\in[0,1]`$ for each part so that

```math
Q=\sum_b w_b s_b=1-o(1),\qquad
\sum_{b:i(b)=i} w_b s_b \le (1+\epsilon)m_i/N . \qquad (1)
```

Consequently $`L\ge (1-o(1))/\tau`$ **without** the restriction $`L=o(N)`$. Apply (1) just at sizes with $`L\le1/\tau`$, where $`L/N\le1/u!`$. At larger counts the desired lower bound already holds. The proof permits any number of ranks. It uses only the correlated zero condition for the lower bound. The requested ordinary zero condition holds in the matching [two-call construction](../logic-path-shared/compiler.md) at `a960b41edc1e033ff9b7106d605be5c38185d9e9`.

The [selector test](selectors.md) shows why first moments on random invariant backgrounds alone are insufficient. We instead compare curves as the fraction of changed entries varies. Their slopes at zero add exactly even for adaptive trees.

## Make the conditional response concentrate

Fix any invariant background $h$. On this table outputs are constant in each part since $`D=0`$. Measure each part's response $`p_b(f)`$ by the fraction of its ranks that differ from that part's background output. For $`g(p)=2p(1-p)`$ we have $`D(f)=\sum_b w_b g(p_b(f))`$. Under ordinary zero the background bit is common to all parts as well.

For address $x$ let $`\ell_{bx}`$ be the fraction of ranks in part $b$ whose decision tree contains $x$ on **some** branch. Count a rank only once for each address. With $`K=2^d-1`$ we have $`\sum_x\ell_{bx}\le K`$. Changing bit $x$ changes $`p_b`$ by at most $`\ell_{bx}`$. Put $`\theta=\sqrt{L/N}`$. Freeze to the background every address with $`\ell_{bx}\gt\theta`$ for at least one part. The resulting set $F$ is common to all tests and parts. Its size satisfies

```math
|F|/N\le KL/(\theta N)=K\theta=o(1).
```

For a set of orbits $T$ and $`0\le t\le1`$, flip each unfrozen bit in those orbits independently with probability $t$, obtaining the single table $`f_{T,t}`$ used by both ranks. The random bits here select test inputs in a lower bound. They are never supplied to the compiler. Define $`P_b(T,t)=\mathbb E p_b(f_{T,t})`$. Revealing the independent bits in any order gives

```math
\mathop{\mathrm{Var}} p_b(f_{T,t})
\le t(1-t)\sum_{x\notin F}\ell_{bx}^2\le K\theta/4 . \qquad (2)
```

Indeed the conditional mean increments have zero conditional mean, hence are orthogonal. At bit $x$ the two possible next conditional means differ by at most $`\ell_{bx}`$ by coupling the remaining bits identically. The variance of that increment is bounded by $`t(1-t)\ell_{bx}^2`$.

Without freezing, two distinct points of any selected orbit disagree after the flips with probability $`2t(1-t)`$. Freezing changes this test only if at least one of the two source addresses is frozen, an event of probability at most $`2|F|/N`$. Write $`r_T=\sum_{i\in T}(m_i-1)/N`$. This weight is additive and $`r_{\rm all}=1-o(1)`$ by [the orbit count](../logic-path-shared/cells.md#counting-the-exceptional-cells) at the same revision. In fact it suffices that the fraction of orbits per graph tends to zero.

Let $`\mathbb E_b`$ use the weights $`w_b`$. Since $`\Delta\le1/2`$, the relative bound, the freezing cost and (2) give

```math
\begin{aligned}
J_T(t)&=\mathbb E_b[P_b(T,t)-P_b(T,t)^2]\\[0pt]
&=\tfrac12\mathbb E D(f_{T,t})+\mathbb E_b\mathop{\mathrm{Var}}p_b(f_{T,t}),\\[0pt]
|J_T(t)-r_T t(1-t)|&\le \delta,\qquad
\delta=\epsilon/4+5K\theta/4=o(1).
\end{aligned} \qquad (3)
```

The variance correction in this identity accounts for using the same table in both evaluations. Separate, freshly randomized tables would give the wrong statistic.

## A quadratic disagreement forces nearly linear responses

For fixed $T$ each $`P_b(T,t)`$ is a polynomial of degree at most $d$ with constant term zero. The indicator of a leaf is a product of at most $d$ bit literals, with repetitions collapsed and contradictory paths omitted. Taking expectations replaces each distinct free flip variable in a multilinear monomial by $t$ times its orbit membership indicator in $T$. Thus the response also has multilinear degree at most $d$ in the membership indicators for fixed $t$.

Write $`P_b(T,t)=\sum_{j=1}^d c_{bj}(T)t^j`$ and $`a_b(T)=c_{b1}(T)`$. Differentiating at zero gives

```math
a_b(T)=\sum_{i\in T} a_{bi},\qquad
a_{bi}=\sum_{x\in O_i\setminus F}p_b(h^x)\ge0 , \qquad (4)
```

where $`h^x`$ differs from $h$ just at $x$. For a rank to change its output it must have queried $x$ on the background transcript. Hence $`a_b({\rm all})\le d`$. Formula (4) needs no restriction on which gates consult other orbits.

Use the norm $`\|v\|^2=\sum_b w_b v_b^2`$. All estimates below are uniform in $T$. A polynomial of fixed degree $n$ bounded by $C$ on $`[0,1]`$ has every coefficient bounded by a constant depending only on $n$ times $C$. This follows by interpolation on $`0,1/n,\ldots,1`$ for positive $n$. Thus the response coefficients are bounded individually, and the coefficients of the error in (3) are $`O_d(\delta)`$.

For $`d=3`$ put $`a=c_1`$, $`b'=c_2`$, $`c=c_3`$ as vectors indexed by parts. The coefficients in degrees six and four of $`J_T`$ are

```math
-\|c\|^2,\qquad -\|b'\|^2-2\langle a,c\rangle . \qquad (5)
```

Both are $`O(\delta)`$. Consequently $`\|c\|=O(\sqrt\delta)`$ and $`\|b'\|=O(\delta^{1/4})`$. For every fixed $d$ the same argument descends from $`j=d`$ to $`j=2`$. In degree $2j$ the term $`-\|c_j\|^2`$ is accompanied only by products with an index above $j$ and possibly the mean of $`c_{2j}`$. By induction these other terms are $`o(1)`$ by Cauchy–Schwarz. Thus $`\|c_j\|=o(1)`$ for every $`j\ge2`$.

In particular $`\|2P(T,1/2)-a(T)\|=o(1)`$. The first two coefficients of (3) give

```math
\mathbb E_b a_b(T)=r_T+o(1),\qquad
\mathbb E_b a_b(T)^2=r_T+o(1) . \qquad (6)
```

Indeed the second coefficient is $`\mathbb E_b c_{b2}(T)-\mathbb E_b a_b(T)^2`$ with zero quadratic response coefficient when $`d=1`$. All constants may depend on the fixed query cap.

## A dominant orbit and its isolated test

Write $`A_b=a_b({\rm all})`$ and $`M_b=\max_i a_{bi}`$. Formula (6) gives $`\|1-A\|=o(1)`$. Applying its second estimate to $T$, its complement and the full set, then using additivity in (4), gives $`\mathbb E_b a_b(T)a_b(T^c)=o(1)`$ for **every** cut. Place each orbit in $T$ independently with probability $`1/2`$. For distinct $`i,j`$ the chance of $`i\in T,j\notin T`$ is $`1/4`$. Therefore

```math
\begin{aligned}
\mathbb E_b (A_b-M_b)^2
&\le \mathbb E_b\left(A_b^2-\sum_i a_{bi}^2\right)\\[0pt]
&=4\mathbb E_{T,b} a_b(T)a_b(T^c)=o(1).
\end{aligned}\qquad (7)
```

The inequality follows from $`\sum_i a_{bi}^2\le M_b A_b`$ and $`0\le M_b\le A_b`$. In particular $`\|1-M\|=o(1)`$.

**Uniform control of a sum over many isolated tests.** A separate $`o(1)`$ error per orbit would be insufficient. Instead put

```math
U(T)=\|2P(T,1/2)-a(T)\|^2,\qquad
W(z)=\mathbb E_{T\sim z} U(T)
```

where each orbit is included independently with probability $z$. On the Boolean cube $U$ has degree at most $2d$, by the leaf formula and (4). Hence $W$ is a univariate polynomial of degree at most $2d$ regardless of the number of orbits. It is uniformly $`o(1)`$ on $`[0,1]`$. Its linear coefficient is $`o(1)`$ by the same interpolation bound. As $`U(\varnothing)=0`$, differentiating the inclusion probabilities at zero gives

```math
\sum_i U(\{i\})=W'(0)=o(1) . \qquad (8)
```

For each part choose $`i(b)`$ attaining $`M_b`$, with fixed tie breaking. The mean squared difference between $`2P_b(\{i(b)\},1/2)`$ and $`M_b`$ is bounded by (8), since all summands are nonnegative. It follows from (7) and (2) that

```math
\begin{aligned}
s_b&=2\mathbb E g(p_b(f_{\{i(b)\},1/2})),\\[0pt]
1-\mathbb E_b s_b
&=\mathbb E_b (1-2P_b(\{i(b)\},1/2))^2
+4\mathbb E_b\mathop{\mathrm{Var}}p_b(f_{\{i(b)\},1/2})=o(1).
\end{aligned}\qquad (9)
```

Here the chosen orbit may depend on the part. To use accuracy, group by this choice. For any fixed $i$ the **same** random table law is used for every part assigned to $i$. Nonnegativity and the relative guarantee imply

```math
\sum_{b:i(b)=i} w_b s_b
\le 2\mathbb E D(f_{\{i\},1/2})
\le (1+\epsilon)m_i/N .
```

This proves (1). This last step needs the upper error bound at the scale of a single orbit. A vanishing additive error on all tables would not give the displayed estimate.

## Rate and entropy within the stated range

For three calls, (5) gives $`O(\delta^{1/4})`$ errors in (6) and (7), and $`U(T)=O(\sqrt\delta)`$ uniformly. Equation (8) retains the latter rate. Thus

```math
1-Q=O\left(\delta^{1/4} + 1-r_{\rm all}\right)
=O\left((\epsilon+\sqrt{L/N})^{1/4}+1/u!\right)
```

using the orbit count. This estimate is useful when $`L=o(N)`$.

For this range one also gets an entropy bound on the shared part $B$. It is determined by either rank and makes them conditionally independent, so $`I(R;R')=H(B)`$. As $`0\le s_b\le1`$ and $`w_bs_b\le (1+\epsilon)\tau`$, convexity of $`s\log_2 s`$ gives, with the zero terms omitted and $`Q\gt0`$,

```math
H(B)\ge\sum_b w_b s_b\log_2(1/w_b)
\ge Q\log_2\frac{Q}{(1+\epsilon)\tau} .
```

This is at least $`(1-o(1))\log_2(1/\tau)`$ when $`L=o(N)`$. The automatic count bound for $`L\ge1/\tau`$ supplies no entropy estimate for arbitrary uneven weights. The freezing argument alone does not address sequences with $`L/N`$ bounded away from zero.

## Formal checks

From `lean/` run the following commands.

```sh
D=../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-third
~/.elan/bin/lean "$D/Curve.lean"
~/.elan/bin/lean "$D/Cuts.lean"
```

[Curve.lean](Curve.lean) checks the cubic expansion in (5) and integer interpolation for the linear, fourth and sixth coefficients of a sextic. Put $`t=n/6`$ and clear denominators first. The three linear combinations of samples at $`n=0,\ldots,6`$ return 720 times the corresponding coefficients in $n$. This checks in particular the extraction used in (8) at three calls. Lean 4.19.0 reports `propext` and `Quot.sound` for `expand`, also `Classical.choice` for `extract` and `high`.

[Cuts.lean](Cuts.lean) proves both parts of (7) for any list of nonnegative integer slopes with a maximum, after scaling slopes to a common denominator. The recursive sum places each list element in each side once per continuation. The declarations `average` and `concentration` use `propext` and `Quot.sound`. The probabilistic estimates, decision tree interpretation, asymptotics and the final charge are hand arguments.
