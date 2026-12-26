# An exact gap between event tests and the hull

Even a sharp converse for **every event** would leave a gap in the full profile question. Here is a four-bit test for any proposed extension. It passes all 65,536 event inequalities with zero allowance, and it passes both the proper quotient and affine restriction tests. Its three-flat distance is $`1/104`$.

Use integer labels for $`G=\mathbb F_2^4`$ and sign characters $`\chi_a(x)=(-1)^{a\cdot x}`$. Let $`\sigma_1=\sigma_2=-1`$ and all other nonzero frequencies have sign one. Define

```math
 g(x)=\sum_{a\ne0}\sigma_a\chi_a(x),\qquad
 p(x)=\frac{13+g(x)}{208},\qquad w(x)=\frac{g(x)+5}{16}.
```

The entries of $`208p`$ in order from 0 to 15 are

```math
 (24,12,12,16,\quad 8,12,12,16,\quad 8,12,12,16,\quad 8,12,12,16).
```

Every hyperplane is a three-flat. Its uniform law has just one nonzero nonconstant character expectation, equal to one or minus one. Conversely a probability profile with sum of absolute nonconstant character expectations at most one is a hyperplane mixture. Use each magnitude on its sign hyperplane and fill any shortfall with uniform. Fourier inversion proves the identity.

## The distance needs a weighted test

The nonconstant expectations of $p$ are $`\sigma_a/13`$. The test $`0\le w\le1`$ has maximum hyperplane average $`6/16`$, but $`p\cdot w=(5+15/13)/16`$, an excess of $`1/104`$. Moving mass $`2/208`$ from cell 0 to cell 4 changes just the eight frequencies with $`a\cdot4=1`$, all with positive sign. Each magnitude drops by $`4/208`$. The resulting sum of magnitudes is $`15/13-32/208=1`$, so this move attains the distance.

At difference 4, three pairs have score sum above twice the best flat average. In integer labels they are $`(0,4),(3,7),(11,15)`$, all scoring one per pair against $`3/4`$. Thus the [two-pair method](pairs.md) has a specific next case to confront. At whole-word TV $`\epsilon=1/156`$, the desired strict test would force $`\Omega(n)`$ labels. The [linear estimate](linear.md) at `7a033418bea28cc4a434c747ff2d822e7412fe94` by itself does not, because $`\epsilon\lt1/104\lt7\epsilon/3`$. A plane mixture gives $`O(n)`$ by the count construction, as the restrictions below show. No cheaper quadratic list or lower bound of that order is asserted here.

## Every event passes

For an event $C$ let $`t=|C|`$, $`T_a=\sum_{x\in C}\chi_a(x)`$ and $`b=\max_{a\ne0}|T_a|`$. The best hyperplane gives probability $`(t+b)/16`$, so we need $`\sum_{a\ne0}\sigma_a T_a\le13b`$. Parseval gives $`\sum_{a\ne0}T_a^2=16t-t^2\le64`$.

* For $`b\ge3`$, Cauchy bounds the sum by $`\sqrt{15\cdot64}\lt39`$.
* If $`b=0`$ the claim holds immediately. If $`b=1`$ then $`t=1`$ or $`15`$ by Parseval. The sum is a signed value of $g$, of magnitude at most 11.
* If $`b=2`$, all the $`T_a`$ are even. For $`t=2,4,12,14`$, the sum of absolute values is $`(16t-t^2)/2\le24`$. Size eight would require sum of squares 64, impossible since $`15\cdot4=60`$. At size six or ten every magnitude equals two. The number of positive signs is at most ten, because $`\sum_{a\ne0} T_a=16\mathbf1_{0\in C}-t\le10`$. At least three signs therefore disagree with the thirteen positives of $`\sigma`$. The signed sum is at most $`30-3\cdot4=18`$.

## Lower-dimensional checks

Each three-bit quotient has seven nonconstant expectations of magnitude $`1/13`$ and hence is a plane mixture. Uniform lifting along its kernel gives a three-flat mixture. Every coarser quotient also admits some such lift.

For the conditional law on a hyperplane $`\chi_a=\tau`$, $`\tau\in\{-1,1\}`$, the seven nonconstant expectation magnitudes, one for each remaining frequency pair, are

```math
 \frac{|\sigma_b+\tau\sigma_{a+b}|}{13+\tau\sigma_a},
 \qquad b\notin\{0,a\}.
```

When the denominator is 14 the sum is at most one. When it is 12 and $`\tau=1`$, exactly one negative sign remains among the paired frequencies, so one pair cancels. At denominator 12 and $`\tau=-1`$, at most two pairs contribute. Thus every restriction is a plane mixture as well. Taking the two sides of any hyperplane shows $`D_2(p)=0`$. Further restriction to any affine plane gives a mixture of uniform pairs, since two planes within three bits meet in a line, a plane or the empty set.

This is a profile obstruction to using events and separate images as a complete criterion. It imposes no claim about the feasibility of the full collection of paired **word** comparisons for this profile.

Run `python3 -B -W error weighted.py` here. The [integer check](weighted.py) enumerates all events, 30 hyperplane restrictions and 15 one-direction quotients, the score comparison, paired scores and the repaired law. The smallest slack of a nontrivial event is $`2/208`$.
