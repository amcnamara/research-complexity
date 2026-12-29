# How close to unanimity can a wrong supplied vote survive?

Take the [fixed exterior, length and votes](result.md#problem). Write $`u=1`$ if an address is supplied and $`u=0`$ otherwise. All logarithms here are binary. The next test concerns whether any vote can dissent. Agreement by itself does not locate a triangle.

## A necessary deficit

Let $e$ count dissenting full triangles. With absolute vote difference $`A=|2d-1|`$, the identity $`T=A+2e`$ gives

```math
 e\ge1\quad\Longrightarrow\quad
 1-\mu=\frac{2e}{A+2e}\ge\frac{2}{A+2}\ge\frac{2}{2W+3}.
```

Only the vertical seam can contribute to $d$, so $`|d|\le W`$. This uses the net flux, which grows with length even though the number of potential faces grows with area.

Put $`K=4+2u`$. The geometry length $H$ is at least $`2\log W+5`$ since $`tS=W`$ and the radius has at least one bit. The number of inputs $i$ exceeds $`2\log W+1`$. The unary terminators and the optional address imply $`N\ge K\log W+K`$. Thus

```math
 \mu\ge1-2^{-N/K}\quad\Longrightarrow\quad e=0.
```

Indeed the permitted deficit is at most $`1/(2W)`$, strictly too small for one dissent. This holds for either box-side regime and every legal radius.

When **both** $`S=36`$ and $`R=t-1`$ are fixed as rules, the implication holds with the larger denominator $`K=6+2u`$. Here $`\ell(t-1)\ge\log t`$, so $`H\ge15+4\log W-4\log 36\gt4\log W-6`$. Since $`i\ge15`$, the index width $w$ is at least five. Using the two output indices gives $`N\gt K\log W+7+2u\ge K\log W+K`$. For the wider family $`S\le N^c`$ at maximum radius, $`H\ge4\log W-2\log S+3`$. Hence $`N\ge(6+2u)\log W-O(\log N)`$. A bound $`1-\mu\le 2^{-\lambda N}`$ with any fixed $`\lambda\gt1/(6+2u)`$ forces unanimity there for all sufficiently large $N$.

## Two gates suffice to approach these rates

For either decision $b$, let $`k\ge8`$ and $`D=2^k`$. Choose one of two rules.

* For fixed side use $`S=36`$, $`W=36(\lfloor D/36\rfloor+b)`$ and $`t=W/36`$.
* For uncapped side use $`t=2`$, $`W=72(\lfloor D/72\rfloor+b)`$ and $`S=W/2`$.

In both cases $D$ differs from $W$ by less than $S$. For $`b=0`$ we have $`W\lt D`$ and for $`b=1`$ we have $`W\gt D`$. Inside the board use the bit $`x_k`$ and the two low bits $`y_0,y_1`$. The two rows of the table give separate printed labellers, with $b$ fixed. Each row uses one gate for $F$, one for the high output, and a wire for the low output.

| $b$ | $F$ | High | Low | Active columns | Active heights modulo four |
|---|---|---|---|---|---|
| $0$ | $`y_0\oplus y_1`$ | $`\neg(\neg x_k\land F)`$ | $`y_1`$ | $`1,\ldots,D-1`$ | $`1,2`$ |
| $1$ | $`\neg y_0`$ | $`\neg(x_k\land y_1)`$ | $F$ | $`D,\ldots,2D-1`$ | $`2,3`$ |

Here active means the two labels $`b,1-b`$ are placed on consecutive heights across all active columns. Other interior vertices have label $2$. In the second row $`2W\lt3D`$, so the horizontal bit test does not repeat. Use the exterior override as usual.

Let $a$ and $`z-1`$ be the first and last active columns. Each row pair has one full triangle in the left cell column $`a-1`$ with word $`(2,b,1-b)`$, and one in the right cell column $`z-1`$ with word $`(b,2,1-b)`$. Both vote $b$. The interior of the strip uses only binary labels in that pair of rows. A fringe with just one marked row uses at most that row's label and $2$, away from the exterior inlet.

* For $`b=1`$, height one is blank. The exterior adds one positive face on the left, at cell $`(W-1,0)`$ on its lower triangle.
* For $`b=0`$, height one has label zero near the seam. The bottom left seam cell is binary. The bottom right seam cell adds one positive face on the right with word $`120`$ on its lower triangle. Other bottom cells lack both binary labels together.

That extra face is a known wrong answer on either side. It lies in the **same box** as the bottom row-pair endpoints of opposite sign in its half. For $`b=1`$ use $`W-S\le D-1\lt W`$. For $`b=0`$ use $`W\le D-1\lt W+S`$. Each occupied box contains $`S/4`$ equal-sign contributions from complete row pairs. The extra positive face in one negative box leaves its charge negative because $`S/4\ge9`$. This proves the box promises already at radius zero.

The exact counts and cost are

```math
 T=W/2+1,\qquad e=1,\qquad 1-\mu=2/T,\qquad
 N=H+i+12+6w+u(i+1).
```

For either rule at radius zero and for $`t=2`$ also at maximum radius, $`N=(4+2u)\log W+O(\log\log W)`$. For fixed side at maximum radius, $`N=(6+2u)\log W+O(\log\log W)`$. In each case with the respective coefficient $K$,

```math
 \lim_{k\to\infty}\frac{\log(1/(1-\mu))}{N}=\frac1K .
```

Hence every fixed $`\lambda\lt1/K`$ admits arbitrarily large examples with deficit at most $`2^{-\lambda N}`$ and a wrong vote. They rule out improving the leading rate for free radius, radius zero, uncapped side at maximum radius, and polynomial side at maximum radius. At the last setting, when the side may vary up to $`N^c`$, we leave the equality case of the exponent open. These examples are easy decisions. A false supplied vote leaves other ways of using the description available.

[slabs.py](slabs.py) enumerates eight complete boards for $`k=8,9`$, checks both labels and the actual charge and vote counts using [coverage.py](coverage.py), and tests the length formula by integer comparisons at 1,184 parameter settings including $`k=4096,8192`$. The eight boards have 1,592 full faces altogether. The asymptotic calculation is by hand.
