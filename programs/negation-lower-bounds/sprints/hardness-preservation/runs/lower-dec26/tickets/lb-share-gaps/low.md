# Moving the errors at low numbers of ones

Write $`N=r+Q`$, $`1.99Q\le r\le2Q`$, $`e=\binom{\lceil w/2\rceil}2=(.25+o(1))Q`$. All logs in the estimates are natural. Set
```math
F(n,x)=n\ln n-x\ln x-(n-x)\ln(n-x),
```
with $`0\ln0=0`$. Thus $`\ln\binom nk=F(n,k)+O(\ln(n+1))`$. A rate bound $b$ for a quantity means magnitude at most $`\exp((b+o(1))Q)`$ uniformly over the stated indices. Polynomial losses do not affect these rates.

## Input to the calculation

Put $`J_0=e+\lfloor .20Q\rfloor`$. Consider an integral error array $`d_j`$ at total weights $`j\lt J_0`$. Assume zero error below $`e-1`$. For $`u=\max(0,(j-e)/Q)`$ assume the following upper rate.
```math
E(u)=\max_{0\le t\le u}\min\{F(1,.25+t),\ F(2,u-t)+F(.75,t)\}. \qquad (4)
```
This bound allows the smaller of two costs for every cell with $`e+tQ`$ graph edges. The first counts a polynomial number of words times the graph layer size. The second allows every tree word but counts only graphs containing a clique, by a union bound over at most $`2^w`$ choices and the remaining free edges. The shift from $j$ to $`j+1`$ in a crossing calculation changes rates by $`o(1)`$. The proof uses both bounds.

## Nodes for (1)

Let $`\nu`$ on $`[.20,1.53]`$ have the following piecewise constant density.

| Interval | Density | Mass |
|---|---:|---:|
| $`[.20,.45]`$ | $`2/5`$ | $.10$ |
| $`[.45,1]`$ | $`37/55`$ | $.37$ |
| $`[1,1.53]`$ | $1$ | $.53$ |

For $`i=1,\ldots,Q`$ take the quantile at $`(i-1)/Q`$ including the left endpoint, multiply by $Q$, round down and add $e$. These are the integer nodes $`y_i`$ in [the interpolation lemma](transport.md#interpolation-lemma). The maximum density one guarantees distinct nodes and $`y_1=J_0`$.

Define
```math
P(x)=1+\int\ln|x-v|\,d\nu(v)=\sum_{i=0}^3 c_i g(x-b_i),\qquad g(y)=y\ln|y|,\quad g(0)=0.
```
Here $`b=(.20,.45,1,1.53)`$ and $`c=(2/5,37/55-2/5,1-37/55,-1)`$. The identity follows by integration. At a source $u$ the product factor in [bound (2)](transport.md) has rate $P(u)$. At a receiving node $`v=(y_i-e)/Q`$ the absolute interpolation weight $`|L_i(j)|`$ has rate $`P(u)-P(v)`$. Indeed divide distances by $Q$, use Stirling's estimate for $`Q!`$ and omit the self term in the denominator. The empirical distribution of the normalized nodes has discrepancy $`O(1/Q)`$ on intervals. Truncate the log below $`-\ln Q`$ and integrate by parts for error $`O(\ln Q/Q)`$ in the average. The continuous truncation costs $`O(1/Q)`$ by bounded density. Distinct integer distances require no truncation in the sum. Shifting a source or a node by $`O(1/Q)`$ changes the limiting potential by $`o(1)`$ by continuity.

## Strict margins

The following bounds hold on the full indicated intervals.
```math
\begin{aligned}
E(u)+P(u)&\lt 1.240 &&(0\le u\le .20),\\[0pt]
F(2.74,v)+P(v)&\gt 1.242 &&(.20\le v\le1.53).
\end{aligned} \qquad (5)
```
The [rational check](margins.py) is part of this calculation. Here is the reduction to finitely many inequalities.

* Bound the minimum in (4) by the weighted average with first weight $.2955$. All three entropy terms and the potential to the left of its support are concave in their arguments. Upper bound them by their tangent planes at $`u=.16246`$, $`t=.05543`$. The resulting affine function is below $1.240$ at each of the three vertices of $`0\le t\le u\le .20`$.
* On the receiving interval evaluate at spacing $.001$ including the endpoints and all changes of density. Each grid value exceeds $1.243$. The entropy lies above its chords. On each grid interval the absolute deviation of an individual $`g(v-b_i)`$ from its chord is at most $.0005$. Indeed on the positive half-line the maximum chord error for an interval of length $d$ occurs at the origin since $`g''(x)=1/x`$ decreases. There it is $`d/\exp(1)`$. Reflect for negative arguments. Sum with $`\sum |c_i|=2`$.

More precisely the checks use outward log bounds. After reducing a positive argument to $`[1,2]`$ by powers of two, expand the log at $`t=(x-1)/(x+1)`$ as twice the sum of $`t^{2i+1}/(2i+1)`$. For $`i=0,\ldots,19`$ the code rounds down in units of $`10^{-18}`$ and checks the geometric tail bound. Its midpoint error after scaling is below $`10^{-14}`$ for the checked range. The tolerance $`10^{-8}`$ exceeds the cumulative error, since the affine and grid expressions have sums of absolute log multipliers below $100$.

## The two capacity estimates

Apply (1) linearly to $`\sum_{j\lt J_0} d_j z^j`$ and write its decomposition as $`(1+z)^Q A+R`$.

1. **Receiving weights.** By (5) the coefficients of $R$ at $`J=e+vQ`$ have rate at most $`F(2.74,v)-.002`$. Rounding each coefficient of $A$ independently to a nearest integer has no effect below $`J_0`$ and no effect above $`y_Q`$. In between, the induced remainder has rate at most $`\ln2\lt.694`$. Throughout this interval $`F(2.74,v)\ge F(2.74,.20)\gt.71`$. Thus the exponential margin survives.
2. **Constant answers.** Every nonzero requested correction at tree rank $h$ is at most $`\binom rh\exp(-\Omega(Q))`$. The support is from $`e-1`$ up to $`y_Q-Q\le(.78+o(1))Q`$. For $`x=h/Q\ge .63`$, the product estimate in (2) and (5) gives rate at most $1.240$ against tree rate at least $`F(1.99,.63)\gt1.242`$.

For the smaller ranks in part 2 use the other estimate in (2) and the crude $`E(u)\le F(2.75,u)`$ from convolution. It suffices to compare
```math
F(2.75,u)+F(1+x-.25-u,x-.25-u)\quad\text{with}\quad F(1.99,x)
```
for $`.25+u\le x\le .63`$ up to vanishing shifts. At fixed $u$ the excess of the left side increases with $x$. Its derivative has the sign of the comparison of $`(1+x-.25-u)/(x-.25-u)`$ with $`(1.99-x)/x`$, and even $`u=0`$ gives the first quantity larger since $`2x^2-1.49x+.4975\gt0`$. At $`x=.63`$ the left side is increasing up to $`u=.20`$, as seen by differentiating in $u$. There the left side is below $1.221$ and the right side exceeds $1.242$, also checked in [margins.py](margins.py). Thus both capacities hold including polynomial losses. All estimates apply separately to counts and individual tree incidences.
