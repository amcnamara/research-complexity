# Why exact profile recovery would need more of the target

At the same dimensions and central weights, two increasing tables of graph cutoffs can agree on all named pins and have graph-layer answers differing by a constant fraction at **one fixed tree rank**. This tests an exact strengthening of [the rank estimate](ranks.md). These example pins are their own common data. They do **not** implement K3's data.

Let $`s=\Theta(w)`$, $`h=\lfloor rs/Q\rfloor`$ and $`r=\Theta(Q)`$, including the proposed range $`1.99Q\le r\le 2Q`$. We give the examples in the zero and rejection convention. Use zero below graph column $`s-1`$ and one above $`s+1`$. Inside those three columns use zero at total weight less than $`h+s`$, one above, and break ties by the following rule. All ties are incomparable across distinct inputs, so every rule depending only on the tree word and graph count preserves both orders.

Take tree words in full orbits of cyclic shifts on the $r$ labeled positions. Each orbit at tree weight $t$ has size $r$ and contains each position in exactly $t$ words. The left table includes ties in columns $`s-1,s+1`$ on respectively $`M a,M c`$ such orbits. The right table includes ties in column $s$ on $`M b`$ orbits. No other ties are included. Here
```math
a=(Q-s+1)(Q-s),\quad b=2s(Q-s),\quad c=s(s+1).
```
The resulting accepted tie masses in the three columns are proportional to
```math
a\binom Q{s-1} : b\binom Qs : c\binom Q{s+1}=1:2:1.
```
Thus total counts and summed graph weights agree. The tree weights agree in sum by subtraction. Both sides are transitive on tree positions and on graph positions separately. Hence every single-bit incidence agrees, which with the counts gives both pins at all remaining weights.

At each of $`t=h-1,h,h+1`$ the words in short orbits number at most
```math
\sum_{d\mid\gcd(t,r),\ d\ge2}\binom{r/d}{t/d}=o\left(\binom rt\right).
```
Indeed each short word is periodic and its repeats divide both numbers. The summands have logs at most $`(t/2)\ln(er/t)`$ while $`\binom rt\ge(r/t)^t`$. The ratios of the available word counts at $`h+1,h-1`$ to the middle count are asymptotic respectively to $`(Q-s)/s`$ and its reciprocal. Thus $`M=\lfloor\binom rh/(2rb)\rfloor`$ fits all three requirements and the middle graph column on rank $h$ differs by a fraction tending to one half.

For the smallest test take $`r=4,Q=2,h=2,s=1`$. Instead of the scaling above, take all four singletons and all four triples on the left, and the four pairs forming a cycle on the right. The graph binomials give the same tie mass ratio. [ambiguity.py](ambiguity.py) checks both orders and enumerates every pin on this cube and a fifteen-bit cube, then tests the full-orbit capacities at 702 parameter choices. The larger tests use the maximum common scale from the lower bounds on available orbits and check a middle fraction exceeding one quarter.

These elementary trades preserve order by confining the freedom to one total weight. Extending the idea to a simultaneous realization would require controlling both adjacent shadows at **all** the free weights. This is precisely where independent per-weight choices can fail.
