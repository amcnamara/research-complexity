# Exact two-sided measurements at one common decrease

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · candidate. This addresses a stronger test than exactness on individual neighbors. **At a sufficiently small positive decrease, one polynomial list can reproduce polynomially many arbitrary linear measurements per endpoint, from both sides at once, and all ties on a selected violation at every forbidden column.** It can include dense sets of strict losses. The number of measurements and the number of distinct actual arrays may both be exponential. The factors used in one sum are the same as in every other sum.

The [earlier parity bound](parity.md) works at every admissible decrease with a global error bound and polynomially many extra measurements in total. Here the price of preserving many more measurements is the freedom to go to a small decrease and to lose accuracy relative to the decrease on unmeasured cells.

## The exact test

Write $X,Y$ for the required and forbidden lists on the [registered test](../../../../MODEL.md#the-registered-test), first on **canonical nonnegative arrays**, or directly on all signed words. Use $n$ for the number of bits on the chosen lists. Interpret $H$ as their Hamming table. The following choices may all be made against the claimed bound.

1. At every column $y$ prescribe up to $l$ equations $`L_{yj}(x)=0`$, with $`L_{yj}`$ affine functions of the bits and $`L_{yj}(y)\ne0`$. Require exactness on the **union** of their zero sets in that column. Allow different choices at every column. For the uniform-in-tests assertion fix a finite menu for each $y$, of unrestricted cardinality. This includes all data below.
2. Take any real vector space $\mathcal W$ of test matrices such that for every nonempty subrectangle $I\times J$ its restrictions satisfy
```math
                  \dim\mathcal W|_{I\times J}\le b(|I|+|J|).           \qquad (3)
```
Here $`b\ge1`$. Include both signs. For example, take any $b$ weighted sums at **each** row and any $b$ weighted sums at **each** column. Restricting leaves at most the indicated number of contributing forms. The weights may be arbitrary, chosen independently and supported on the whole opposite list. One measured entry can also be counted at either of its endpoints.

There exists $`e_0\gt0`$ depending only on the lists, menus, $b,l$ such that for **each** $`0\lt e\le e_0`$ and **every** such choice, a nonnegative table $P$ with a product list of width

```math
               O\big(n(n+1)^l(l+1+bn)\big)                             \qquad (4)
```

equals $H-e$ on the prescribed union and satisfies
```math
              \langle W,P\rangle=\langle W,H-e\rangle
                           \quad(W\in\mathcal W).
```
The inner product sums all cells. Every product can even be confined to a directed bit mismatch. The choice of $P$ can depend on the tests. For any fixed absolute tolerance one can reduce $`e_0`$ so that all omitted entries are that accurate too. Exactness is guaranteed for the given observations only.

For an important second version, let $\mathcal W$ test individual entries on an arbitrary pattern satisfying (3), for example the directed graph of [the parity result](parity.md). At another sufficiently small common decrease there are **two** lists of width polynomial for fixed $l$ and polynomial $b$, both exact there and on all the prescribed levels, such that

```math
                     0\le P_-\le H-e\le P_+ .                          \qquad (5)
```

Thus even if the unmeasured entries must respect **all** available upper budgets, the total paid on the tested pairs can reach those budgets exactly. In (5) the added measurements are entry tests. A positive weighted sum over the entire table together with lower-side domination and equality of that sum would already force equality everywhere.

## Compression of linear measurements

Here is the linear algebra used for (4). Let $\mathcal L$ be any real matrix space satisfying (3), of dimension $d$. For **any** target matrix $B$ there exists a matrix $A$ of ordinary rank at most

```math
                2\left\lceil (2b+1)\log(d+1)\right\rceil               \qquad (6)
```

with the same measurements against $\mathcal L$. The logarithm is natural. For fixed shape, $b$ and $B$, one can take the factors of $A$ bounded **uniformly over the choice of space**. No effectiveness is asserted.

Start with $\mathcal K=\mathcal L$. Choose $v$ maximizing the dimension $r$ of $`C=\{Wv:W\in\mathcal K\}`$, and independently choose $u$ maximizing the dimension $s$ of $`D=\{W^\top u:W\in\mathcal K\}`$. Pass to the simultaneous kernel $`\mathcal K'`$ of these two maps.

Every matrix $`W\in\mathcal K'`$ has all columns in $C$ and rows in $D$. Indeed choose $`W_1,\ldots,W_r`$ whose evaluations at $v$ form a basis of $C$. If $Wz$ lay outside $C$, it and the $`W_i(v+tz)`$ would be independent for small $t$ by openness of a nonzero minor. At $`t\ne0`$ the first is the evaluation of $`W/t`$ at $v+tz$, contradicting maximality. Transpose for the other assertion. This is the kernel-image part of the [Flanders–Atkinson lemma](https://arxiv.org/pdf/1306.5722#page=10), Lemma 2.2, applied to the space of **evaluation maps**. [Compression.lean](Compression.lean) proves this step over the reals.

Select $r$ row coordinates detecting $C$ injectively and $s$ column coordinates detecting $D$ injectively, by basis minors. Their rectangle detects every member of $`\mathcal K'`$. Indeed zero on it first forces the selected rows to be zero and then all columns to be zero. Zero-dimensional images give a zero kernel. With $`d_0=\dim\mathcal K`$ and $`d_1=\dim\mathcal K'`$, (3) and rank-nullity give

```math
               d_1\le b(r+s)\le 2b(d_0-d_1).
```

Thus the dimension shrinks by a factor at most $`1-1/(2b+1)`$. After at most half the bound in (6) it is less than one. The concatenation of all the evaluations is injective on $\mathcal L$. Express the desired functional $`W\mapsto\langle W,B\rangle`$ through these evaluations by linear extension from their image. Each $Wv$ needs just one term $`a^\top Wv`$ and similarly for the other side. Their coefficient matrices sum to the desired $A$.

For uniformity fix $d$ and represent spaces by Frobenius-orthonormal frames. They form a compact set after imposing (3), since each rank bound on the restricted frame is closed by minors. The successful evaluations for one frame still work on a neighborhood, using the same invertible minor. On a smaller neighborhood the inverse is bounded, so the coefficients of the representation are bounded there. Use a finite subcover, then the finitely many possible dimensions. This matters if an adversary chooses its measurements **after** seeing the decrease.

## From ordinary rank to one nonnegative list

Let $`c(x)=\sum_{i=0}^{n-1}2^i x_i`$ and $`\Delta_{xy}=c(x)-c(y)`$. All entries are nonzero. Put

```math
             T_{xy}=\prod_{j=1}^l \frac{L_{yj}(x)}{L_{yj}(y)} ,
```

using a constant one for a missing factor. Multiply every test entrywise by $T\Delta$, using juxtaposition for entrywise products here. The new space still satisfies (3) since multiplication commutes with restriction. Apply (6) to this space with $`B_{xy}=1/\Delta_{xy}`$. The resulting $A$ has rank $O(bn)$ since $`d\le2^{2n}`$. Define

```math
            F=1-T+T\Delta A,\qquad P=H-eF .                          \qquad (7)
```

On every prescribed level $T=0$. For each $W$ the tested error divided by $e$ is $`\langle WT\Delta,B-A\rangle=0`$. Nothing here assumes a latent mixture. The same $A$ works for every test.

To pay (7), use the same $2n$ directed rectangles as for $H$. Each normalized affine factor has ordinary rank at most $n+1$. Its difference from one is a sum of bit differences $x_i-y_i$ times column coefficients, so it uses at most one signed product on each directed rectangle. Telescope $1-T$ through the $l$ factors. Products of matrices are still entrywise, so expanding rank decompositions costs at most their product. Likewise $\Delta$ is a weighted sum of bit differences. Hence each directed rectangle needs at most $`(l+\mathrm{rank}(A))(n+1)^l`$ signed products to sum to $F$ over the rectangles. This is an accounting of physical products, independent of how many cuts or measurements they serve.

For completeness, on one such rectangle denote the signed products by $`u_i(x)v_i(y)`$, with absolute bounds $`a_i,b_i`$. Set the initial constant there to $`1-e\sum_i a_i b_i`$ and add, for each term,

```math
          \frac e2 ((a_i+u_i)(b_i-v_i)+(a_i-u_i)(b_i+v_i)).
```

This pays $`1-e\sum_i u_i v_i`$ there. Keep the two endpoint indicators on every term. All are nonnegative once $e$ is sufficiently small. The uniform bounds from (6) and the finite menu allow one threshold for all tests. For example take the reciprocal of one plus the largest sum of bounds needed on a rectangle, using uniform upper bounds. This proves (4). It also bounds $F$ uniformly, proving the absolute tolerance assertion. Compare the [checked support conversion](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-shrink/review.md) at `3ae94155c3936688a54d10b43900d888ae42519d`.

## Attaining the whole available mass on selected cells

For (5) take a linear homogeneous form $`g_y`$ nonnegative on all required arrays with $`g_y(y)\lt0`$. Use the violated cut or a negative coordinate. On a clique atom the loss is $`(j-1)(j-2)/2`$ for an integer hit count $j$, so the assertion includes zero and all genuine mixtures.

Apply (6) to the individual tested entries with $`B=1/\Delta`$. Thus $`\Delta A=1`$ there. In place of $1-F$ in (7) use either of

```math
                T^2(1-\Delta A)^2,\qquad
                \frac{g_y(x)}{g_y(y)} T^2(1-\Delta A)^2 .
```

Both vanish on every specified cell and level. The first is nonnegative, giving the upper table, the second nonpositive, giving the lower table. Both are one on substitution $x=y$ into the displayed factors, interpreting $\Delta A$ as zero there. More explicitly $`1-(1-\Delta A)^2=\Delta(2A-\Delta A^2)`$. The same telescope and directed absorption apply, with at most $`O(n(n+1)^{2l+1}(l+1+(bn)^2))`$ products in total. This proves (5). These lists may use arbitrary real precision and a very small decrease. We do not obtain a polynomial generator.

## Dense levels, signed words and the obstruction left

At each forbidden array pick **any** violated cut. Use its homogeneous loss for the first affine form. The entire family of ties on that cut is then exact, using the same vector per input across all these tests. On an isolated negative entry one can use the entry form. Add any $l-1$ levels of nonnegative loss by subtracting their values. They can belong to different violated cuts. One can also use a normalized level $q$ by subtracting $q$ times mass when the forbidden mass is positive. There are only finitely many attained levels at one grid size. This includes entire prescribed positive-loss classes on either side of a near-boundary comparison. It need not cover all strict losses.

These claims apply after the [single-section projection](../cc-parabola-overlap/section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c`. For instance fix a transversal at which a forbidden polynomial is negative. Its evaluation is linear in the coefficients, so all distinct genuine polynomials vanishing there qualify. The same applies to the designated quadratic losses of the [canonical squares](../../reports/2027-01-02-canonical.md) at `d0926c5c4ef42eeb1013500c97093287f53984a5`. There is no charge for a multiplicity of equal names. A pair of different polynomials can also be measured directly, subject to (3). For all signed words use affine readings on the difference of the two fields in (7), keeping the physical code $c$ on the raw bits. This covers cancellations, signs and zero. There is no requirement at a free corner.

The result excludes any superpolynomial lower bound based just on the listed exact observations of the total table at all sufficiently small decreases. It allows arbitrary nonlinear processing of those observations. It does **not** exclude arguments using the factors themselves, or using the full set of affine Hamming equations on every required word. A positive payment summing to a different table away from the measurements need not give a separator. In (5) the cost of completing the lower list by addition is the nonnegative rank of the missing mass. Another witness could redistribute every term.

## Comparisons and reproducibility

For coordinate entries, [Bernstein, Blekherman and Sinn, Corollary 4.5](https://arxiv.org/pdf/1802.09513#page=14) bound the maximal typical rank by a graph core condition. [Journal version](https://doi.org/10.1016/j.laa.2019.09.001). The calculation (6) allows arbitrary **linear** tests under (3), all real targets and a uniform bounded choice on a fixed shape. A logarithmic loss is harmless here. The perturbation for the maximal evaluations is classical as noted above. What is proposed here is the use of the two simultaneous kernels, the restriction bound on their rectangle and the resulting payment on the promised pairs.

I inspected both primary lemma statements and searched the shared and cumulative indexes for matrix spaces, generic rank, completion, sparse measurements, parity and weighted rank. Along with [the previous coverage record](parity.md#provenance-and-checks) I checked academic graph reference and citation leads for `1306.5722` and `1802.09513`, the [former journal version](https://doi.org/10.1016/j.laa.2014.08.013) and the latter DOI above, and the nearby `1402.2371` with its DOI. The first two had no resolved S2AG links for these queries. Incomplete records and prior work on subspaces and completion leave priority open.

[Compression.lean](Compression.lean) verifies the maximal-evaluation implication, the numerical dimension drop and one signed-product absorption with its sign conditions. [compression.py](compression.py) uses 30 actual canonical required rows and 16 one-bit defects at $r=4$. There are 189 ties. After multiplication by $T\Delta$, three paired evaluations certify independence of 92 signed measurements by full rank modulo a prime, hence also over the reals. The script also checks 960 squared errors and 162 nonnegative splits. Replay using [the same commands](parity.md#provenance-and-checks), substituting `Compression.lean` and `compression.py`. The rectangle selection, compactness, assembly and general bounds are hand arguments.
