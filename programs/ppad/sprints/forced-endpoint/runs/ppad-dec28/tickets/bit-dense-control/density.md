# How often does the path continue?

**BARRIER · uniform · candidate.** Under the uniform law on distinct promised prints at fixed dimension, discard every print whose source path continues past its first edge. At locality three the discarded fraction is at most $`2^{-\gamma m+o(m)}`$, even separately within each colour, with $`\gamma\gt 3/10`$ defined below. On every survivor the same truth-table bit is the answer. This single deletion therefore hits **every** full Boolean restriction of raw printed bits whose answer has real tree width greater than one. The argument does not count restrictions or assume disjointness.

## Measure

Use the [fixed-width print](../bit-optional-statistic/maps.md#printing-the-controls) at `6a20926a8440bfc40285a8d1322b3b36aa9b92a5` and the [source and mutual-edge conventions](../../../../../../CONTROL.md) at `af7644ef53d6bf1bc10246d73ff37c9e0046526c`. At $K=3$, write $`w=\lceil\log_2(m+1)\rceil`$. The header $`1^m0`$ and two lists of $m$ rows give length $`N=m+1+2m(2+3w+8)`$, strictly increasing in $m$. A row of arity $j$ uses an ordered list of $j$ distinct one-based names and $`2^j`$ truth bits in lexicographic order. Pad both fields on the right with zeros. A named argument may be immaterial. Self-dependence is allowed.

With $`(m)_j`$ the falling factorial, including zero when $j\gt m$, put

```math
W_m=\sum_{j=0}^3(m)_j 2^{2^j}=2+4m+16(m)_2+256(m)_3,\qquad A_m=W_m^{2m}.
```

This counts all syntactically valid strings at the length, including different wirings of equivalent maps. Every choice of rows is equally likely before conditioning. No quotient by functions, graph isomorphism or unused arguments is made. Write $`V_m`$ for the source-valid count and $`B_m^b`$ for the promised count with answer $b$. Write $`E_m`$ for the source-valid count with a second mutual step, whether or not promised.

## Counting the first and second steps

For a vector $t$ of weight $i$, a row misses its support with probability $`a_m(i)=W_{m-i}/W_m`$. In that event $0,t$ address the same cell. Otherwise the two entries are independent fair bits. Since every successor row at zero is fair and independent, the count with $`t=S(0)\ne0`$ and $`P(0)=P(t)=0`$ is

```math
\frac{V_m}{A_m}=8^{-m}\sum_{i=1}^m {m\choose i}(1+a_m(i))^m. \qquad (1)
```

Let $h_2$ denote binary entropy with the continuous endpoint convention. Define

```math
\gamma=\max_{0\le x\le1}\left[h_2(x)+\log_2(1+(1-x)^3)-1\right].
```

At $x=1/4$, $`h_2(x)\gt4/5`$ and $`1+(1-x)^3=91/64\gt\sqrt2`$. The maximum is interior. Uniformly in $i$, $`a_m(i)=(1-i/m)^3+O(1/m)`$ by the row polynomial. Bounding each binomial coefficient from above by its entropy exponential and taking the closest type to a maximizer for the lower bound gives

```math
V_m/A_m=2^{(-2+\gamma)m+O(\log m)}.
```

Indeed the binomial mass at its mean for bias $i/m$ is maximal and hence at least $1/(m+1)$. Requiring any one specified first bit of $t$ preserves this estimate since the closest interior type gives a constant fraction to each bit.

For a second edge write $`v=S(t)`$. It must satisfy $P(v)=t$, so $v$ differs from both $0$ and $t$. Group ordered pairs $t,v$ by their four counts of coordinate pairs. On one such class set $`d=t\oplus v`$. The probability of the prescribed two edges and source tests on a particular pair is exactly

```math
2^{-m}\left(\frac{1+a_m(i)}4\right)^m Q(d)\,R(t). \qquad (2)
```

Here $Q$ and $R$ are probability laws on whole words, **constant as laws throughout this class**.

* Given $S(0)=t$, the difference $`S(t)\oplus t`$ has independent coordinates of bias $`(1-a_m(i))/2`$. This gives $Q$.
* Given $P(0)=P(t)=0$, the outputs of $P(v)$ are independent with a common bias. Its value depends only on the joint counts, since input names are exchangeable in every row. This gives $R$. Explicitly, putting $`j=|v|`$ and $`l=|d|`$, one row realizes the two zeros and prescribed bit $c$ at $v$ with probability
  $`(1+a_m(i)+(-1)^c(a_m(j)+a_m(l)))/8`$.
  For three distinct addresses the probability is $1/8$. Equality of just two addresses doubles it if compatible and gives zero otherwise. When all coincide it is $1/2$ for zero and zero for one. Averaging gives the formula. Divide the case $c=1$ by the row probability of the initial two zeros for the bias.

The two lists remain independent under the separate conditioning. On the class, $`(t,v)\mapsto(d,t)`$ is injective, so the sum of $`Q(d)R(t)`$ is at most one even though the laws change between classes. The leading factor in (2) is at most $`4^{-m}`$. There are at most $`(m+1)^3`$ classes. Thus

```math
E_m/A_m\le(m+1)^3 4^{-m}. \qquad (3)
```

## Preserving the exponent under the full promise

Condition a base of dimension $n$ on one prescribed first step as above, or on two prescribed steps of positive probability. Keep the set $U$ of designated edge tails, respectively $`\{0\}`$ or $`\{0,t\}`$. A mutual edge tail is a fixed point of $`P\circ S`$. Stray tails on **any** component must be addressed.

**Expected count per class.** Group potential tails $u$ by their two weights inside and outside the support of $t$. Within each class the law of $S(u)$ is independent of the choice of $u$. Indeed a permutation of input positions preserving $t$ and zero preserves every successor row law conditional on its prescribed evaluations. Output row labels stay put, even when $v$ is prescribed. The independent, conditioned predecessor list therefore gives the same law of $`P(S(u))`$ throughout the class. Summing its probability at $u$ over the class shows the expected number of fixed tails there is at most one. No independence between different tails is used.

**Removing the other tails.** Let $`n\le m`$, $`r_0=\lceil m^{1/3}\rceil`$ and

```math
L=\left\lceil3m\ln(m+1)/r_0\right\rceil,\qquad
h=L+4(r_0+1)^2+2.
```

For a one-step base test $`f_j(u)=u_j`$. For a two-step base choose an anchor $a$ with $`t_a=1`$ and test $`f_j(u)=u_j\oplus t_j u_a`$. These tests vanish on $U$. At least $`\mathrm{dist}(u,U)`$ indices give one, since in the second case the full vector is either $u$ or $`u\oplus t`$.

Draw $L$ indices independently with replacement. A word farther than $`r_0`$ from $U$ survives all tests with probability at most $`(m+1)^{-3}`$. There are at most $`(n+1)^2`$ weight classes altogether. The words within distance $`r_0`$ of $U$ occupy at most $`2(r_0+1)^2`$ classes. Hence over both draws and bases the expected number of surviving stray fixed tails is at most $`2(r_0+1)^2+1`$. By Markov, at least half the bases admit a list with at most $`4(r_0+1)^2+2`$ survivors. Add one detecting test per survivor and repeat tests to fill $h$ slots. Existence suffices for counting.

Append $h$ bits $z$, keeping all base rows on the original coordinates. For slot $k$ with chosen test $f$ set $`S_k=f(u)\land\neg z_k`$ and let $`P_k`$ copy its own input. The new fixed-point equation $`z_k=f(u)\land\neg z_k`$ is solvable exactly for a passing test, with unique bit zero. These are at most three-local, even for a pair test. Thus exactly the designated edges survive, with their new coordinates zero and the predecessor of zero still zero. The extension is injective in the base print, since the old rows can be read back after undoing the name-width change. Choose one list per suitable base.

For one step use $n=m-h$ and sum over all nonzero $t$ of first bit $b$. If $`V_n^{(b)}`$ counts that source-valid part, we have the explicit denominator bound

```math
B_m^b\ge \tfrac12 V_n^{(b)}
=\tfrac12 A_n 8^{-n}\sum_{i=1}^n {n-1\choose i-b}(1+a_n(i))^n, \qquad (4)
```

with impossible binomials zero, for $n\ge2$. Since $`h=O(m^{2/3}\log m)`$ and $`\log_2(A_m/A_n)=O(h\log m)=o(m)`$, the upper bound by $V_m$ matches on the exponential scale. Both colours satisfy

```math
B_m^b/A_m=2^{(-2+\gamma)m+o(m)},\qquad
E_m/B_m^b\le 2^{-\gamma m+o(m)}. \qquad (5)
```

Every remaining promised print has $`S(0)`$ as a genuine sink. Its first bit is the first truth slot of the first successor row regardless of arity. As a function on any remaining complete subcube this is a constant or a projection. It has rank at most one at every cut. The deletion is simultaneously valid for all placements of the free bits and all trees. This is a statement about the specified measure. It does not give a worst-case separator.

## Verification and comparison

[Guards.lean](Guards.lean) proves the normalized product bound on one class, the common-law expectation inequality and both guard implications, taking the probabilistic laws and tests as inputs. [counts.py](counts.py) checks the three-address row formula against enumerated rows on 258 ordered pairs through $m=4$. At $m=1,2$ it groups equal row functions with their exact print multiplicities and checks (1) and the exact sum in (2) against all pairs of maps. At $m=2$ there are 180,369 source-valid prints, 16,750 second steps, 55,804 blue and 107,377 red promised prints, and 11,280 promised disagreements with the first bit of $S(0)$. These are author checks.

The [method of types](https://doi.org/10.1109/18.720546) supplies the familiar counting pattern. [Moisset de Espanés, Osses and Rapaport, 7 March 2012, Section 2.1](https://arxiv.org/pdf/1203.1595v1#page=4) count an expected one fixed point with source nodes fixed in a random Boolean network. [Mori and Mochizuki, 2017, abstract](https://doi.org/10.1103/PhysRevLett.119.028301) use neutrality on a feedback arc set. Here the conditioning specifies actual edges of two maps. We use a separate common law per weight class, then enforce the promise by extra tests. No unconditioned expectation theorem is imported.
