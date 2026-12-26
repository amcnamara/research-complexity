# How slowly can the sum of the extreme counts move?

Partition the $Q$ graph positions into $D\ge 3$ classes with sizes $`N_i`$ differing by at most one. Use a uniformly random set of $s$ missing edges, $`w/5\le s\le9w`$, and let $`X_i`$ be the missing counts. Put
```math
T=\max_i X_i+\min_i X_i,\quad m_0=s/D,\quad \Phi(v)=v\sqrt{\ln(eD/v)},\quad \Phi(0)=0.
```
We need a bound uniform for large fixed $D$. All constants below are absolute, for $w$ sufficiently large depending on $D$. Fix any polylogarithmic $B$ with $`B/\ln w\to\infty`$. In the application $`B=10jm\ln w`$.

For an increasing upper quantile $`f(T)`$ with mean $p$ at $s$ and $`e^{-B}\le p\le 1-e^{-B}`$, the drift under one more draw satisfies
```math
0\le \mathbb E_{s+1} f(T)-p
\le C\frac{\Phi(\min(p,1-p))}{\sqrt{wD}}. \qquad (18)
```
As before the quantile is zero below its integer threshold, one above it and in $`(0,1]`$ there. If it is rounded up to the indicator of its support, the increase in mean at $s$ is at most
```math
C\sqrt{D/w}\,\Phi(\min(p,1-p)).\qquad (19)
```
Both estimates also hold for $`T=X_1`$. That choice needs only two counts since $`s-X_1`$ suffices for the rest.

## 1. Two tails of one atom

Write $`P(x)=\prod_i\binom{N_i}{x_i}/\binom Qs`$. Let $`b_+(x)`$ and $`b_-(x)`$ count ties at the maximum and minimum respectively. For the single-coordinate score put both numbers equal to one. We claim for any integer $k$ that
```math
\begin{aligned}
\mathbb E_s[b_+(X)\mathbf1_{T=k}]&\le C m_0^{-1/2}\Phi(\Pr_s(T\gt k))+e^{-3B},\\[0pt]
\mathbb E_s[b_-(X)\mathbf1_{T=k}]&\le C m_0^{-1/2}\Phi(\Pr_s(T\lt k))+e^{-3B}.
\end{aligned} \qquad (20)
```
There is no factor $D$ for choosing a tied index in (20).

Use $`R(x)=\max_i|x_i-m_0|/\sqrt{m_0}`$. We have
```math
\Pr_s(R\ge v)\le 2D\exp(-c v^2)\quad (1\le v\le\sqrt{m_0})
```
for some absolute $`c\gt0`$. Indeed for any positive $z$, $`\mathbb E_s z^{X_i}\le(1+(z-1)N_i/Q)^s`$. For $`z\ge1`$ expand in marked draws as in [the one-class estimate](mixture.md), and for $`z\lt1`$ count the unmarked draws with $`1/z`$. The means differ from $`m_0`$ by $`O(1/w)`$. Use $`z=\exp(\pm c'v/\sqrt{m_0})`$ with a sufficiently small absolute $`c'\gt0`$ and the exponential moment bound. In particular for any event $A$ of probability $a$,
```math
\mathbb E_s[(1+R)\mathbf1_A]\le C\Phi(a)+e^{-4B}.
```
Integrate the minimum of $a$ and the tail bound, splitting at $`\sqrt{c^{-1}\ln(2eD/a)}`$ if in range, and use $`R\le s/\sqrt{m_0}`$ beyond the range. We may discard sources with $`R\gt K\sqrt B`$ for a large absolute $K$, with cost at most $`D\Pr_s(R\gt K\sqrt B)=o(e^{-4B})`$.

At a remaining $x$ with $`T(x)=k`$, choose **any** maximizing index $i$. Use its next two indices $a,b$ cyclically and put $`v_i=2e_i-e_a-e_b`$, where $`e_i`$ is a coordinate vector. Send the marked source $`(x,i)`$ to every
```math
y=x+l v_i,\qquad 1\le l\le \left\lfloor\frac{\sqrt{m_0}}{1+R(x)}\right\rfloor .
```
All counts are feasible since $`K\sqrt{B m_0}=o(m_0)`$ and $`N_i/m_0\to\infty`$. At each step the maximum goes up by two and the minimum drops by at most one. All targets have $`T\gt k`$. The maximum is now unique and identifies $i$. For this $i$ the inverse step is fixed, and at most one distance can lead back to a source of score $k$ with that maximum. Indeed starting at the farther such source the forward steps strictly increase the score. Thus the target sets of different marked sources are disjoint.

Uniformly $`P(y)\ge c' P(x)`$ for some absolute $`c'\gt0`$. For a unit transfer from coordinate $a$ into $i$ the mass ratio at $z$ is
```math
\frac{N_i-z_i}{z_i+1}\frac{z_a}{N_a-z_a+1}.
```
Throughout these transfers its log has absolute value at most $`C(1+R(x))/\sqrt{m_0}`$ by the class-size difference of at most one and the distance at most $`(R(x)+2)\sqrt{m_0}`$ from $`m_0`$. There are at most $`2\sqrt{m_0}/(1+R(x))`$ unit transfers. Also $`|R(y)-R(x)|\le2`$. Hence for each marked source
```math
P(x)\le\frac{C}{\sqrt{m_0}}\sum_{y}(1+R(y))P(y).
```
Summing proves the first bound of (20). For the second, mark any minimizing index and move by $`-v_i`$. The minimum drops by two, the maximum rises by at most one and the minimum becomes unique. The proof is identical with the inequalities reversed. For the single-coordinate score always mark index one. Its value changes strictly and identifies the distance moved. No extremality is needed.

## 2. Drift versus rounding

Rounding up costs at most the threshold atom. Its strict upper tail has probability at most $p$ and its strict lower tail at most $`1-p`$. Apply (20) in both directions and use that $`\Phi`$ is increasing, proving (19).

Couple layers by one new missing edge. The score increases by at most one. For the sum of the extremes, a change requires adding in a maximum class or at a unique minimum. Given the old vector, the probability of a change is at most $`4b_+(X)/D`$ because every class has conditional probability at most $`2/D`$. In reverse remove one uniform member of the new sample. The change requires removal in a minimum class or at a unique maximum. Given the new vector it costs at most $`4b_-(X)/D`$ outside the discarded range for that layer. The single-coordinate version requires a change in its own class in either direction.

For a step score $`\mathbf1_{T\ge k}`$ with old probability $a$, the change needs old score $`k-1`$ and new score $k$. The strict upper tail at the former has probability $a$ and the strict lower tail at the latter has probability at most $`1-a`$. Use (20) in the old and new laws respectively. This bounds the increment by each of
```math
C\Phi(a)/\sqrt{wD}+O(e^{-3B}),\qquad
C\Phi(1-a)/\sqrt{wD}+O(e^{-3B}).
```
An upper quantile is a convex combination of two such steps. Concavity of $`\Phi`$ on $`[0,1]`$ gives both bounds with $p$ in place of $a$. The error is absorbed because both masses are at least $`e^{-B}`$. This proves (18).
