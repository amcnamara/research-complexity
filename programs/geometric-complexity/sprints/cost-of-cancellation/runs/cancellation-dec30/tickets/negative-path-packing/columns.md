# Many actual negative influences among the eligible labels

This completes [the same-wall result](descent.md). Use the column argument of [the correlation transfer](../triangular-matching/transfer.md) and [its signed identity](../triangular-matching/faces.md#resolutions-and-a-signed-identity) at `0ddc868bb229dcc91d7309475ca764770c74c2e1`. The changes are the apex price, the restrictions on which terminals survive and the final adjacency test. The constants below permit **any fixed positive** retained fraction. Here are details to make the dependence on signs explicit.

## Which coefficients are clipped

Use the full homogeneous graph on $`Y_{s_0}`$ with all initial tied labels. With $`z_i`$ its slot differences write its output as a raw linear term plus $`\sum_i c_i(z_i)_+`$, and $`B_{ji}`$ for the coefficient of $`(z_i)_+`$ in $`z_j`$. For a mask $`\sigma`$ the post-maximum coefficients are
```math
 \lambda_i=c_i+\sum_{j\gt i}B_{ji}\sigma_j\lambda_j.
```
If the formal output gradient is the vertex $X$, at **every** row price $u$,
```math
 h_{Y_{s_0}}(u)-u\cdot X
 =\sum_i\lambda_i\big((1-\sigma_i)(z_i(u))_+
                    +\sigma_i(-z_i(u))_+\big).
```
Indeed replace the linearized hinge by the actual one, charging the difference $`(z_i)_+-\sigma_i z_i`$ through the backwards coefficients. All compatible masks on an open base cell have the correct gradient by induction, since every persistent tie compares identical functions on that cell.

Use the final $`N=\Omega(n)`$ free bits from the descent. A price for a base row is always paired with apex price equal to its maximum on the current base. At the root use price zero at order $N$. The lifts give a common original pyramid price tying exactly the apex and the current columns. On all the cone rows below, each ignored label has either a prescribed strict sign or zero difference. The strict signs persist into the final cell. No assumption on ignored tie fractions in that cell is needed.

## A quantitative row test

On $`m\ge N/2`$ current free bits let $`b=\lceil C\log(2Gn)\rceil`$ with a sufficiently large absolute $C$. A row uses a block $B$ of $b$ coordinates, a nonempty $`U\subseteq B`$ and labels on $U$. If $q$ counts mismatches with those labels, its slack is $`(1-q)^2`$. The score $`2q-q^2`$ is quadratic with optimum one. Drop the constant and reduce bit squares to get the price. For each column draw a uniform block and include coordinates independently with probability $1/3$ conditional on nonempty $U$. Copy the column on $U$ and flip one uniformly chosen member of $U$. This is the tight-row law.

If the slack submatrix with rows $E$ and columns $`\mathcal C`$ has nonnegative rank at most $2G$, the columns in $`\mathcal C`$ seeing at least $3/4$ of this law in $E$ have density at most $`\exp(-\kappa m)`$ among all words, for an absolute $`\kappa\gt0`$. This is exactly the [column lemma](../triangular-matching/transfer.md#column-coverage-on-a-free-set-of-bits) with $`b\le m/2`$. To recall the proof, suppose that family has greater density, draw a uniform word from it and expose its bits in random order. By the entropy chain rule the expected deficits from fair bits total at most $`\kappa m`$ in natural units. They are nondecreasing by conditioning on successively larger random subsets of the other bits. Thus each of the first $b$ positions has expected deficit at most $`2\kappa`$. Given the size of $U$, expose its unflipped bits first and the designated bit last. The other block positions carry no information about the word. By Pinsker's inequality replacing the designated bit by a fair one changes each event probability by at most $`\sqrt\kappa`$. Flipping a fair bit has no effect, so even the law **without** the flip assigns $E$ probability at least $1/2$ for small $`\kappa`$.

Under that last law the block word extends to the family. Its joint divergence with the block and subset from the experiment using a uniform block word is at most $`2\kappa b`$. Grouping into the event of extendibility and membership in $E$ versus its complement gives probability at least $`\exp(-4\kappa b-2\log 2)`$ for that event in the uniform experiment. Equivalently take an independent uniform flip string $f$ on the block and a uniform ordered disjoint pair $(U,Y)$ there with $U$ nonempty. Use block word $`f\oplus\mathbf1_Y`$ and labels $f$ on $U$. Fix a block and string attaining this probability. Select one extending column per eligible $Y$ and all rows in $E$ of this form. The entries for **arbitrary** retained pairs are $`(1-|U\cap Y|)^2`$. Each nonnegative factor covers at most $`2^b`$ disjoint pairs since its positive rectangle avoids intersection one, by [Kaibel and Weltge, proof of Theorem 1, v6](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)). Hence
```math
 (3^b-2^b)\exp(-4\kappa b-2\log 2)\le 2G\,2^b,
```
a contradiction for small enough $`\kappa`$ and large enough $C$. This uses exact zeros.

## A single tree of compatible tests

Draw one uniform final word on $N$ bits. For $`T=\lfloor N/(2b)\rfloor`$ stages draw its tight row on the remaining bits. Add the row price with a sufficiently small positive scale, then fix the block to the final word's values with a still smaller linear preference. In both steps keep the apex tied to the best base word. The surviving columns are exactly the prescribed block extensions, since the drawn row is tight there. All other previous base winners are either excluded by the row or eliminated by fixing the block. At the end fix every leftover bit as well.

Lift **all** these prices to the original pyramid, including candidate rows not chosen along the path. Take the steps small enough to preserve all strict signs from earlier nodes and earlier strict vertex exclusions. There are finitely many prefixes and options. Steps can be fixed in advance on the entire tree, independently of the unseen bits. Equivalently, use the minimum valid step over the finite options at each extension. At a given prefix the lifted slacks on current columns are exactly the row slacks times a common positive scale. Indeed every earlier exposure ties the current columns, and the new score is read by the affine projection up to a common constant. The sign of a strict comparison stays fixed on descendants. Conditional on a prefix, the remaining word is uniform because only the removed bits entered the sampling, labels and fixing so far.

For a proposed set $Z$ of at most $r$ eligible negative labels, take at this prefix

* $E$ to be the rows leaving tied each currently tied member of $Z$,
* $`\mathcal C`$ to be the remaining columns admitting one mask per column with its vertex gradient, respecting all strict signs so far and having no negative coefficient outside the ignored set and $Z$.

Allow formal choices at any current tie. Use that same column mask across every row. At an ignored label or member of $Z$ a negative coefficient contributes zero on these rows, by a tie or matching strict sign. Therefore the signed identity with negative terms clipped gives nonnegative rank at most $2G$ on $E$ by $`\mathcal C`$. This is an identity on true row prices in the **original pyramid**, even though label eligibility was tested using another graph on the apex cone.

At each stage the conditional chance the word lies in $`\mathcal C`$ and sees at least $3/4$ of its tight law in $E$ is at most $`\exp(-\kappa N/2)`$. Charge these exceptions by a union bound. At other prefixes discard a path if the word leaves $`\mathcal C`$, which precludes any final mask with the prescribed restriction. Conditional now on the word and prefix, count a step outside $E$ with a multiplier $1/2$ and a step in $E$ with multiplier one. The expected multiplier is at most $7/8$, taking zero for a discarded or exceptional path. This estimate iterates with the word held fixed. Each step outside $E$ makes a new member of $Z$ permanently strict, so a retained path has product at least $`2^{-r}`$.

At each leaf use the adjacent base cell of [the rank argument](descent.md#one-adjacent-pair-of-cells-for-every-set-at-once). A compatible mask there with at most $r$ eligible negatives has one of at most $`(G+1)^r`$ choices of $Z$, and its vertex and mask witness membership at **every** prefix. The probability of existence of any such mask is therefore at most
```math
 (G+1)^r\left(T\exp(-\kappa N/2)+2^r(7/8)^T\right)
 =\exp(-\Omega(n/\log n))
```
as an upper bound, for $`r=\lfloor c_1T/\log(G+2)\rfloor`$ with small enough constant $`c_1\gt0`$. Here $`r=\Omega(n/\log^2 n)`$. No union over masks, or choice of a new leaf for a different terminal, occurs.

Mark the original words lacking the asserted probe with these constants. If a marked word survives the restrictions then **every** branch ending at it must admit a deficient mask. Otherwise the rank estimate for all eligible labels on that one leaf and the lift of all compatible masks would supply the probe. Thus the retained marked density is bounded by the display. The density comparison in the descent proves the same asymptotic bound on the original marked density.

## Counting original labels

On the one activation choose $r$ of the negative terminals and put $`k=\lfloor s^{2-\delta}\rfloor`$. Each has a family of eligible proper ancestors of rank at least $k$. Even after deleting all $r$ terminals from those families one can allocate $`\lfloor(k-r)/r\rfloor`$ distinct ancestors per terminal whose gradients are jointly independent. Select greedily, since the span already used has dimension below $k-r$ until the last selection. For each allocated label lift one of its long paths. Their union has $`\Omega(n^{2-\delta})`$ physical comparisons. Only the selected middle labels have been made disjoint. Before allocation the relation of eligible ancestor to negative terminal has $`\Omega(n^{3-\delta}/\log^2 n)`$ incidences. Charging all incidences to size would count a shared maximum repeatedly. [The controls](controls.md) separate these costs.
