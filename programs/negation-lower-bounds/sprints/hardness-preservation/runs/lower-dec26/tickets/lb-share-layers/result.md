# Exact Hamming profiles still permit larger signed costs than K3

**Candidate barrier for [transfer](https://github.com/amcnamara/research-complexity/blob/4376a8383c87afe85d9bef5dd8079291f9976fd2/programs/negation-lower-bounds/OBLIGATIONS.md).** One increasing function $`E_n`$ has a positive circuit of size $`O(n^2)`$, the **entire** K3 accepting profile, and strictly larger minimum signed costs for both colors. This applies even with linear gate allowances in individual terms. A stronger test permits the identity to hold only on a specified weight near the middle. The same control works for all these tests simultaneously.

For any $f$ write $`A_k(f)=\#\{x:|x|=k,\ f(x)=1\}`$. The equality here is $`A_k(E_n)=A_k(\mathrm{K3}_n)`$ for every $`0\le k\le n`$, exactly. It includes very sparse layers and implies equal expectation at every common independent bit bias. Even the number of edges changing the output between weights $k$ and $`k+1`$ agrees. For increasing outputs this number is $`(k+1)A_{k+1}-(n-k)A_k`$, by counting downward from positive endpoints and subtracting the edges with two positive endpoints. A permutation within each layer can pair the two truth tables. It need not come from reordering input coordinates.

## The comparison

Use one exact output, arbitrary depth, fan-out, sharing and redesign, paying once for every physical binary AND or OR and unary NOT including input negations. Constants and wires are free. Fix the same upper cap $q$ on NOT gates for both outputs, even $`q=0`$.

For either color $a$ use [the earlier signed costs](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md#two-prices-with-and-without-semantic-certificates). Express $`[f=a]`$ exactly on a test domain as a finite sum of predicates with real coefficients. After merging equal predicates and deleting zeros, minimize the number of terms and the sum of absolute coefficient values **separately**. In the sound variant each term must force $a$ on the domain. The unrestricted variant allows cancellations on wrong-color inputs. This gives eight prices in all.

Each term may conjoin any input literals with requirements on Boolean wires. Allow $p$ distinct binary gates in the union of those wires' ancestors including their producing gates, and any NOTs, per term. This auxiliary allowance leaves the actual circuit costs unchanged. Plain cubes always remain available. The comparison works with one common auxiliary DAG or with separate DAGs. With either merging convention, on the whole cube or just on the domain, expand a representative of each merged predicate.

For any fixed $`0\lt\varepsilon\lt1/16`$ and fixed positive $`\delta`$ giving nonempty ranges, the following strict inequalities hold for all sufficiently large $n$. The control is independent of these constants and the prices.

| Domain where the signed identity is required | Per-term binary gates | Result for all eight minima |
|---|---|---|
| Full cube | $`0\le p\le (7/32-\delta)n`$ | Control strictly above K3 |
| Any layer $`\lvert k-n/2\rvert\le(1/16-\varepsilon)n`$ | $`0\le p\le(1/64-\delta)n`$ | Control strictly above K3 |

The circuit itself must always be correct on all words of its own function. The second row also works for **any** domain containing at least one such layer.

Consequently a universally valid lower bound on circuit size for increasing functions, using arbitrary dependence on $n$, $q$ and the full profile but nondecreasing in any or all of the listed prices at those data, gives at most $`O(n^2)`$ on K3. Indeed its value on K3 cannot exceed its value on the control, which is at most the constructed circuit size. A rule assigning simultaneous upper budgets for both prices to every small circuit also fails to separate them. The K3 lists below attain the needed upper bounds together. The [earlier control](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/barrier.md) matched only the total with linear size and a different gate range.

## A positive control at the fixed lengths

Use [Kardeş v1, pp. 4 and 6–7, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with the [fixed conventions](https://github.com/amcnamara/research-complexity/blob/4376a8383c87afe85d9bef5dd8079291f9976fd2/programs/negation-bounds.md). Write $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom{w}{2}`$, $m$ for the least prime at least $`(\log_2 n)^2(\log_2\log_2 n)^3`$ and $`j=\lfloor\log_2(Q/m)\rfloor`$. On disjoint inputs $`T_0`$ is the given seed on $m$ bits and $`T_i`$ takes majority of two $`T_{i-1}`$ copies and a fresh seed. K3 takes majority of two $`T_{j-1}`$ copies and HALF-CLIQUE with threshold $`\lceil w/2\rceil`$ on $Q$ edge bits. Only monotonicity and nonconstancy of the seeds matter. For the stated large parameters the identity polynomial witnesses acceptance on all ones and the empty set contains no allowed witness.

The blocks use $r$ bits and the remaining inputs are ignored. Since $`2^j\le Q/m\lt2^{j+1}`$, $`m=o(n)`$ and $`j\to\infty`$,
```math
n/8-o(n)\le 2Q-2m\le r=2m(2^j-1)+Q\le3Q\le3n/16. \qquad (5)
```
Use the actual integer $r$ throughout. Set
```math
N=2\left\lfloor\frac{n-r+3}{2}\right\rfloor,\qquad
h=N/2,\quad b=1+\lceil2\log_2 N\rceil,\quad d=h-b,\quad L=\lfloor d/2\rfloor . \qquad (6)
```

**Compress individual blocks.** Replace each seed and the root graph test separately by their positive final segments from [the layer construction, equation (2)](repair.md#a-positive-realization-of-any-feasible-profile). This preserves the global profile. For each prescribed tuple of block outputs multiply the polynomials $`\sum_i a_i z^i`$ of local counts of that color and the factor $`(1+z)^{n-r}`$ for unused bits. Sum over tuples giving output one. Disjointness makes the coefficient of $`z^k`$ exactly the desired count. Both local color polynomials are unchanged. So far there is no guarantee of large prices.

**Combine three pivots with the padding.** In one bottom $`T_1`$ majority, choose a pivotal coordinate of each compressed seed. Such a coordinate exists on any increasing path from all zeros to all ones because compression preserved nonconstancy. Take these three bits and $`N-3`$ ignored bits as a single $N$-bit block. At most one ignored bit remains outside. For each fixed outside assignment $y$, a seed at this gate is one of the unary functions $`0,\mathrm{id},1`$ on its pivot in that order. Write $`s(y)`$ for the triple of such functions and $`\phi_s`$ for their majority on the three pivots. Each status is nondecreasing in $y$. The tests for status at least identity and at least one are respectively the cofactor at pivot one and the cofactor at pivot zero. Both are positive circuits. All three identities can be reached together, by disjoint pivotal settings.

**Use one positive output.** Replace just this bottom majority and its three seeds by
```math
B(y,x)=\bigvee_{s\in\{0,\mathrm{id},1\}^3}
\big([\,s\le s(y)\,]\land F_{\phi_s}(x)\big), \qquad (7)
```
where $x$ is the $N$-bit word and order is coordinatewise. The [ordered replacements](repair.md#two-complementary-prefixes) imply that (7) equals $`F_{\phi_{s(y)}}(x)`$. Every enabled summand is below it, and its own summand is enabled. For fixed $y$ the old gate and (7) have identical counts of both values at each weight of $x$. The rest of the circuit depends on $x$ only through this one bit. Hence the **final** counts also agree for this $y$ and each weight of $x$. Summing at total weight $`|x|+|y|=k`$ proves the asserted profile equality with K3. The edited control may disagree even with the initial compressed gates on individual words.

For an explicit size charge, a compressed block of length $t$ costs at most $`t(t+1)+(t+1)^2`$ binary gates by (2). Pay twice that even for the two cofactors of each selected seed. The sum of squares of the original nonempty disjoint block lengths is at most $`r^2`$. Allow five gates per ordinary three-way majority. The number of such majorities is at most $r$. The replacement tables cost $`O(N^2)`$ by (4), including the switches and both array predicates. Each of 27 summands uses at most three ANDs to combine its table with three tests and one OR to accumulate. This gives a single $`O(n^2)`$ positive DAG. Nonuniformity lets us hardwire the layer thresholds regardless of the computational cost of obtaining the counts. Set the control equal to K3 at any finitely many exceptional lengths, using finite positive truth tables.

## Where the large prices reside

Fix the nonpivot coordinates of the three selected seeds at their pivotal settings. At each ordinary ancestor below the root set its local seed to zero and its other recursive child to one. A subtree $`T_i`$ can be forced to one with $`(i+1)m`$ bits by setting the seed at every node on one path to all ones. At the root force the opposite branch to one in the same way and the compressed graph test to zero.

For that last step put the original vertices into $`\lceil w/2\rceil-1`$ balanced parts and keep all edges between different parts. Part sizes are bounded for large $w$. This graph has no clique of the required size and omits only $`O(w)`$ edges. Since compression preserved the count at this weight, the compressed test also has such a high-weight zero word. Fix just its missing bits to zero. All remaining subwords are rejected by monotonicity. This avoids spending the entire graph block.

The disjoint fixes above make the output equal to $`F_\mu`$ for **every** completion of the other outside bits. The total number $u$ fixed outside is $`O(mj^2+w)=o(n)`$, using $`mj^2\le Qj^2/2^j`$. Suppose $v$ of those fixes are ones. A central word of the $N$-block can now occur at every global weight in
```math
[\,h+v,\ h+v+n-N-u\,]. \qquad (8)
```
Indeed choose the remaining outside ones arbitrarily. Since $`n-N=r-O(1)`$, (5) shows that this interval contains the band in the table with the stated fixed slack. The choice of outside setting can depend on $k$. The function and its circuit stay fixed.

Within this block impose the $`2b`$ fixes of [equation (1)](repair.md), of weight $b$. The remaining output on two $d$-bit arrays is
```math
D(X,Y)=[\,|X|+|Y|\ge d\,]-[\,Y=\bar X\,]. \qquad (9)
```
All uses of complements below describe inputs at which to **test** an identity. The positive circuit has no complement gates.

### Full-cube prices

For support, index rows by $d$-bit words $X$ of weight $L$ and columns by words $Z$ of the same weight, substituting $`Y=\bar Z`$. The zero indicator gives the identity matrix of order $`R=\binom{d}{L}`$. The one indicator gives $`J_R-I_R`$, where $`J_R`$ is all ones. Both have rank $R$ over the reals for $`R\ge2`$. The latter has inverse $`J_R/(R-1)-I_R`$. Each literal cube still factors into a row mask and a column mask, hence contributes rank at most one even with an arbitrary coefficient. At least $`R\ge2^d/(d+1)`$ terms are necessary.

For mass, use **all** suffix words in (9). Pair with $`(-1)^{|X|+|Y|}`$ by summing products. Each cube contributes zero or a signed unit before multiplication by its coefficient. The constant function pairs to zero. The threshold contributes the alternating binomial tail, and each complementary pair has weight $d$. Thus for both colors the minimum literal mass is at least
```math
\left|\sum_{i=d}^{2d}(-1)^i\binom{2d}{i}-(-1)^d2^d\right|
=\left|\binom{2d-1}{d-1}-2^d\right|
\ge 2^{2d-O(\log d)} \qquad (10)
```
eventually. Pascal's identity cancels adjacent terms in the tail and the middle coefficient is at least the average of its row. These tests use no soundness.

### Prices on a single layer

Choose outside bits for any weight in (8). For a word $z$ of length $L$ let $`e(z)`$ concatenate $z$ and $`\bar z`$, appending one zero if $d$ is odd. Put
```math
X=e(z),\qquad Y=\overline{e(t)},\qquad z,t\in\{0,1\}^L .
```
Their combined weight is always $d$. The tested global words therefore lie in the chosen layer. Equation (9) is now $`[z\ne t]`$. An input cube pulls back to a cube or a contradiction, since every original coordinate is fixed or a literal in one new variable. In particular the repeated complementary bits impose no relation **between** new variables.

The two matrices are again identity and its Boolean complement, now of order $`2^L`$. This forces support at least $`2^L`$. Pair with $`(-1)^{|z|+|t|}`$. The whole sum of these signs is zero, the diagonal sum is $`2^L`$, and a literal cube gives at most one in absolute value. Hence mass is at least $`2^L`$ for each color, even with unrestricted cancellations. No equality off the chosen layer was used.

### Costs with reuse

Apply the [disjoint gate expansion](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/barrier.md#how-much-can-one-term-save) before testing. Process required gates once in reverse topological order, merging all demands on the same signal. A NOT flips a demand. A true AND requires both inputs. A false AND splits disjointly into left false or left true and right false. Use the dual rule at an OR. Contradictions disappear. A term thus gives at most $`2^p`$ literal cubes with its own coefficient. All subterms lie inside the original predicate. Subsequent merging cannot increase support or mass. This is a pointwise expansion even when the identity itself holds only on a layer. No fan-out charge or formula-size lower bound enters.

For K3, fixing each of the $r$ used bits gives a sound point partition for either color after selecting the cells of that color, at both costs at most $`2^r`$. It works unchanged on every layer, discarding empty cells if necessary. For the control, divide the literal lower bounds by $`2^p`$. By (5)–(6),
```math
d\ge13n/32-O(\log n),\qquad L\ge13n/64-O(\log n),
\qquad r\le3n/16 .
```
In the full-cube row even the smaller lower bound is at least $`2^{d-p-O(\log n)}`$. In the single-layer row both bounds are at least $`2^{L-p}`$. In each stated range these exceed $`2^r`$ by an exponential factor. This finishes the comparison for the same circuit and all prices at once.

## Scope and next decision

The exclusion is for the fixed K3 **profile** and these increasing comparisons. The high-cost control uses previously ignored inputs. It need not preserve essential coordinates, values on particular words, or the output after each prescribed restriction. No claim about native HALF-CLIQUE, approximation, priority or a higher NOT budget follows. The translation from arbitrary proof identities to circuit size remains open outside this class. [Verification and comparisons](checks.md) separate hand arguments, computational checks and earlier results.

A discriminating next test is to keep the weight profiles **conditioned on each named bit** as well. For a monotone function their differences at equal remaining weight count pivotal edges in each direction. They identify every ignored coordinate, immediately excluding this use of padding. Whether those data still allow a small positive control with both unrestricted prices large is a distinct question.
