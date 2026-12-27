# Large cuts of an induced strip of the four-shear grid

**What survives truncation.** Fix $`0\lt \alpha\le1`$ and $`0\lt \theta\lt 1`$. Let $`p=k^2`$ and $`S=\{0,\ldots,R-1\}\times\mathbb Z/k\mathbb Z`$ for any $`\alpha k\le R\le k`$. All coordinates below use arithmetic modulo $`k`$. Use just the directed edges **with both ends in** $`S`$ of the maps

```math
V_j(a,c)=(a+2c+j,c),\qquad H_j(a,c)=(a,c+2a+j),\qquad j=0,1 .
```

**Claim.** Color $`S`$ arbitrarily, with at most $`\theta |S|`$ vertices of each color. For all sufficiently large $`k`$ at least $`\sigma p`$ of these edges change color, for some $`\sigma=\sigma(\alpha,\theta)\gt 0`$. Multiplicities are counted. For the tape application $`\theta=1/2`$ suffices. A lower bound proportional to the size of **every** small set is false.

At $`R=k`$ this follows for $`\theta=1/2`$ already from [CHECK order](../tape-check-order/derivation.md#a-direct-estimate-for-the-four-shears) at `6966ce399a53c9731153b4da869d6fde832e0ff5`. Discarding a fraction of the rows can lose more edges than the full-cut lower bound. We give a proof uniform over all the stated widths.

## Getting the two unit translations

Suppose there is a sequence with $`k\to\infty`$ and only $`o(p)`$ differing edges. Extend the coloring by a new blank color outside the strip. Write $`H=H_0`$, $`V=V_0`$. The horizontal translation $`(a,c)\mapsto(a,c+1)`$ changes color only $`o(p)`$ times. It follows $`H^{-1}`$ then $`H_1`$, which preserve the strip. We next show this also for the vertical unit translation, where $`V^{-1}`$ followed by $`V_1`$ could leave the strip.

Choose an integer $`m\gt 1/\alpha`$ and fix $`0\lt \tau\lt 1/m`$. Discard rows $`a`$ where for some $`1\le h\le m`$ the centered distance of $`4ha`$ to zero modulo $`k`$ is below $`\tau k`$. There are at most $`2m\tau k+O(m^2)`$ such rows. Indeed the image at each $`h`$ consists of multiples of $`\gcd(4h,k)`$ with that multiplicity. For every other row, two of the $`m+1`$ residues $`0,4a,\ldots,4ma`$ lie in the same one of $`m`$ equal intervals. Thus there is $`1\le h\le m`$ with $`4ha\equiv w`$ and $`\tau k\le |w|\le k/m`$.

For $`0\le a\lt R-1`$ on such a row, and any $`c`$, choose $`0\le j\le m\lceil 1/\tau\rceil`$ such that

```math
z=c+2ja,\qquad a-2z\pmod k\ \in\{0,\ldots,R-1\}.
```

Indeed for $`j=th`$ the tested residue is $`a-2c-tw`$. The points through $`0\le t\le\lfloor k/|w|\rfloor`$ go around the circle with gaps at most $`|w|\lt R`$. To compare the colors of $`(a,c)`$ and $`(a+1,c)`$, transport both by $`H^j`$ and correct the latter by $`-2j`$ unit horizontal shifts. They now lie at column $`z`$. They have the common predecessor $`(a-2z,z)`$ under $`V,V_1`$ respectively. All comparisons are internal.

For each **fixed** $`j`$, every position used in each step is an injective function of the starting point. Thus disagreements along all these paths cost $`o(p)`$ for this $`j`$. The list of possible $`j`$ is bounded once $`\alpha,\tau`$ are fixed. Adding back the discarded rows and at most two boundary rows gives upper limit $`2m\tau`$ for the fraction of vertical unit changes. Let $`\tau`$ decrease to zero. This proves the translation assertion without counting any excursion through missing vertices.

For the actual common-target graph there is also a shortcut. For consecutive early rows the two sources at $`(a,c),(a+1,c)`$ on ports $`V_1,V_0`$ hit exactly the same target. They can be compared even if that target lies outside $`S`$. The proof above works on the smaller induced graph itself.

## One whole shear and one overlap

Give each nonblank color a distinct orthogonal unit vector, put $`F=0`$ outside $`S`$, and write $`f=F-\bar F`$ with uniform mean $`\bar F`$. Use the mean-square norm on the whole torus and let $`\mu=R/k`$. We have $`\|f\|_2^2\le\mu`$ and $`\|\bar F\|^2\le\theta\mu^2`$. Both unit translations and $`H`$ change $`f`$ by $`o(1)`$ in norm.

The number of points with $`v,Vv\in S`$ is at least $`R^2`$. In fact for $`g=\gcd(2,k)`$ and $`r_j`$ early rows of residue $`j`$ modulo $`g`$, it is $`g\sum_{j=0}^{g-1} r_j^2`$. Each compatible ordered pair of rows has exactly $`g`$ columns solving the difference equation. All but $`o(p)`$ of the overlapping points agree in color. Hence

```math
\langle f,f\circ V\rangle
=\langle F,F\circ V\rangle-\|\bar F\|^2
\ge (1-\theta)\mu^2-o(1). \qquad (1)
```

We show instead that this inner product tends to zero. This step uses **no** small norm for $`f-f\circ V`$ on the whole grid.

Expand in the characters $`\exp(2\pi i(xa+yc)/k)`$ with centered integer representatives, and let $`b_{x,y}`$ be the vector coefficients. Orthogonality by geometric summation gives Parseval, also for the varying finite color spaces by summing in coordinates. The zero coefficient vanishes. Fix an integer $`n\ge1`$. Outside the square $`8n\max(|x|,|y|)\le k`$ the sum of multipliers for the two unit difference energies is at least $`4\sin^2(\pi/(8n))`$. The mass outside is therefore $`o_n(1)`$, meaning a quantity tending to zero for fixed $`n`$.

In the nonzero part of the square where $`|x|\le |y|`$, call the frequency set $`B`$. Its $`n`$ images under

```math
(x,y)\longmapsto(x+4jy,y),\qquad 0\le j\lt n ,
```

are disjoint. No coordinate wraps, since $`|x+4jy|\le(4n-3)|y|\lt k/2`$. At a fixed nonzero $`y`$ the intervals have radius $`|y|`$ and centers spaced by $`4|y|`$. These maps are transposes of $`H^{2j}`$. For every such $`j`$, telescoping shows $`\|f\circ H^{2j}-f\|_2=o_n(1)`$. Thus the mass on each image equals that on $`B`$ up to $`o_n(1)`$ by projection and the bounded norm. The total mass is at most one, so $`B`$ carries at most $`1/n+o_n(1)`$.

On the remaining cone $`C`$ we have $`|y|\lt |x|`$ in the small square. The transpose of $`V`$ sends $`(x,y)`$ to $`(x,2x+y)`$, outside $`C`$ since $`|2x+y|\gt |x|`$ and $`|2x+y|\lt k/2`$. If $`f_C`$ is projection onto $`C`$, then $`\langle f_C,f_C\circ V\rangle=0`$. By Cauchy–Schwarz

```math
|\langle f,f\circ V\rangle|
\le 2\|f\|_2\|f-f_C\|_2
\le 2\sqrt{1/n+o_n(1)} .
```

First take the upper limit as $`k`$ grows, then send $`n`$ to infinity. This contradicts (1). The sequential contradiction proves the uniform existence of $`\sigma`$.

## A failure test for the stronger claim

Let $`k`$ be a square divisible by $`32`$, $`k\ge1024`$, $`R=k/4`$, $`s=\sqrt{k}`$, and $`I=[7k/32,9k/32)`$ in integer columns. Take the rectangle of the first $`s`$ rows over $`I`$. There are **no** incident vertical shear edges in the induced strip. Forward and inverse shears move every such point outside the early rows. A single row zero over $`I`$ alone has cut two in the induced graph.

Even adding every pair of sources with a common selected target fails to give a uniform small-set bound. Besides the four shear families this adds just the two unit neighbor families, one per direction, since the two nonidentity ports differ by one. For the rectangle, a horizontal shift of $`2a+j`$ cuts $`2(2a+j)`$ edges at row $`a`$, since these shifts are at most $`|I|`$. Summing yields $`4s^2-2s`$. The unit neighbors add $`2s+|I|`$ in total. The ratio of this cut to $`s|I|`$ is $`65/s`$, tending to zero. Consecutive input edges add only $`O(s)`$ across the rectangle. The tape estimate needs the no-majority bound, so it survives this example.

## Verification

[Cones.lean](Cones.lean) proves `Inside.pack` and `Inside.separate` over the integer representatives, including modular collisions. Its centered-representative step follows [CHECK order](../tape-check-order/Order.lean). Run `python3 -B formal.py` with the pinned sibling mathlib. Lean 4.19.0 uses `propext`, `Classical.choice` and `Quot.sound`. The routing, Parseval, overlap and limiting proof are by hand.

Run `python3 -B strip.py`. The tests cover 129,541 small bisections, 495 exact overlap counts and 1,194,123 adjacent-row routes using nonzero short rotations. The program also counts cuts of the indicated rectangle at smaller sizes, where a shift may exceed the interval width. These tests are finite and give no asymptotic constant.
