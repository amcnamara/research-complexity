# Rejection by HALF-CLIQUE falls short of a count tail

Use missing edges as the present bits. The graph has $w$ vertices, $`Q=\binom w2`$, and the original test rejects when the independence number of the missing graph is below $`k=\lceil w/2\rceil`$. Write $`p_s`$ for its rejection fraction at exactly $s$ missing edges. As in [the fixed-size argument](layers.md), $`s_0`$ is the first $s$ where the mean independence number $`\mathbb E W_s`$ is at most $k$. In particular $`w/4\le s_0\le8w`$.

Let $L$ be any polylogarithmic parameter in $w$ with $`L/\ln w\to\infty`$. Put
```math
\sigma=\sqrt{s_0},\qquad x=\sigma\sqrt L,\qquad
\mu=s_0-x,\qquad q=\mu/Q,\qquad S\sim\mathrm{Bin}(Q,q).
```
Here $`q=\Theta(1/w)`$. Sample a missing graph independently at bias $q$ and denote rejection by $E$. Write $`C=\Pr(E)=\mathbb E p_S`$ and $`g=\ln(1/C)`$.

**Claim.** There are fixed $`c,\eta\gt0`$ with $`3\eta\lt c`$ such that eventually
```math
cL\le g\le(1/2-c)L,\qquad
\mathbb E[S\mid E]\le \mu+\sigma\sqrt{2(g-2\eta L)}+o(x). \qquad (14)
```
In contrast a pure upper tail of probability $`\exp(-g)`$ would start near $`\mu+\sigma\sqrt{2g}`$. The separation in (14) is a fixed positive fraction of $x$. All estimates below concern probabilities, with natural logarithms.

## 1. Variation at a fixed missing count

In $`w/8\le s\le 9w`$ the mean independence number falls by at least a constant per step. Indeed with probability $`1-O(1/w)`$ there are linearly many isolated vertices, by the [component count](layers.md). Joining two of them decreases the independence number by exactly one and has conditional probability bounded below. It follows that $`\mathbb E W_s\ge k+c_1(s_0-s-1)`$ for $`s\lt s_0`$ in this range, with $`c_1\gt0`$. The martingale exposing the $s$ edges without replacement has increments of absolute value at most one. In the transposition coupling changing one edge to another changes the independence number by at most one, since the common graph loses at most one from either addition. The bounded-difference inequality gives
```math
p_s\le\exp\left(-c_2(s_0-s-1)^2/w\right)
\qquad (w/8\le s\lt s_0). \qquad (15)
```
For instance the conditional exponential moment of a centered increment in $`[-1,1]`$ is at most $`\cosh t\le e^{t^2/2}`$ by convexity. Multiply the bounds conditionally and optimize. For still smaller $s$ use monotonicity.

There is also a lower bound, needed at $`|s-s_0|\le 2x`$,
```math
p_s\ge\exp\left(-C_1(s-s_0)^2/w-O(\ln w)\right) .\qquad (16)
```
Use the same partial exposure as in [the four-vertex argument](layers.md). With probability at least $`1/2`$, there are $`M\ge c_3w`$ four-vertex tree components and the conditional mean of $`W_s`$ is within $`O(\sqrt w)`$ of its unconditional mean. The latter differs from $k$ by at most $`1+|s-s_0|`$. Given that exposure the remaining variation is **exactly** a binomial $`\mathrm{Bin}(M,1/4)`$ plus a shift. Its probability of reaching the specific value giving $`W_s=k-1`$ is at least the right side of (16), adjusting the constants. Indeed the distance $`v=O(|s-s_0|+\sqrt w)=o(w)`$ from the mode stays in the interior. The mode has mass at least $`1/(M+1)`$ and each log adjacent ratio out to that distance is $`O((v+1)/w)`$. This proves (16) without a limit theorem.

## 2. Two binomial estimates

For $`0\le t\le2x`$ put $`u=\lceil\mu+t\rceil`$. Uniformly,
```math
\Pr(S=u)\ge\exp(-t^2/(2\sigma^2)-o(L)),\qquad
\Pr(S\ge u)\le\exp(-t^2/(2\sigma^2)+o(L)). \qquad (17)
```
Indeed $`\mu/\sigma^2\to1`$ and $`q=o(1)`$. Stirling's estimate in the binomial point probability gives log probability
```math
-\frac{(u-\mu)^2}{2\mu(1-q)}+O\left(\ln Q+\frac{|u-\mu|^3}{\mu^2}\right).
```
Expand the two terms $`-u\ln(u/\mu)`$ and $`-(Q-u)\ln((Q-u)/(Q-\mu))`$ at $`u=\mu`$. The error is $`o(L)`$ by the hypotheses on $L$. For the upper bound it suffices to multiply the largest point probability in this tail by $`Q+1`$. The binomial mode is at most $`\lceil\mu\rceil`$.

## 3. Locating the rejection mass

Splitting at $`\mu+x/2`$, (15) and (17) give $`C\le \exp(-\Omega(L))`$. For the reverse direction choose a small fixed $`\alpha\gt0`$ and take just the term at $`s=\lceil s_0-\alpha x\rceil`$ in the expectation. By (16) and (17),
```math
g/L\le(1-\alpha)^2/2+8 C_1\alpha^2+o(1).
```
The right side is strictly below one half for sufficiently small fixed $`\alpha`$, because the gain is linear and the loss quadratic. We obtain the first pair of bounds in (14) with a common small $c$.

Choose fixed $`\gamma\gt0`$ with $`(1-\gamma)^2/2\gt 1/2-c/2`$. Above $`s_0-\gamma x`$ the entire binomial mass is at most $`\exp(-g-cL/3)`$ eventually by (17). At or below that point we have $`p_s\le\exp(-c_4 L)`$ for fixed $`c_4\gt0`$ by (15). Choose $`0\lt\eta\lt\min(c,c_4)/4`$. Put
```math
u=\mu+\sigma\sqrt{2(g-2\eta L)}.
```
On $`u\le S\le s_0-\gamma x`$ the joint probability with $E$ is at most $`\exp(-c_4 L)\exp(-g+2\eta L+o(L))`$, again by (17). Hence
```math
\Pr(S\ge u\mid E)=\exp(-\Omega(L)).
```
Even multiplying this last bound by $Q$ gives $`o(1)`$. This proves the mean bound in (14). The two costs in this proof are a fluctuation in the **number** of missing edges and a fluctuation in their **arrangement at that number**. Both are needed to get a strict separation.
