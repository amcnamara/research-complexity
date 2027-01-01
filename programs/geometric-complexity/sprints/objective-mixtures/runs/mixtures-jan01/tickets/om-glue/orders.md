# A factorial lower bound inside the common-winner mixtures

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** One mixture can impose many unrelated orders on its tied words. This gives a direct lower bound for the [mixture table](../../../../MODEL.md) itself. It also forces high rank on two disjoint sets of actual factor indices at a single mixture when the dictionary is small.

For $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`D=n(n+1)/2`$, every nonempty polytope $Q$ and every joint width $b$ satisfy

```math
 b\ \ge\ (2-o(1))\,r^2\log_2 r,\qquad B(n)\ \ge\ (2-o(1))\,r^2\log_2 r .       \qquad (1)
```

For $`b=O(D\log D)`$, both the ordinary row rank of the column dictionary and the dimension of its kernel of multiplier changes are $`\Omega(D\log D)`$. The latter rank is forced even on the coordinates used by tied columns with **one** maximizing negative vertex, and on actual signed deviations of row coefficients from any linear section. Equations (4)–(6) below give the local statements.

No hypothesis on width across partitions, sparsity, depth, coefficient size, symmetry or the negative cost is needed. The proof permits complete redesign, unrelated representations of coincident sums, ties everywhere, changing faces and arbitrary kernel corrections. The [model checks](cells.md#which-finite-test-is-exact) include projection to price space, interpolation at exact cell vertices, the transfer with unbounded lift fibers, and the scope of the comparison with one old order array. The floor here follows from new mixtures in that fixed layout. It does not use a floor for $`V(C_n)`$.

## How to put an array of orders into a mixture

Reserve $t$ selector labels, two banks of $m$ labels $`L_j,R_j`$ each, and the remaining $`f=3r-t-2m`$ fillers. Here $t$ counts selectors. The two special bits of the model are always zero and one in the test words, so their pure loss is $`g(h)=(h-1)(h-2)/2`$ for the number $h$ of hits.

An array $`\pi`$ specifies for each selector $i$ a total order of the $`2m`$ bank letters, alternating left, right, left, right throughout. For each cross pair $`(j,l)`$ put

```math
 U_{jl}=\{i:L_j\text{ comes later than }R_l\text{ in order }i\}.
```

Require $`r-2-f\le |U_{jl}|\le r-2`$ throughout. Form the mask with $`L_j,R_l`$, the selectors in $`U_{jl}`$, and the first $`r-2-|U_{jl}|`$ fillers. Use the uniform mixture over its $`m^2`$ masks. These are literal point masses of the sprint. The zero word remains a known winner.

In mode $i$ set only selector $i$ to one, all fillers to zero. For each prefix of its order, let $X$ denote the membership vector of that prefix. Use left bits $`X_{L_j}`$ and right bits $`1-X_{R_l}`$. Denote all $`t(2m+1)`$ words by $`W_\pi`$. The hit count at the pair is

```math
       h=1+X_{L_j}-X_{R_l}+\mathbf1_{i\in U_{jl}} .                       \qquad (2)
```

If the left letter comes first the difference is zero or one. If the right letter comes first it is zero or minus one. Every prefix word is tight. In contrast, changing the comparison and using a prefix separating the letters gives zero or three hits, hence loss one on that mask.

Cross comparisons determine the array. The number of earlier right letters locates a left letter in the left subsequence, and the number of earlier left letters locates a right letter in the right subsequence. Thus for different arrays $`\pi`$ and $`\rho`$ at least one word of $`W_\rho`$ loses at least $`1/m^2`$ at the mixture for $`\pi`$. This conclusion holds in both directions without having to classify any of the other target words.

## Size of the family

Taking $`t=r-2`$, $`m=\lfloor r/2\rfloor`$ already permits all $`(m!)^{2t}`$ arrays, sufficient for the order of (1). The leading constant in (1) follows by keeping almost all arrays with

```math
 d=\lceil r^{2/3}\rceil,\qquad t=2(r-2)-d,\qquad m=\lfloor r/2\rfloor .
```

Here $`f\ge d`$. Choose each alternating order uniformly and independently. For one pair the count has mean $`t(m-1)/(2m)=r-2-d/2-t/(2m)`$, by comparing the two independent ranks in the two banks. For large $r$ this mean is at least $`d/3`$ from either forbidden side. For a centered Bernoulli variable $Z$ and $`|\theta|\le 1`$, the exponential series gives $`\mathbb E e^{\theta Z}\le 1+(e-2)\theta^2\le e^{\theta^2}`$. Apply Markov to the sum on both tails with $`|\theta|=d/(6t)`$. The probability of any failed count is at most $`2m^2\exp(-d^2/(36t))=o(1)`$. Thus the number $N$ of retained arrays satisfies

```math
 N=(1-o(1))(m!)^{2t},\qquad
 \log_2 N=(2+o(1))r^2\log_2 r .                                         \qquad (3)
```

The calculation uses counting only. There is no randomness or error in the tested table.

## Two charges on disjoint indices

Fix any factorization on the union of all exact cell vertices, with column matrix $F$ of size $b$ by the number of word and vertex pairs. Interpolate as in [the finite test](cells.md#which-finite-test-is-exact) to get row vectors $`C_{\pi *}`$ at the $N$ prices. Any other valid choices work as well. For each $`\pi`$ choose **any** maximizing vertex $`q_\pi`$ and average the columns $`F_{*,(w,q_\pi)}`$ over $`w\in W_\pi`$ to obtain $`Z_{*\pi}`$. Any strictly positive weights summing to one work. Retain these same columns at every other row, including when $`q_\pi`$ loses. Then

```math
 (CZ)_{\pi\pi}=0,\qquad (CZ)_{\pi\rho}\gt0\quad(\pi\ne\rho).
```

Indeed the target gives a positive term off the diagonal and every negative deficit is nonnegative. With uniform weights the off-diagonal lower bound is $`1/(m^2t(2m+1))`$. The two supports

```math
 I_\pi=\{i:Z_{i\pi}\gt0\},\qquad J_\pi=\{i:C_{\pi i}\gt0\}
```

are disjoint. The first is exactly the union of positive coordinates on the selected tied columns at one vertex. The second, for interpolated rows, is the union of the row supports used with positive interpolation weight. The positive support of a row uniquely identifies its diagonal zero, so $`2^b\ge N`$. This proves (1). In particular ordinary global interpolation cannot avoid the charge by assigning unrelated nonnegative coefficients at each vertex.

In fact, writing $`L_b(s)=\sum_{j=0}^s\binom bj`$ for integers $`0\le s\le b`$, we have

```math
\begin{aligned}
 \#\{\pi:\mathrm{rank}\,C_{*,I_\pi}\le s\}&\le L_b(s),\\[0pt]
 \#\{\pi:\mathrm{rank}\,Z_{J_\pi,*}\le s\}&\le L_b(s).                   \qquad (4)
\end{aligned}
```

Choose a basis of the columns of $C$ indexed by $`I_\pi`$ from those columns. They all vanish at $`\pi`$. No other row can vanish on the basis, since it would then vanish on the entire support of $`Z_{*\pi}`$, contradicting positivity. Recording the **indices** of the basis therefore identifies $`\pi`$. Count subsets and apply the same argument to the transpose. It is essential that one matrix is used throughout. This counts indices after every reuse, without adding overlapping ranks.

For any fixed $`C_0`$, suppose $`b\le C_0D\log_2 D`$. Choose $`s=\lfloor\delta D\log_2 D\rfloor`$ with a sufficiently small positive $`\delta=\delta(C_0)`$. Indeed $`L_b(s)\le (eb/s)^s`$ by weighting the binomial expansion with $`s/b`$, so (3) allows $`L_b(s)\le N^{1/2}`$ for large sizes. Outside at most $`2\sqrt N`$ arrays both ranks exceed $s$ on disjoint index sets. Both bounds persist when enlarging $C$ back to all exact vertex rows, since each interpolated row is in their span, and $Z$ back to all columns of $F$.

For fixed $C$ the first exception count also bounds arrays admitting **some** maximizing vertex of small first rank. Choose such vertices simultaneously wherever possible. Dually, for a fixed $Z$ one can make the worst row choices simultaneously for the second bound. With the entire $F$ in place of $Z$ on the second line, its exception bound is uniform over all row choices. No exceptional set independent of the supplied dictionary is asserted.

## Signed changes forced by sharing

Write $E$ for the exact vertex rows, $`C_E`$ for any nonnegative coefficient matrix there, and $`S_E=C_E F`$. Each row of the latter is a linear combination of a fixed all-ones row and the $D$ coordinate rows of the sums $`p(w)+q`$. Its ordinary rank is at most $`D+1`$. Apply any fixed linear section of the row map $`c\mapsto cF`$ on its image to each row of $`S_E`$, giving $`C^0`$. The signs of the section are unrestricted. Then

```math
 R=C_E-C^0,\qquad RF=0,\qquad
 \mathrm{rank}\,R_{*,I_\pi}\ \ge\ \mathrm{rank}\,C_{*,I_\pi}-(D+1).       \qquad (5)
```

This follows by rank subadditivity and interpolation. The analogous column section for $`z\mapsto C_E z`$ gives $`F^0`$ with $`C_E(F-F^0)=0`$ and

```math
 \mathrm{rank}\,(F-F^0)_{J_\pi,*}\ \ge\ \mathrm{rank}\,Z_{J_\pi,*}-(D+1).  \qquad (6)
```

Consequently at the proposed budget the two actual deviations have ranks of order $`D\log D`$ already on those disjoint restrictions. The conclusion survives any fixed rank-$`O(D)`$ background in either subtraction as a rank statement. For the sections the deviations lie in genuine kernels, even when $F$ has redundant rows. In particular $`\dim\ker F^\top`$ and $`\mathrm{rank}\,F`$ must both have this order. The deviation in (5) is relative to linear readings of the **actual** slack rows. Arbitrary pure coefficient averages in [the subtraction test](../../../../MODEL.md#the-exact-subtraction-problem) can themselves have high rank. No bound on the rank of the vectors in its (3) alone follows here.

## Checks, scope and next test

The [reviewed prefix count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` uses selector-dependent prices on the full hull. The [old pure comparison](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) at `4da9a12d2695bc44a1b1b56aa968f02750b50a3a` already counts varying order arrays by row supports. Here all order information is carried by **mixtures of subset masks alone** in the fixed-order model. The common point in the [previous mixture test](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` is unnecessary. The [cut argument](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md) at `37eca07c921aacacf8b7458c253a48b0ae2c019b` tests ranks across partitions. Here the ranks concern the two factors themselves on selected supports, including arbitrarily high width across partitions.

The support count and basis encoding are elementary. [Gillis and Glineur, v1, Definition 1 and Theorem 8, 4 September 2010](https://arxiv.org/pdf/1009.0880v1#page=3) compare factor rank to matrix rank and treat a rank-three case of restricted nonnegative rank ([journal](https://doi.org/10.1016/j.laa.2012.06.038)). We impose no equality of these ranks. The internal index including semantic comparisons, public preprint and sample citation checks had the coverage described in [the earlier checks](cells.md#verification-and-attribution). Neither identifier resolved a local S2AG corpus record for this paper. Crossref links were partial. Priority remains open.

[Ties.lean](Ties.lean) checks the two hit calculations, the basis code and the binomial exception count for any nonnegative factorization positive exactly off the diagonal. All four axiom reports use only standard axioms. [Exact examples](ties.py) checked 1,376 arrays, 1,507,328 individual hit evaluations and 1,683,968 averaged-column zero tests, plus a 70-support overlap control. The size estimate, embedding, dimension consequences and scope are hand arguments. Independent review is open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/ties.py"
(cd lean && LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/Ties.lean")
```

**Remaining decision.** Equations (4)–(6) force extensive use of signed kernel changes on any near-budget dictionary. They allow the same high-dimensional spaces to serve every other mixture. Establishing or excluding this reuse on all words and losing columns is the missing implication for an improvement over (1). No upper bound at that scale, unrestricted signed-objective conclusion or class implication is claimed.
