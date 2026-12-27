# Below $38/81$ a binding axis needs at least 28 types

**Candidate theorem.** For the unrestricted four-coordinate model with 32 labels let $\lambda$ be the optimal normalized maximum side size. If $\lambda\lt38/81$, every binding coordinate of every optimal profile, after equalizing the loads, needs at least 28 positive types. No group of six tight labels can then agree throughout its optimal face. In particular $Q=K$ for all sufficiently large $h$ with binary entries in this range.

This extends [the support test](../sb-exchange/prices.md#a-small-support-costs-more) at `68eac39344992fa698214bdafd932ac4de642957`. The proof counts types in a *continuous* cover. It does not assume a bound on the denominators or discard integer residue classes.

## Normalization

A type records the labels containing an index on one axis. A profile permits a nonempty family of types in each axis, subject to nonempty intersection on every choice of one per axis. Use [the parent padding and vertex argument](../sb-exchange/prices.md#counting-excess-above-the-slice-bound). Close each family upward, then split masses to put load exactly $\lambda$ on every label. In a binding axis $X$ the best local maximum is $\lambda$. A group of $c$ tight labels agreeing on all scalable types still agrees after padding at optimum, by shrinking back and using tightness. Minimizing the common load at a vertex then gives support at most $33-c$ by counting the distinct label equations and normalization.

Suppose that some such equalized axis $X$ has at most 27 positive types. Use the same other three axes throughout. By the [strict lower bound and orbit](../sb-exchange/prices.md), $15/32\lt\lambda\le15/31$. Every type has at least 15 labels and two types on different axes intersect in at least seven. These are the ordinary slice minima. Write

```math
d=15\lambda-7,\quad z=\frac{32\lambda-15}{d},\quad
N=\frac{1}{d}=32-15z,\qquad u=\frac{\lambda}{d}=15-7z .
```

Scale **every** type mass by $1/d$. Thus the total weight per axis is $N$ and the weight on each label is $u$. Our assumption gives $0\lt z\lt1/3$. Call a type of size 15 minimum and a larger type tall. For a type $T$ and a type $S$ on a different axis put

```math
a(T)=|T|-15,\qquad E(S,T)=|S\cap T|-7 .
```

Denote weights in an axis by $y_T$ when summing over it. The identities

```math
\sum_T y_T a(T)=z,\qquad
\sum_T y_T E(S,T)=1+u a(S) \qquad (1)
```

follow by counting memberships. In particular tall weight is at most $z$.

In $X$ separate the minimum types into $r$ light ones, of weight at most one, and $j$ heavy ones, of weight strictly greater than one. Let $g$ count tall types. Write $H,B$ for the total heavy and tall weights. All counts here concern positive types. Since $z\gt0$, $g\ge1$. Also $j\ge1$, since $26+z\lt N$. Every heavy type meets **every** minimum type on each of the three other axes in exactly seven labels, by (1) and integral excess. Sum the heavy contributions against one other axis. Each heavy type has average excess one in scaled units, and all contributions come from tall types. Consequently

```math
H\le (1+u)z,\qquad
r\ge N-H-B\ge32-32z+7z^2\gt22 . \qquad (2)
```

The first inequality uses $1+ua\le (1+u)a$ for $a\ge1$. Thus $23\le r\le25$. Every heavy weight is strictly below four. For $z\le1/4$ this follows from (2). Otherwise a given heavy type must have excess more than $3a$ against some tall type of another axis, since $3z\lt1$. Its excess is at most eight, hence $a=1$ or $2$. Its weight is at most $(1+ua)/(3a+1)\lt4$ since $u\lt53/4$.

**Omissions.** Give the light types one copy each, round every heavy weight up to an integer number of copies and drop tall types. Each label is absent from at least $N-u-B\ge17-9z\gt14$ copies. Each copy misses 17 labels, so the number of copies must be at least $\lceil32\cdot15/17\rceil=29$. In particular, a single heavy type requires $r\ge25$.

## A single tall type cannot supply the required excess

In each other axis, the total weight of minimum types meeting every minimum type of $X$ in exactly seven is at least

```math
N-z-r\ge 7-16z\gt1 .
```

Indeed, only the light types can have positive excess against these axes' minimum types, and each light type rules out weight at most one by (1). Take such a minimum type $Y$ in a second axis. In a third axis choose another such $Z$ with $`|Y\cap Z|=7`$, possible since at most weight one is excluded again. All these choices are made in the original simultaneous profile.

If $X$ has just one tall type $P$, write $a=a(P)$. Its weight is $z/a$, so (1) against $Y,Z$ yields

```math
|P\cap Y|=|P\cap Z|=7+a/z,\qquad
2(7+a/z)\le15+a+7 .
```

Thus $a(2/z-1)\le8$ and $a=1$. Integrality forces $1/z\ge4$. By (2), $r\ge25$, so $r=25$ and $j=g=1$. Let $S$ be the heavy type. Each label outside $S$ occurs on at most 13 light types. Indeed the deficit of light weights from one totals $\Delta=25+H+B-N$, so its number of light occurrences is at most

```math
u+\Delta\le 8+25z-7z^2\lt14
\qquad (z\le1/4).
```

A label in $S$ occurs on at most ten light types, since at least $N-u-B\gt14$ light types omit it. This gives at most $17\cdot13+15\cdot10=371$ light incidences instead of $25\cdot15=375$.

## The only remaining counts

Now $g\ge2$, so $j=1$ would contradict the omission count. This leaves exactly $r=23$, $j=g=2$. In particular (2) forces $3/10\lt z\lt1/3$.

Denote the two heavy types by $S_1,S_2$. Write their weights as $k_i+f_i$ with $k_i$ positive integral and $0\lt f_i\le1$. The omission count gives $23+k_1+k_2+2\ge29$, and (2) gives $H\lt41/9$. Therefore $k_1+k_2=4$ and $f_1+f_2\lt5/9$.

Take the multiset of 23 light types once each and $k_i$ copies of each heavy type. Each label occurs at least $u-B-f_1-f_2\gt11$ times and is absent at least $N-u-B-f_1-f_2\gt13$ times. With 27 copies the only counts are 12 and 13. Since there are 405 incidences, exactly eleven labels occur twelve times. Call this set $I$. For each of these labels the sum of $f_i$ over the heavy types containing it must be at least

```math
u-12-B\ge 3-8z=\theta .
```

In particular $f_1+f_2\ge\theta$.

## Testing a type on any remaining axis

Write $s=E(S_1,T)$ and $t=E(S_2,T)$ locally, and $a=a(T)$. For minimum $T$ both excesses vanish. Otherwise $a\ge1$, $0\le s,t\le8$ and

```math
k_1s+k_2t+f_1s+f_2t\le1+ua.
```

Assume $k_1\ge k_2$. The same row of the following table applies to **all** $T$, since it depends only on $X$. In the table $C$ is the integral part $k_1s+k_2t$, and $m$ gives the lower bound $f_1s+f_2t\ge\theta m$.

| Condition | $C$ | $m$ | Extra inequality | Consequence |
|---|---|---|---|---|
| $k_1=k_2=2$ | $2s+2t$ | $\min(s,t)$ | — | $s+t\le6a$ |
| $k_1=3$, $f_2\ge\theta$ | $3s+t$ | $t$ | — | $2s+t\le9a$ |
| $k_1=3$, $f_2\lt\theta$ | $3s+t$ | $\min(s,t)$ | $4s+t\le3+13a$ | $3s+t\le12a$ |

For the last row $I\subseteq S_1$. Counting the 27 copies on $T$ gives

```math
27\cdot7 + 3s+t \le 13(15+a)-|I\cap T|,\qquad
|I\cap T|\ge7+s-4 .
```

Combining gives the extra inequality.

Here is a short arithmetic certificate for the table. Put $x=1-3z$, so $0\lt x\lt1/10$. The bound on $C$ gives

```math
3C+m+8mx\le 3+38a+7ax .
```

By affinity, either $3C+m\lt3+38a$ or $10(3C+m)+8m\le10(3+38a)+7a$. Substituting the two possible minima into these integer inequalities implies the stated consequences. One need only check $a=1,2$ as the rest follow from $s,t\le8$. The [formal proof](Weights.lean) checks all three implications. The strict end of the interval matters, for instance at $(a,s,t)=(1,1,8)$ in the second row.

In every row there is a fixed positive $c$ with $cs+t\le3(c+1)a$ for all types in the other axis. Summing with their weights and using (1) gives $c+1\le3(c+1)z$, a contradiction. This completes the support bound.

By the [parent small-group test](../sb-residues/four.md#two-ways-to-make-the-residual-price-exact) all residual groups of size at most five admit the width-price array. The [parent lift](../sb-residues/faces.md#the-finite-comparison) combines them on the same residue in the same admissible profile. Thus the conclusion applies to the two independently optimized costs, without rounding the continuous optimum down or assuming integrality.

## Verification

[Weights.lean](Weights.lean) verifies the affine endpoint test, the three integer implications and the weighted contradiction. `FaceWeights.ends` and `FaceWeights.average` use `propext`, `Classical.choice` and `Quot.sound`. The three row lemmas use `propext` and `Quot.sound`. The geometric reduction, counting of permitted supports and decoder arguments are hand deductions. [weights.py](weights.py) checks the endpoint implications for all 1377 positive excess triples and samples the rational inequalities at 999 interior points. Run `python3 -B weights.py`. No claim at $z=1/3$ follows from this strict bound.
