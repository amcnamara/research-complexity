# A distribution that evades the same addition

A high spread of the row distribution matters in [the obstruction](protection.md). Here the same large addition loses **all** variation on every test confined to a smaller, preselected block. The argument applies more generally to sums of arbitrary polytopes each having direction span inside the span of two [library masks](masks.md). No bound on the edge count per polytope is needed for existence.

## A quantitative limit

Reserve $k$ labels $Y$ for deletion and fix $s$ other labels $S$, with $s+k\le n$. Put

```math
J_0=(2(s+k)+1)^{4r},\qquad T=2J_0^2+1,\qquad s(T-1)\lt 2^k .\qquad (6)
```

There is one integral normal exposing a face of $`C_n`$ projecting onto **all** of $`C_{n-k}`$ by deleting $Y$, while the same maximizing face of the addition projects to a point on the singles and pairs of $S$. In particular for $h=1$ all $`2^s-1`$ nonempty rows inside $S$ have zero defect at **every** point of the resulting addition. For fixed $r$ and large $k$, $`s=\lfloor 2^{k/(16r+2)}\rfloor`$ suffices if the labels fit, since $`s(T-1)=O_r(s^{8r+1})=O_r(2^{k/2})`$. With $k$ a positive constant times $`\log_2 n`$, and $r$ sufficiently large but fixed, this is a polynomial-sized label block. The test distributions it supports can have superpolynomial support. No assertion is made for an unrelated term added to these polytopes.

### Finding weights that see every relevant two-dimensional discrepancy

Use symmetric matrices with singles on the diagonal and pairs duplicated off diagonal. Restrict a mask to $`S\cup Y`$. It is still a mask, possibly zero, so there are at most $`J_0`$ possibilities. Write $`c=(1,2,\ldots,2^{k-1})`$ and $`z=(g,-c)`$ with $g$ an $s$-vector. We claim there is one $`g\in\{0,\ldots,T-1\}^s`$ so that for every two restricted masks $U,V$ and all their real linear combinations $W$,

```math
Wz=0\quad\Longrightarrow\quad W_{SS}=0 .\qquad (7)
```

For each pair exclude the zero set of at most one nonzero polynomial in $g$ of degree at most two.

* If the two $SS$ blocks are independent as matrices, $`U_{SS}g,V_{SS}g`$ are independent at some real $g$. Indeed a nonzero symmetric mask block with zero diagonal has rank at least two by a two-position minor. If the two images are always dependent, choose two inputs with independent first images. The second images must have the same multiplier by considering the sum of the inputs. Pairing any other nonzero first image with an independent one gives that same multiplier. A vector in the first kernel has second image lying in both independent lines, hence zero. This would make the matrices proportional. A two-row minor of $Uz,Vz$ thus has nonzero homogeneous quadratic part. Exclude its zeros.
* If the blocks span one dimension, change basis inside the pair so $`U_{SS}\ne0`$ and $`V_{SS}=0`$, allowing $V=0$. If $`V_{YS}\ne0`$, select one nonzero row of $`U_{SS}`$ and one of $`V_{YS}`$. The corresponding minor of $Uz,Vz$ has leading term the product of those two nonzero linear forms. If $`V_{YS}=0`$, symmetry gives zero $S$ rows throughout $V$. Exclude the zeros of just one $S$ entry of $Uz$ with nonzero linear part. Outside that set any annihilating combination has zero $U$ coefficient.
* Two zero blocks require no exclusions.

A nonzero polynomial of degree at most two vanishes on at most $`2T^{s-1}`$ grid points. For completeness, expand in the last variable. If the highest power is $j$, the exceptional base tuples where its leading coefficient vanishes account for at most $`(2-j)T^{s-1}`$ points by induction on the number of variables. Every remaining fiber has at most $j$ roots. The univariate assertion starts the induction. Since $`T\gt2J_0^2`$, the union misses some point. This proves (7). We have counted pairs of masks, not the number of directions in their planes.

### One exposing normal and every tie

Extend $z$ by zeros off the block. On a generator $`xx^\top`$ the integer $`d=z^\top x`$ is zero for exactly one completion on $Y$ of each retained word by (6). Use the full score

```math
X\longmapsto -Lz^\top Xz+a^\top Xz ,
```

where $a$ is supported on $`S\cup Y`$ and $`L\gt\|a\|_1`$. The value on a binary generator is $`-Ld^2+(a^\top x)d`$, strictly negative for every nonzero discrepancy. Thus all and only the correct completions win. In particular subsequent tests on any subset of the remaining labels are still legal.

For each installed factor consider each difference of two of its vertices having nonzero $SS$ block. Restrict that difference to $`S\cup Y`$ to get $W$. By (7), $Wz$ is nonzero. For fixed $L$ the unwanted tie cuts out a proper affine hyperplane in $a$. If there are at most $F$ such comparisons, choose $L=1+(s+k)F$ and take $`a\in\{0,\ldots,F\}^{s+k}`$ outside the union. Each hyperplane excludes at most $`(F+1)^{s+k-1}`$ points by varying one nonzero coefficient. If there are no comparisons take $a=0$. Ties inside a factor may still occur, but all tied winners agree on the entire $SS$ block. The same holds for the sum, proving the assertion. For an actual decomposition of the resulting addition, projecting a Minkowski sum to a point forces every nonempty factor to project to a point as well.

In [the polygon construction](protection.md#costs-and-line-budget) we may use $`F=J^2(2N+1)^2`$ without enumerating the comparisons. Each score entry has $`O(k+\log T+\log(2+(s+k)F))`$ bits by expansion, including addition of the two ordered contributions to each pair. The score uses at most $`O((s+k)^2)`$ nonzeros plus indices. These are existence and encoding bounds only. For a positive-lift consequence, if this class of polytopes supplies the **entire** addition, the final projection onto $S$ alone leaves a translate of $`C_s`$. Thus the positive lift costs at least $`(3/2)^s`$ inequalities by [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). This consequence is narrower than a general lift obstruction. The earlier [direction-space deletion](../deep-summand/shifts.md#removing-sums-of-low-dimensional-terms-in-one-step) handles sums of few low-dimensional terms by sacrificing more labels. Here the point is to measure the remaining row distributions while losing only $k$ labels.

## Test and attribution

The [supervisor's squared register](../../reports/2026-12-29-192116-depth.md) at 720ed8d2bb853df6ec8e6e18545bbf2205740073 supplies the exposing face. The change of penalty exploits ties as in [the earlier moment example](../deep-summand/register.md#every-squared-binary-sum-with-one-short-lift). The new comparison uses the restricted two-mask pencils and the full family of linear multiples of the discrepancy, so the grid count is independent of both polygon depth and the ambient label count.

Run `python3 -B sparsetest.py`. For $r=1$, two retained positions, seven deleted positions and $g=(21,43)$, it checks 2052 masks up to sign including 197 with nonzero retained block. Grouping nonzero $Uz$ by direction and comparing the correspondingly normalized retained blocks checks (7) for all pairs at once. These small data work below the sufficient grid bound. For two deleted positions and $g=(1,2)$ the test detects a collision. The general minor and grid arguments are human proofs.
