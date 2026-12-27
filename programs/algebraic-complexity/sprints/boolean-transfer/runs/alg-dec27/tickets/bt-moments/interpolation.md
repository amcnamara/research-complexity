# The cost of evaluating a cap can be below its threshold degree

**GRID · formal · candidate.** On $m$ seams the symmetric rules already admit support $`Q^{(C/2+o(1))m}`$ or smaller when $`h=\lfloor Cm\rfloor`$ with $`1\lt C\lt 2`$ and $`k\to\infty`$. This is an actual set of Boolean evaluations, with the stronger requirement that **every** intermediate moment be one. The same rules have high degree in the threshold model below.

## Moment problem

Let $`x_{ij}`$ be Boolean inputs, with seams $`1\le i\le m`$ and labels $`1\le j\le Q`$. A binary linear functional $`\Lambda`$ is the XOR of evaluations on $T$ distinct joint settings after cancelling repetitions. For nonempty supports $`S_i\subseteq[Q]`$ its moment is

```math
 \mu(S)=\Lambda\left(\prod_i\prod_{j\in S_i}x_{ij}\right),
 \qquad e_i=|S_i|-1,\quad |e|=\sum_i e_i .
 \qquad (1)
```

For $`|e|\le h`$, require one if $`e=0`$, and zero if any $`e_i\ge k`$. All other moments are free. Assume $`1\le k`$, $`Q\ge h+2`$. We can take $`k\le h+1`$ since higher caps add no condition. The asymptotic comparisons below use $`m\to\infty`$, $`h=O(m)`$ and $`\log_2 Q\ge m^3`$, as in the large-alphabet application. The number of settings is the quantity being priced, irrespective of any circuit representation of the functional.

## A limit on threshold expansions

Suppose the moments depend only on $e$, with values $`f(e)`$. The representation by coordinate thresholds on the lower simplex is unique.

```math
 f(e)=\sum_{t\le e} c_t,\qquad
 c_t=\sum_{\substack{u\in\{0,1\}^m\\[0pt]u\le t}} f(t-u),
 \qquad |e|,|t|\le h .
 \qquad (2)
```

The order is coordinatewise. The inverse follows by telescoping once in each coordinate in characteristic two. In particular $`c_0=1`$. Every $`c_t`$ with some $`t_i\gt k`$ vanishes. Let $`b=\max_{c_t\ne0}|t|`$. Then

```math
 b\ge \min\{m,h-k+1\}.
 \qquad (3)
```

Indeed suppose $`b\le h-k`$. Fix all coordinates except $i$ to some vector $v$. If $`|v|\le h-k`$, summing $`c_{(v,j)}`$ over $`0\le j\le k`$ gives the differences in the other coordinates of $`f(v,k)`$, hence zero by vanishing. The notation inserts $j$ in coordinate $i$. If $`|v|\gt h-k`$ every coefficient on this line is already zero, setting out-of-simplex coefficients to zero. Thus

```math
 P(z)=\sum_{t\in[0,k]^m} c_t z^t
```

vanishes upon setting **any** $`z_i=1`$. It is divisible by each $`1+z_i`$ and hence by their product, since these are distinct prime polynomials. Its constant term is one. This forces $`b=\deg P\ge m`$. For $`h\ge m+k-1`$ the bound $m$ is attained by $`f(e)=[e=0]`$.

This prices even sums of different coordinate cap cutoffs selected to fit the budget. After collecting terms, the thresholds $`\prod_i[e_i\ge t_i]`$ are forced by (2). For example a product of local cutoffs $`[e_i\lt b_i]`$, with positive caps, expands by writing each as $`1+[e_i\ge b_i]`$. A sum of such products with each total cap at most $B$ has threshold degree at most $B$. This also applies to a decision tree on comparisons of the excesses, charging each path the sum of the **largest** queried threshold per coordinate. Expand each accepting leaf, intersecting lower bounds in one coordinate by taking their maximum. This formal argument makes no claim about the number of actual evaluation points, or about procedures branching on the observed values of an unknown polynomial.

## An interpolation basis paid for by settings

In one seam consider the functional $`E_w`$ that sums over all Boolean settings with exactly $w$ ones. Its moment at excess $e$, for $`s=e+1`$, is

```math
 b_w(e)=\binom{Q-s}{w-s}\pmod 2,
 \qquad b_{Q-j}(e)=\binom{Q-s}{j}\pmod 2,
 \qquad (4)
```

with invalid choices counted as zero. List the settings by weight, using all settings of a weight together, in the following order.

```math
 w_0=Q,\qquad w_{2j-1}=j,\qquad w_{2j}=Q-j\quad(j\ge1).
 \qquad (5)
```

For every $`0\le t\le h`$, the first $`t+1`$ columns $`b_{w_i}`$ restricted to $`0\le e\le t`$ are invertible over the binary field. In fact put $`u=\lceil t/2\rceil`$ and $`v=\lfloor t/2\rfloor`$. The $u$ small weights span the functions supported on $`1\le s\le u`$, by triangularity and the unit diagonal. On the remaining $`v+1`$ rows, the other columns give $`\binom nj`$ for $`0\le j\le v`$ at consecutive nonnegative integers $`n=Q-s`$. Order those rows by increasing $n$. Taking the successive forward differences at the first row is a unit triangular change of rows. Pascal's identity gives $`\Delta^i\binom nj=\binom n{j-i}`$, again unit triangular. This argument requires no division in the field.

Consequently we can combine the first $`t+1`$ weight classes into a functional $`D_t`$ whose moment $`d_t(e)`$ is zero for $`e\lt t`$ and one at $`e=t`$. In particular take $`D_0=E_Q`$. Every setting in $`D_t`$ has $`\min(w,Q-w)\le\lceil t/2\rceil`$. Choose the unique coefficients $`a_t`$ on the full prefix by triangular elimination so that

```math
 [e\lt k]=\sum_{t=0}^h a_t d_t(e),\qquad 0\le e\le h .
 \qquad (6)
```

Since $`d_0(e)=1`$, we have $`a_0=1`$ and $`a_t=0`$ for $`0\lt t\lt k`$. The use of both small sets and nearly full sets is the key to the factor of two.

## Truncate by total excess

Take the sum of tensor products of evaluations

```math
 \Lambda=\sum_{|t|\le h}\bigotimes_{i=1}^m a_{t_i}D_{t_i}.
 \qquad (7)
```

On any prescribed profile, terms outside the simplex would vanish since some $`t_i\gt e_i`$. Thus the moment is $`\prod_i[e_i\lt k]`$ there. This is the mixed-difference principle behind sparse grid interpolation. Here the rule is exact on the finite lower set. It is fixed before any values are seen.

Any surviving index has at most $`\lfloor h/k\rfloor`$ positive coordinates. Every joint setting used in (7) differs from some vector of blockwise constants in at most

```math
 \sum_i\lceil t_i/2\rceil\le
 B=\left\lfloor\frac{h+\lfloor h/k\rfloor}{2}\right\rfloor
 \qquad (8)
```

bit positions. Counting all such settings, even those cancelled, gives

```math
 T\le 2^m\sum_{j=0}^{B}\binom{mQ}j\le Q^{B+o(1)}.
 \qquad (9)
```

The last loss in the exponent is $`O((m+B\log(2m))/\log Q)`$. Taking $`h=\lfloor Cm\rfloor`$, $`1\lt C\lt2`$, $`k\to\infty`$ gives $`T\le Q^{(1-\delta)m}`$ for every fixed $`0\lt\delta\lt1-C/2`$ eventually. In particular when $`k=o(m)`$ equation (3) forces threshold degree at least $m$ for the **same** multiplier. A lower bound on that degree cannot exclude the support in (9).

One can generate the rule directly. Use Pascal addition for (4) and binary elimination on the $`(h+1)`$-square matrix. There are at most $`\binom{h+m}m`$ simplex indices. For each index expand the local weight sets in the tensor product, at most $`(h+1)^m`$ choices, then enumerate positions within each weight. Repeated settings are combined by XOR. This costs at most $`Q^{B+o(1)}`$ point records before cancellations at this scale, with polynomial overhead per record if writing the full $`mQ`$ bits. The estimate concerns support. The functional is not asserted to have polynomially many gates in $Q$.

[orbits.py](orbits.py) checks prefix elimination, threshold coefficients, actual support after cancellations and finite moments by complete subset sums. For $`Q=128`$, $`m=8`$, $`h=10`$, $`k=3`$ it finds 2,573 surviving weight vectors with 102,248,291,943,937 settings in all, compared with $`128^8=72{,}057{,}594{,}037{,}927{,}936`$ singleton settings. The threshold degree here is at least eight.
