# A residue gap after fixing finitely many routing restrictions

**Adverse test for a proof by optimizing one coordinate at a time.** In the [exact model](../sb-array/square.md#costs-and-the-box-formulation) keep $t=2$ and any $b\ge1$. For each such $b$ we give a fixed $p$ and a fixed list of restrictions on the supplier. For each of finitely many designated second indices $y$, only labels in a specified set $T_y$ may be used on pairs $(x,y)$. The restriction leaves all first indices unrestricted and the supplier can still use both indices. All multiplicities, projections and choices on the remaining pairs are free. Write $K_T,Q_T$ for the two minima under these conditions.

For every sufficiently large $h$ in an explicit arithmetic progression we have

```math
K_T=\lceil \lambda h\rceil,\qquad Q_T=b K_T+1.
```

The coefficient $\lambda$ is the best normalized width in the corresponding continuous incidence problem. **Even exact rounding of that optimum can require bounded exceptional columns.** This conclusion holds for every partition obeying the indicated routing restrictions at width $K_T$. It does not give a gap in the ticket's unrestricted problem. In fact, dropping the restrictions here gives $Q=bK$ at all sizes by [the square argument](../sb-array/square.md). The distinction is already visible at $b=1,p=5$. In that case $h=19d+7$, $K_T=16d+6$ for $d\ge26$, whereas four balanced product boxes have width at most $\lceil h/2\rceil$.

## Which omissions can occur?

Set

```math
q=2^b,\quad m=q+2=2z,\quad L=m-1,\quad
D=m^2+L,\quad \lambda=m^2/D.
```

Use the least $p$ such that $M=2^p\ge m^2+\binom m2$. Take disjoint label groups $G_1,\ldots,G_m$ of size $m$, with one distinguished label $v_i$ in each. The remaining labels form $C$. Tag each label in $C$ by an unordered pair of distinct indices in $[m]$, using all pairs and repeating tags as needed.

For one first index $x$, its omission set consists of labels never used at that $x$. We will allow exactly the subsets of the following sets as far as the restrictions on $y$ are concerned.

1. The set $C$.
2. A regular set $`G_i\setminus\{v\}`$ for any $v\in G_i$.
3. The exceptional set $H_i$ consisting of $v_i$ and all labels in $C$ whose tag avoids $i$.

For each $G_i$ and each pair of labels contained in none of the listed sets, designate one separate $y$ and take that group or pair as $T_y$. Denote their number by $A$. These tests are fixed independently of $h$. A feasible omission must avoid containing any test set. Conversely an omission avoiding all tests belongs to the list or its downward closure. It cannot involve two groups, cannot contain a full group, and can mix $C$ and $G_i$ only by using $v_i$ and tags avoiding $i$. Hence any choices of listed sets give valid first sides against all these tests. For other second indices one can repeat any test. Choose a label in the test outside the omission to obtain a legal supplier map.

## The width calculation forces one of each exception

Fix $d\ge1$ and put

```math
a=md+1,\qquad r=Ld+1,\qquad g=ma,\qquad
h=g+r+2=Dd+m+3,\qquad k=g+2.
```

Suppose all first sides have size at most $k$, so each label must be omitted at least $r$ times. Enlarge each omission to a listed set. This only increases incidence counts and still avoids the tests. Let $c$ count copies of $C$, $y_i$ regular sets from $G_i$ and $n_i$ copies of $H_i$. Put $N=\sum_i n_i$. Counting group incidences and then the incidences of one label per pair of a perfect matching of $[m]$ gives

```math
L y_i+n_i\ge mr=L a+1,\qquad
z(c+N)\ge zr+N. \qquad (1)
```

Indeed the label tagged by $i,j$ is omitted $c+N-n_i-n_j$ times. Because $2\le z\lt L$, integrality gives

```math
z y_i+n_i\ge za+1
```

with equality only for $y_i=a,n_i=1$. For $y_i\gt a$ the increase by $z$ already exceeds one. For $y_i\lt a$, replacing each missing regular set costs at least $L$ additional exceptions in (1). Summing yields

```math
zh=z(c+N)+z\sum_i y_i\ge zr+\sum_i (z y_i+n_i)
\ge zr+m(za+1)=zh .
```

Thus all equalities hold, $n_i=1$ for all $i$, $y_i=a$ and $c=r-m+2$. Every pair label is omitted exactly $r$ times. The group incidence totals are also tight, so every group label is omitted exactly $r$ times. In particular enlarging the original omissions could not have added even one label. The derivation therefore applies to the actual projections of the supplier cells. It excludes every width below $k$.

For the fractional comparison, use (1) at arbitrary $h,r$ with $mr$ on the right of the first inequality. With nonnegative real multiplicities it gives

```math
h\ge r+\frac{m^2r}{L}+\left(\frac1z-\frac1L\right)N.
```

Equality at $r/h=L/D$ requires $N=0$. Use $r$ copies of $C$ and $r/L$ copies of each regular set. The second sides can use equal mass on two disjoint admissible pairs from separate groups, giving load at most $1/2\lt\lambda$. The designated tests themselves have zero limiting mass but remain constraints on permissible first types. Thus the continuous optimum **with that list of allowed first omissions** is $\lambda$. On the displayed progression $kD-m^2 h=m-2$ so $k=\lceil\lambda h\rceil$.

## Existence and the lower bound on bits

Realize the counts with $c=r-m+2$ copies of $C$, one copy of each $H_i$, and $d$ copies of every regular set plus one extra $`G_i\setminus\{v_i\}`$ in each group. For undesignated second indices alternate two disjoint tests, say a pair across groups one and two and a pair across groups three and four. The second sides have size at most $w=\lceil(h+A)/2\rceil$. Take $d$ large enough that $h\ge A$ and $p+bw\le bk$. This holds eventually since $\lambda\gt1/2$. For a second-coordinate request the observer can include the label and a padded list of that side's entries. This proves feasibility at width $k$ and pays for the second report.

A label tagged $i,j$ must see exactly the $g$ regular first indices together with the two exceptional indices $i,j$. All pairs occur. At $bk$ bits the decoder gives at most $q^{g+2}$ words on this coordinate. Each regular word must occur with at least $q^2$ different rows, by varying the values on a single pair. Thus it occurs with exactly $q^2$ rows, on which every pair must take each ordered value once. This is impossible for $m=q+2$ columns. Fix one row. Each column agrees with it in $q-1$ other rows, and these sets are disjoint. Hence $1+m(q-1)\le q^2$, a contradiction. This is the index-one [Plackett–Burman bound as stated by Stinson, v1, Theorem 2.1](https://arxiv.org/pdf/1812.05145v1#page=3). A layout of larger width costs at least $b(k+1)$, so $Q_T\ge bk+1$ even with a fresh optimization of the partition.

## A matching report with one extra bit

Use a word of $b$ bits as a vector in $V=\mathbb F_2^b$. One common report consists of $g$ independent words $W$ for the regular indices and a seed $(X,Y)$ with $X\in\mathbb F_{2q}$ and $Y\in V$, **chosen deterministically by the observer** to fit the requested side. This is $bg+2b+1=bk+1$ bits. Below, sums of words are componentwise. All coordinates and maps are public.

Choose $m$ distinct slopes $s_i$ in $\mathbb F_{2q}$ and a surjective binary linear projection $\pi$ to $V$. The words

```math
Z_i=Y+\pi(s_i X)
```

can match any prescribed pair. First set their sum using the nonzero difference of slopes and then set one with $Y$. Arbitrary shifts of the $Z_i$ depending only on $W$ preserve this property at fixed $W$.

In each group use the $d$ complete layers of $m$ regular symbols, ignoring the extra symbol. From each layer of $m$ words output $L$ sums, adding the last word to each of the first $L$. Any $L$ of the $m$ input words can vary these sums freely with the other input fixed. Concatenate to give $Ld=c+m-3$ words for group $i$. Use its first $c$ words as contributions to the $c$ indices omitting $C$. For the remaining $m-3$ words pick two positions other than $i$ to leave untouched, and use one word at each of the other positions except $i$ as contributions to shifts on the $Z$ list. Add contributions across all groups, using zero in untouched positions. The decoder outputs $W$ on regular indices, the sum of the first contributions on the $c$ indices, and $Z$ plus the summed shifts on exceptional indices.

* At a pair label set $W$ first and fit the prescribed pair by the seed.
* At a label in $G_i$, every complete layer in group $i$ has $L$ hidden words. Set all visible regular words and fix any other free regular words outside these hidden positions. Use the seed to fit the two exceptional positions untouched by group $i$, taking account of the fixed shifts from other groups. Now the free group contributions can match all $c$ values and the remaining $m-3$ visible exceptional positions simultaneously. Position $i$ is absent.

The reader need never identify the label. The two coordinate decoders use shared report numbers with padding. The bound concerns **bits**, with no assertion about the minimum row count between $q^k+1$ and $2q^k$.

## Checks and scope

[Remainder.lean](Remainder.lean) verifies the integral inequality `Remainder.one_group` and the implication `Remainder.forced` from (1) and the total budget to $n_i=1$ for every group. Both use `propext`, `Classical.choice` and `Quot.sound`. Use [the pinned command](eight.md#replay-and-scope). The reduction to (1), equality of the original projections and the array arguments remain hand proofs.

Run `python3 -B restriction.py`. The [replay](restriction.py) tests 61297 bounded count vectors, all $n_i$ through ten at $m=4$ and through five at $m=6$. It checks the test sets against each listed omission, the incidence totals, all pair and shift ranks and the padding inequality at the first sizes meeting the given sufficient budget.

| $b$ | $p$ | $A$ | $h$ | $k$ | $Q_T$ |
|---|---|---|---|---|---|
| 1 | 5 | 324 | 501 | 422 | 423 |
| 2 | 6 | 1442 | 1936 | 1700 | 3401 |
| 3 | 8 | 18862 | 22685 | 20812 | 62437 |

The obstruction survives optimization over all multiplicities under the routing conditions. A proof of eventual equality for every fixed family of permissible incidence types would therefore be false. A proof for arbitrary layouts can still change those types. This example forces them by extra conditions on finitely many indices, so it cannot settle the unrestricted question.
