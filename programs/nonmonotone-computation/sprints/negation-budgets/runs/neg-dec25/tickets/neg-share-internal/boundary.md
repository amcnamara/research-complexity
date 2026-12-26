# Other exact success boundaries

The [two-thirds construction](internal.md) profits from having only two columns to repair. The same principle reaches the other fixed adjacent-budget thresholds in the [05:35:58 report](../../reports/2026-12-26-053558-budgets.md#three-comparisons) at `39a749fa557adc6a4dbce8d6ce664a6619f52f52`. This is a separate extension. It is not needed for the direct one-NOT circuit.

**Claim.** Suppose an increasing bit $F$ has a score $`T=2v+F`$ with $`0\le v\le d`$ and positive circuits for its cuts of total size $s$. For integers $`1\le b\lt d`$, a single DAG with $`\lceil\log_2(b+1)\rceil`$ NOTs and $`2n+O(\log(d+1))`$ independent positive fair inputs attains success at least

```math
p=\frac{1+b/d}{2} \qquad (11)
```

on every data input. The gate cost is $`O(s+d(n+1)+\mathrm{poly}(d))`$ with an absolute polynomial. In particular, from an exact $`k+1`$ NOT source of size $s$ on an increasing target, take $`b=2^k-1`$ and $`d=2b+1`$. For each fixed $`k\ge1`$ the report's linear conversion at **equality** holds internally. Higher fixed success incurs the same near-square obstruction as in the report because freezing coins yields an external law. Only this last lower bound uses the sparse premise.

## Two arrays of integer values

Write $`\beta=b/d`$ and $`\alpha=(1-\beta)/2=1-p`$. Take a power of two $P$ in $`[16d,32d)`$. There are $P$ equally likely leading coin values $`l=0,\ldots,P-1`$. For each leading value there are $M$ remaining words, where $`M=P^2 4^{n+1}`$. Put $`H=PM`$ and $`e=\lfloor H\alpha\rfloor`$. For $`0\le j\le d`$ define

```math
\gamma_j=j\beta+\alpha,\qquad
r_j=\begin{cases}
\lceil Hj\beta\rceil & P\gamma_j\ \text{is integral},\\[0pt]
\lfloor Hj\beta\rfloor & \text{otherwise},
\end{cases}
\qquad c_j=r_j+e.
```

We build jointly positive integer functions $`R_j,C_j`$ (meaning their threshold bits are positive). The coin sums of $`R_j`$ and of the uncorrected $`C_j`$ are $`r_j,c_j`$. At true inputs $`C_j`$ may receive extra units. For $`R_j`$ take the integer function $`\lfloor (r_j+Z)/H\rfloor`$, with $Z$ the full unsigned coin value, leading part $l$. Use the analogous formula initially for $`C_j`$. Each such function is constant or a constant plus a positive binary comparison. Its sum is the numerator by counting the remainder.

If $`P\gamma_j`$ is integral then $`c_j=H\gamma_j`$, so $`C_j`$ is already constant within each leading value. Otherwise $`C_j`$ changes within just one leading value. Write $`K=c_j\bmod M`$. In that exceptional group $`C_j`$ takes the higher value on $K$ words. Since the fractional part of $`P\gamma_j`$ is between $`1/(2d)`$ and $`1-1/(2d)`$ and $`|c_j-H\gamma_j|\lt2`$,

```math
M/(4d)\le K\le M-M/(4d).
```

We replace the higher-value test in that group using a positive predicate with **exactly** $K$ successes at every false input and at least $`K+4`$ at every true input. Below and above the group keep the two respective constant answers. The result is positive using the OR of a strict leading comparison with the weak comparison AND the replacement. The construction of the predicate is given below.

### Why the two arrays remain ordered

At fixed leading value $l$, both the original and modified entries with desired mean $x$ belong to the interval

```math
\left[\left\lfloor x+l/P-2/H\right\rfloor,\space
\left\lfloor x+(l+1)/P+2/H\right\rfloor\right],
```

with $`x=j\beta`$ or $`x=\gamma_j`$. This follows by the rounding bounds and the fact that replacement only uses the two values already present in the group. Means separated by at least $`1/(2d)`$ have their entire intervals ordered, since $`1/P+4/H\lt1/(2d)`$. Thus each array is nondecreasing in $j$, and for $`1\le j\le d`$,

```math
R_j\le C_j\le R_{j-1}+1 .
```

Indeed the mean gaps here are both $`\alpha\ge1/(2d)`$. Also $`R_0=0`$, $`0\le C_0\le1`$ and $`R_d=b`$. Append $`C_{d+1}=b+1`$. In particular $`R_j\le C_j\le C_{j+1}\le R_j+1`$ for every data rank $j$.

Use $`R_v`$ and $`C_{v+F}`$. The ranks $v$ and $`v+F`$ are counted by the even and odd cuts of $T$. For a threshold on an array value, OR over the indices of the conjunction of reaching at least that index with the corresponding threshold bit. Array order just proved makes this exact. Their sum is a positive score of width $b$ whose parity is the difference $`C_{v+F}-R_v`$, always a bit. Binary search on the even cuts and reading the selected odd cut therefore suffice, as in [the explicit-list conversion](conversion.md#any-small-explicit-dyadic-list).

### Exact integer margins

On a no input the number of ones is $`c_v-r_v=e`$. On a yes input set $`j=v+1`$. The appended endpoint always succeeds. For other $j$, if $`P\gamma_j`$ is integral we have $`r_{j-1}=\lfloor H(j-1)\beta\rfloor`$. This is by the rounding rule unless the preceding grid point is integral too, in which case $`P\beta`$ is integral. Hence

```math
c_j-r_{j-1}=\lceil Hp\rceil=H-e.
```

Otherwise $`c_j-r_{j-1}\gt Hp-3`$, since rounding the two ranks loses less than two and rounding $`H\alpha`$ loses less than one. The four additional units more than suffice. This is why the direction of rounding at an exact group edge matters.

## The exceptional group

The remaining coin word consists of two integers $`a,t`$ in $`[0,P-1]`$ and a tail of $`N=4^{n+1}`$ possibilities. In the tail use paired witnesses for the $n$ data bits and two spare bits. Let $J$ test whether some pair is doubled and $W$ require every pair occupied, the decoded word accepted by $F$ and below the data. These are the positive gates of (3)–(4) with the leading guard removed. They may ignore the spare bits. All signs of the ordinary computation of $F$ are supplied by the pairs. One can obtain such an ordinary computation from the supplied score by taking its parity using the cuts.

First accept all words with $`t=P-1`$ and either $`a\gt0`$ or $J$. This count $A$ lies between $`(P-1)N`$ and $`PN`$. The $`(P-1)^2 N`$ words with $`a\gt0`$ and $`t\lt P-1`$ allow any additional count up to their cardinality. OR in the test $`a\gt0`$ AND a suitable unsigned threshold on the remaining word, including the two integers. Choose it to add exactly $`K-A`$ words in that region. On $`t=P-1`$ this adds nothing new. No test for $`t\lt P-1`$ is needed. A threshold exists by scanning the ordered positions in the region, and its fixed binary digits suffice for implementation. The interval of counts contains $K$ because $`A\le M/P`$ and $`A+(P-1)^2N\ge M(1-2/P)`$.

Finally OR in $`[t=P-1]\land W`$. Newly accepted words must have $`a=0`$ and no doubled pair, so this changes no answer on false inputs. For true inputs encode the data itself in the pairs and let the two spare bits vary. All four words are new. This proves the promised predicate, with its behavior outside the group masked by positive leading comparisons.

Compute $J$ and $W$ only once. Each of the $`O(d)`$ binary comparisons on words of length $`O(n+\log d)`$ takes linear size. The selections and final counts use only polynomially many additional gates in $d$. Together with the supplied cuts this gives $`O(s+d(n+1)+\mathrm{poly}(d))`$ as asserted. For a fixed adjacent budget discard unused data coordinates first, so the term depending on $n$ is at most linear in the original source size plus one.
