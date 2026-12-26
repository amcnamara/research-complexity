# Restoring the giant still leaves a moderate deviation

For [the specified shift](shift.md#the-correct-center) the largest component can reach its unshifted size at cost **strictly below one quarter**. Given that it does, the independence number still needs a fluctuation of the same logarithmic order to reach rejection. This rules out transferring the largest-component rate for free. It leaves open whether the remaining cost is small enough.

## Statement

In the graph of missing edges write $R$ for the largest component order, $W$ for the independence number and $`E=\{W\le k-1\}`$ for rejection. Use $`k=\lceil w/2\rceil`$, $`d=2s_0/w`$, $`x=\sqrt{s_0 L}`$, $`Q=\binom{w}{2}`$, $`q_0=s_0/Q`$ and $`q=q_0-u x/Q`$ for any fixed $`0\lt u\le1`$. Define $a$ as the positive solution of $`a=1-e^{-da}`$, $`\tau=1-a`$ and $`r_0=\lceil aw\rceil`$. All these parameters may depend on $w$. In the product graph $`G(w,q)`$,

```math
\begin{aligned}
-\ln\Pr_q[R\ge r_0]&=(d a\tau+o(1))u^2L,\qquad d a\tau\lt 20/81\lt1/4,\\[0pt]
\kappa u^2 L\ &\le -\ln\Pr_q[E\mid R\ge r_0]\le C u^2 L
\end{aligned}
\qquad (1)
```

for absolute $`0\lt\kappa\lt C\lt\infty`$ and all sufficiently large lengths, with the starting length allowed to depend on $u$. Both lines also hold for $`R=r_0`$. The proof compares connected graphs at the **same edge probability** embedded in two different ambient orders.

## 1. The marginal cost and the published rates

First, $`5/2\le d\le5`$ eventually. For the lower bound repeat the [greedy mean estimate](forest.md#1-slope-at-the-actual-center) at $`c=5/2`$, using $`\ln(7/2)\gt5/4`$. For the upper bound take $`s=\lfloor5w/2\rfloor`$. By sampling without replacement, the expected number of independent sets of size $k$ is at most

```math
2^w\left(1-\binom{k}{2}/Q\right)^s=e^{-\Omega(w)}
```

since $`4(3/4)^5\lt1`$. Thus $`m_s\le k-1+w e^{-\Omega(w)}\lt k`$. Substitution using $`e^{-20/9}\lt1/9`$ gives $`a\gt8/9`$. The function $`y e^{-y}`$ decreases above one, so at $`y=da\gt20/9`$ it gives $`da\tau\lt20/81`$.

[Puhalskii, Theorems 2.2(2) and 2.3(2), v1](https://arxiv.org/pdf/math/0402183v1#page=9) gives the joint fluctuation scales of the component count, giant order and giant excess. For a fixed reference degree $`c\gt1`$, let $`a_c=1-e^{-c a_c}\gt0`$ and $`\tau_c=1-a_c`$. At speed $`b_w^2`$ with $`1\ll b_w\ll\sqrt w`$ and $`(w q-c)\sqrt w/b_w\to\theta`$, the giant centered at $`a_c w`$ on scale $`b_w\sqrt w`$ has quadratic rate with shift and variance parameter

```math
\frac{\theta a_c\tau_c}{1-c\tau_c},
\qquad \sigma_c^2=\frac{a_c\tau_c}{(1-c\tau_c)^2}.
```

[Sun, v2, Theorems 1 and 2](https://arxiv.org/html/2310.06348v2#S1.SS1) treats fixed $c$ and $`\sqrt{\ln w}\ll b_w\ll\sqrt w`$, which includes $`b_w=\sqrt L`$. With $`T=c\tau_c`$ the displayed giant rate in those statements multiplies the half-square by $`\sigma_c^2`$. [Section 4.1, Lemma 7 and (32)](https://arxiv.org/html/2310.06348v2#S4.SS1) use its reciprocal. We use the reciprocal throughout, as confirmed directly below. This observation concerns the linked version. Neither source gives a tail for $W$. Also, compactness of $d$ alone would not justify replacing it by a fixed limit with error $`o(\sqrt{L/w})`$.

Here is a finite estimate to retain the moving center and allow conditioning on a single size. For $`r\ge2`$ let $`H_r(p)`$ be the probability that $`G(r,p)`$ is connected and put $`A=1-(1-p)^{r-1}`$. Then

```math
\frac{A^{r-1}}{r-1}\le H_r(p)\le A^{r-1}.
\qquad (2)
```

Start with a root and process discovered vertices one at a time. Test edges only from the processed vertex to undiscovered vertices. For each nonroot give it independent Bernoulli trials indexed by the processing step, using fresh trials until discovery. No edge is tested twice. Filling in unused trials, its first success time is geometric with parameter $p$, independently over the nonroots. The queue survives to process all vertices exactly when for each $`1\le i\le r-1`$ at least $i$ times are at most $i$. In particular all times must be at most $`r-1`$. Given this necessary event, they are independent with decreasing point probabilities on $`1,\ldots,r-1`$, hence stochastically earlier than uniforms. For uniforms the occupancies are invariant under cyclic shifts. After subtracting one from each occupancy the sum is zero, so starting just after a minimum partial sum makes all partial sums nonnegative. At least one of $`r-1`$ rotations works. This proves (2).

With $`t=r/w\gt1/2`$, $`c=wq`$, $`h=1-e^{-ct}`$ and $D$ binary relative entropy, we have

```math
\Pr_q[R=r]=\binom wr(1-q)^{r(w-r)}H_r(q),
\qquad
-\ln\Pr_q[R=r]=wD(t\Vert h)+O(\ln w).
\qquad (3)
```

Indeed the large component is unique, the complement arbitrary, and in (2) $`A=h+O(1/w)`$. Use Stirling with the usual convention at $`t=1`$. Uniformly for $`a\le t\le1`$ the rate increases with $t$. For large $w$ we have $`c=d-2u x/w+O(1/w)\lt d`$, hence $`t\ge h\gt1/2`$ and $`c(1-h)\lt1`$ with uniform slack. The derivative in the interior satisfies

```math
\frac{d}{dt}D(t\Vert h)
=\int_h^t\frac{dz}{z(1-z)}-\frac{c(t-h)}h
\ge \frac{(t-h)(1-c(1-h))}{h(1-h)} .
```

For fixed $`y\ge0`$ take $`r=\lceil aw+y u x\rceil`$. Then $`t-h=((1-d\tau)y+2a\tau)u x/w+o(x/w)`$. Taylor expansion in (3) and summing at most $w$ masses give

```math
-\frac{\ln\Pr_q[R\ge r]}{u^2 L}
=\frac{d}{4a\tau}\big((1-d\tau)y+2a\tau\big)^2+o(1).
\qquad (4)
```

The same holds for the point mass. At zero this gives the first line of (1). At any fixed positive $y$ it costs a further positive constant uniformly in $d$ by compactness.

## 2. Gaining vertices and losing edges near the half threshold

Write $`M(n,p)=\mathbb E W(G(n,p))`$. A forced vertex belongs to every maximum independent set. Let $`f_n(p)`$ be the expected fraction of forced vertices. Adding a vertex raises the independence number exactly when that vertex is forced after insertion. Thus $`M(n+1,p)-M(n,p)=f_{n+1}(p)`$ by symmetry.

Here is a lower bound that uses the possibility of more than one optimum. Given the original graph, write $A$ for its independence number and $F$ for the number forced. Choose an optimum $I$ and among all optima choose $`I'`$ maximizing $`l=|I'\setminus I|`$. Set

```math
p_0=(1-p)^A,\qquad z=(1-p)^l,\qquad b=(A-F)p/(1-p).
```

The gain probability is at least $`p_0(2-z)`$, since the new vertex can miss either of the two optima. It is also at least $`p_0(1+b z)`$. Indeed besides missing $I$, the new vertex can have exactly one neighbor $i$ in $I$, unforced, and miss an optimum $`I_i`$ omitting $i$. The latter cases are disjoint over $i$ and cost at most $l$ additional avoidances outside $I$. Average the bounds with weights $b$ and one to obtain

```math
\Pr[\text{gain}\mid\text{original graph}]
\ge p_0\left(1+\frac{b}{1+b}\right).
\qquad (5)
```

Uniformly for $`n=w+O(x)`$ and $`q\le p\le q_0`$, $`A/w=1/2+o_{\Pr}(1)`$. In fact $`M(w,q_0)=k+O(\sqrt w)`$ by the random count coupling at $`s_0`$. Moving the order and the expected count costs $`O(x)`$ by unit changes. For concentration, expose the independent lists of edges from each vertex to earlier vertices. Replacing one list changes the independence number by at most one, by deleting that vertex. Thus the probability of a deviation of at least $t$ from the mean is at most $`2e^{-2t^2/n}`$ by bounded differences.

Put $`e_0=e^{-d/2}`$ and $`K=2d/(2+d)`$. In (5), $`p_0=e_0+o_{\Pr}(1)`$, $`b=d(1/2-F/n)+o_{\Pr}(1)`$ and $`1+b\le 1+d/2+o_{\Pr}(1)`$. Taking expectations with bounded errors gives

```math
f_{n+1}(p)+e_0 K f_n(p)\ge e_0(1+K/2)-o(1).
```

Average on **any interval of consecutive orders of diverging length** in this window. The offset between adjacent sums costs at most the reciprocal length. This gives an average at least $`F_*-o(1)`$, where

```math
F_*=\frac{2(1+d)e^{-d/2}}{2+d+2d e^{-d/2}} .
```

For the dependence on $p$, differentiate the finite product law. For each pair the decrease under insertion is one exactly when both vertices are forced in the graph without the pair edge. Such pairs already have their edge absent in the sampled graph. Consequently

```math
-\partial_p M(n,p)=\frac{\mathbb E\binom{F}{2}}{1-p}
\ge \frac{w^2}{2}\left(f_n(p)^2-o(1)\right).
```

Average this derivative over $`w,\ldots,w+\lfloor\sqrt{x}\rfloor`$ and use the square of the lower bound on the average. Integrate over $`[q,q_0]`$, of length $`u x/Q`$. Replacing the two endpoint averages by the values at $w$ costs $`O(\sqrt x)=o(x)`$. Hence for $`N-w=\Theta(u x)`$ positive,

```math
M(w,q)\ge k+(F_*^2-o(1))u x,
\qquad M(N,q)\ge M(w,q)+(F_*-o(1))(N-w).
\qquad (6)
```

This argument needs no convergence of the forced fraction at a single order.

## 3. Conditioning by changing the ambient order

Fix an integer $`r_0\le r\le aw+\eta u x`$ with $`\eta=1/10000`$. Take $N$ to be the nearest integer to $`r/(1-(1-q)^r)`$. Expanding the denominator as for (4) gives

```math
N-w=2\tau u x+\frac{1-d\tau}{a}(r-aw)+o(x).
\qquad (7)
```

This is positive of order $`u x`$ since $`\tau\ge e^{-5}`$. We have $`r\gt N/2`$, and the chance of a giant of exactly that size in $`G(N,q)`$ is at least $`w^{-O(1)}`$. Indeed $`r/N=1-e^{-qr}+O(1/w)`$, so (3) at order $N$ costs only $`O(\ln w)`$.

Given $`R=r`$ at either order, relabel the giant first. The giant has law $`G(r,q)`$ conditioned on connectivity, independently of an unrestricted product exterior. This follows from the factorization in (3). Use the same giant for both orders and nest the exteriors. Writing subscripts for graph orders in this coupling gives the identity

```math
W_w=W_N-W_{N-r}+W_{w-r}.
\qquad (8)
```

For $`m=\tau w+O(x)`$ a vertex in $`G(m,q)`$ lies on an isolated edge with probability $`(m-1)q(1-q)^{2(m-2)}`$. Such a vertex is never forced, by interchanging the two endpoints. Therefore the mean exterior increment per vertex is at most $`O_*+o(1)`$, where $`O_*=1-d\tau e^{-2d\tau}`$. Combining with (6) bounds the following **unconditioned mean comparison** for (8) from below.

```math
\begin{aligned}
B_r&=M(N,q)-M(N-r,q)+M(w-r,q)\\[0pt]
&\ge k+F_*^2 u x+(F_*-O_*)(N-w)-o(x)\\[0pt]
&\ge k+u x/800 .
\end{aligned}
\qquad (9)
```

The last step uses (7), $`0\lt(1-d\tau)/a\lt2`$, and the uniform estimate

```math
F_*^2+2\tau(F_*-O_*)\gt1/400
\qquad (5/2\le d\le5).
\qquad (10)
```

An exact rational certificate for (10) is given below. To use (9), each exterior in (8) has its unchanged product law. For $`W_N`$ use its product concentration bound divided by the probability of the conditioning event, at cost polynomial in $w$. Thus all three terms are within $`u x/3000`$ of their respective unconditioned means except with conditional probability at most $`\exp(-\Omega(u^2L))`$, since $`L/\ln w\to\infty`$. Independence among the three is unnecessary. On this event of simultaneous accuracy $`W_w\gt k`$. This gives the lower bound on negative log probability in (1) throughout the band. Given $`R\ge r_0`$, the probability of leaving the band is itself exponentially small at speed $`u^2L`$, by (4) at $`y=\eta`$ and zero.

## 4. A matching order of cost

At $`r=r_0`$, the same comparison bounds the giant's own independence number from above by $`M(N,q)-M(N-r,q)+u x`$ with conditional probability tending to one. Also $`B_r\le k+C_0 u x`$ for an absolute $`C_0`$, by (7), the unit changes, and $`M(w,q_0)=k+O(\sqrt w)`$.

Change only the exterior of order $`m=w-r`$ to edge probability $`p'=q+D u x/w^2`$ for a sufficiently large fixed $D$. For $`q\le p\le p'`$ the derivative calculation gives

```math
-\partial_p M(m,p)\ge\binom{m}{2}(1-p)^{2(m-2)}\ge c_1 w^2 .
```

Indeed off the pair edge it suffices that both vertices are isolated, and $`m/w\ge e^{-5}-o(1)`$, $`wp\le6`$ eventually. Take $`c_1D\gt C_0+4`$. By exterior concentration and the giant upper bound, rejection then holds with probability tending to one under this changed law. Its relative entropy against the original conditional law is at most

```math
\binom m2\frac{(p'-q)^2}{q(1-q)}=O(u^2L).
```

Project to the binary rejection indicator. If the new probability is at least one half, its binary relative entropy is at least half the original log cost minus $`\ln 2`$. This proves the upper bound on log cost given $`R=r_0`$. By (3) and monotonicity of its rate, that point has mass at least inverse polynomial given $`R\ge r_0`$. This proves (1).

The contribution from the giant event therefore has rate $`d a\tau`$ **plus** a positive bounded term in units of $`u^2 L`$. To certify the desired exclusion using this event alone would require showing the extra term is strictly below $`1/4-da\tau`$ with constant slack along appropriate lengths. Our upper bound on that term is too large, and graphs below the giant threshold could also contribute.

## 5. Certificate and proof coverage

[giant.py](giant.py) partitions the interval in (10) into 250 rational intervals of length $`1/100`$. It bounds $`e^{-z}`$ on $`[0,5]`$ from below and above by Taylor polynomials of degrees 23 and 22 respectively, by the sign of the remainder. The smaller fixed point $`\tau`$ of $`z\mapsto e^{-d(1-z)}`$ decreases in $d$ by implicit differentiation. At each endpoint iterate this increasing map twelve times from zero and $`1/8`$, a subsolution and a supersolution, rounding the Taylor enclosures outward to the grid of step $`10^{-8}`$. All computed lower endpoints are nonnegative.

On an interval $`[l,h]`$, bound $`F_* e^{d/2}`$ from below at $l$. It is increasing since the derivative has sign $`1+(d^2+d-2)e^{-d/2}\gt0`$. Multiply by the lower bound for $`e^{-h/2}`$. With $`t_0\le\tau\le t_1`$ use $`1-l t_0 e^{-2h t_1}`$ as an upper bound for $`O_*`$, rounding the exponential down. The resulting lower bound on the left side of (10) is at least $`386771/10^8`$. The script also checks the three endpoint inequalities in section 1, (2) at 56 finite parameters by a component recurrence, and (5) on every graph through five vertices for three biases, 3,297 tests.

[Giant.lean](Giant.lean) proves the two-bound combination in (5), averaging across adjacent orders, the square bound after averaging and the interval comparison for (10). These four lemmas passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The probability arguments and analytic estimates are by hand. The rational interval computation is separate from Lean. Run here using [the pinned setup](shift.md#checks).

```sh
python3 -B giant.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Giant.lean")
```
