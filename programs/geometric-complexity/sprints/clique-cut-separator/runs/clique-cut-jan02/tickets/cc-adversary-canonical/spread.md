# How much cancellation must reach a binary defect?

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The [fixed-interaction argument](fields.md#one-affine-combination-in-the-given-lift) uses an affine combination of common preimages with a single small subtraction to reach a forbidden **decoding**. There is a quantitative obstacle to reaching the forbidden **bits** this way. A polynomial increase in inequalities can defeat every such combination with any prescribed polynomial budget for negative weight, simultaneously on every column and every nonnegative combination of the old slacks. This holds even for the entire cube, where the missing word is available in the projection.

The construction changes neither the projection nor the old numerical payments. It refines the choice of preimages and constrains what their affine combinations can do. A separate argument gives a size comparison for the weight bound when every word in a list can in turn be omitted.

## Statement for arbitrary common row values

Take $n$ raw bits. Let $`r_1,\ldots,r_s`$ be additional coordinates in $[0,1]$, for example normalized slacks. Work over the full product of these cubes. For each integer $h\ge2$ there is a lift projecting exactly onto this product with
```math
                         O(n(n+s)h^2)
```
inequalities. Fix **any** set $X$ of binary words, one arbitrary vector of these additional coordinates per word and any preimage for each such pair. A fixed list of preimages suffices for all tests. Form an affine combination with real coefficients $`\lambda_x`$ summing to one. Suppose the combination satisfies the lift inequalities. Let its bit projection be $v$, take **any** binary $`y\notin X`$ and put $`\delta=\|v-y\|_1`$.

For **every** $`f=c+\sum_i a_i r_i`$ with nonnegative coefficients, write $`B_f=c+\sum_i a_i`$, $`m_x=\lambda_x f(x)`$, $`P=\sum_x(m_x)_+`$, $`Q=\sum_x(-m_x)_+`$. Here $f(x)$ uses the common row vector. Then
```math
 \begin{aligned}
        0\le P-Q&\le P/h+B_f\delta,\\[0pt]
              -P/h&\le m_x\le P/h+B_f\delta\qquad(x\in X).          \qquad (29)
 \end{aligned}
```
For the constant reading one this gives
```math
       \sum_x(\lambda_x)_+\ge h(1-\delta),\qquad
       \sum_x|\lambda_x|\ge 2h(1-\delta)-1 .                           \qquad (30)
```
At the missing word itself **each** nonzero contribution list has at least $h$ positive and $h-1$ negative rows. Its total negative mass is at least $1-1/h$ times its positive mass. These are statements about actual numbers, including arbitrarily unequal or tiny values. The tested $f$ may be chosen after the combination.

Use this lift jointly with any given cube lift. Normalize the old slacks by finite positive bounds. Such bounds can always be imposed preserving the projection, even with unbounded fibers. Its projection is a bounded polyhedron, so take one preimage of each of its finitely many vertices and bound the old slacks there. Include any already prescribed finite list of preimages in the bounds. Convex combinations suffice for all projected points. This restriction may truncate unbounded fibers. It preserves the chosen preimages. The new construction applies to **every** subsequent choice of preimages, with the old inequalities still present. Bounds on an arbitrary real lift are existence statements and can use arbitrary precision.

For a nonnegative product list, take the left factors divided by their maxima on the finite row set and drop zero factors. Every sublist evaluated against any fixed column of right factors is one $f$ after absorbing the maxima into its coefficients. This includes the complete shifted Hamming payment at each admissible decrease and any numerical sharing of the old products. There is no assumption about the form of the row factors. The refinement can accompany the original affine Hamming equations for exactly that decrease. All the bounds are necessary already from the **new** inequalities alone. They concern affine combinations proposed as feasibility witnesses. One can still use a preimage not assembled from those rows, or allow much more cancellation.

## Splitting the readings among symbols

Take a family of $l$ label maps $`g_j:\{0,1\}^n\to\mathbb Z/q\mathbb Z`$, each a weighted sum of bits modulo $q$, satisfying
```math
              K(a,x)=\frac1l\sum_j\mathbf 1_{\{g_j(a)=g_j(x)\}}
                 \le1/h\quad(a\ne x),\qquad K(x,x)=1.
```
For the stated size one can take $`q=8h`$ and $`l=4nh`$. Choose all weights independently and uniformly. Any distinct pair agrees with probability $1/q$ in one map, since one digit difference is a unit. The probability of at least $4n$ agreements is bounded by
$`\binom l{4n}q^{-4n}\le(\mathrm e/8)^{4n}`$.
Even summed over $`2^{2n}`$ pairs this is less than one. Fix one good family once and for all. It is nonuniform, with $`O(nl\log q)`$ bits of weights.

A deterministic version takes a prime $`nh\le q\le2nh`$ and all $l=q$ evaluation maps
$`g_j(x)=\sum_{i=0}^{n-1}x_i j^i\bmod q`$.
A nonzero difference has at most $n-1$ roots. This gives $`O(n^2(n+s)h^2)`$ inequalities. The prime exists by Bertrand's postulate and can be found by trial division in polynomial work in $n,h$. The tables, transitions and equations take polynomial bit work in $n,s,h$ with unit coefficients. This generation statement concerns the new system, independently of any unknown old real bounds.

For each $j$ run a unit flow through $n$ layers of transitions among the $q$ states. Start at zero. At position $i$ each state can stay or add that position's weight. Label these arcs zero and one, keeping separate arcs even if their endpoints coincide. Require nonnegative flows, conservation and that the total on one-arcs at layer $i$ equals the common bit coordinate $v_i$. Write $`p_{jb}`$ for the terminal mass in state $b$. For every old coordinate introduce numbers $`r_{ijb}`$ with
```math
         0\le r_{ijb}\le p_{jb},\qquad \sum_b r_{ijb}=r_i .
```
This costs $`2lnq+2lsq`$ inequalities besides the cube bounds. For any fractional vector use a distribution of words with these bit means, push it down the paths, and use $`r_i p_{jb}`$ for the splits. Thus the entire product of cubes remains available.

At a binary word $x$ the flow is forced and the splits are forced. At a fractional projection $v$, the path of any reference word $y$ loses at most $`|v_i-y_i|`$ to wrong arcs at layer $i$. Consequently
```math
          p_{j,g_j(y)}\ge1-\delta .
```
For $f$ its mass in bin $b$ is $`c p_{jb}+\sum_i a_i r_{ijb}`$. This lies between zero and $`B_f p_{jb}`$ and sums to $P-Q$ on the proposed combination. In particular at most $`B_f\delta`$ lies outside the bin of $y$ in each map.

Average the bin mass at the symbol of a word $a$ over all maps. Since each old row is forced into its own bin this gives
```math
                         G(a)=\sum_x K(a,x)m_x .
```
At $y$ it lies between $`P-Q-B_f\delta`$ and $P/h$. For any $`a\in X`$ use the bound on mass outside the bin of $y$ and the collision bound to get
```math
 \begin{aligned}
           0&\le G(a)\le (P-Q)/h+B_f\delta,\\[0pt]
           -Q/h&\le G(a)-m_a\le P/h .
 \end{aligned}
```
Subtracting proves (29) without any loss from summing different products. The mass identity for $f=1$ proves (30).

## A smaller system if only support matters

If the only test is to reach the exact bits using few subtracted rows, $O(nh)$ inequalities already suffice. Put $`u(x)=\sum_{i=1}^n 2^{-i} x_i`$. Force the first $2h$ powers of $u$ at binary corners by starting with $`p_0=1`$ and using
```math
     0\le z_{ij},\quad x_i+p_j-1\le z_{ij},\quad
     z_{ij}\le x_i,\quad z_{ij}\le p_j,\qquad
     p_{j+1}=\sum_i 2^{-i}z_{ij}
```
for $`0\le j\lt2h`$ with unit interval bounds on each $`p_j`$. At every fractional point true products work. At binary bits each $`z_{ij}=x_i p_j`$ is forced. The coefficients use $O(n)$ bits and can be printed in polynomial bit work.

An affine combination reaching a binary $`y\notin X`$ and satisfying these inequalities must match evaluation at $u(y)$ of every polynomial of degree at most $2h$. Subtract evaluation at $y$. The resulting nonzero signed measure on the distinct codes annihilates that space. Each sign must occur more than $h$ times. Otherwise the product of squared distances to those at most $h$ codes vanishes on that side and is positive throughout the other. Thus at least $h$ subtracted rows besides $y$ and at least $h+1$ positive ones are needed. These tests do not give (30) for a nearby point.

## A comparison in the other direction

Suppose one wants to enforce (30) at **every** exact binary word after omitting it from a common list of $M$ words with fixed preimages. A lift into the cube using $s$ inequalities cannot force arbitrarily large cancellation this way. If $`M\ge2(s+1)`$, at least one word in the list is attainable by an affine combination of the others, with identical slacks and coefficient absolute sum at most
```math
                         \sqrt{2(s+1)}.                                \qquad (31)
```
Indeed take the $M$ columns of the slacks with a constant one appended. Project orthogonally onto the row space of this matrix. Some diagonal $d$ of the projector is at most $`(s+1)/M`$ by the trace. Its column has square norm $d$. Multiplying the slack matrix with its appended row by this column gives back the corresponding original column. Move the diagonal term to the left and divide the remaining coefficients by $1-d$. They sum to one and have sum of squares $`d/(1-d)`$. Cauchy gives (31). Equal slacks and the lift equations make the difference a lineality direction. A bounded projection kills every such direction, so the assembly lands at exactly the omitted word even with unbounded fibers.

Thus a universal lower bound of order $h$ on cancellation at **all deletions** requires order $`h^2`$ inequalities when the list is sufficiently large. The first construction achieves this dependence up to factors in the bit length for the constant reading. Large lists are available even on positive canonical data by scaling a fixed all-positive genuine integer sum of masks. For example sum all clique indicators and take all fitting positive integer multiples. There are $`2^{w-O(r)}`$ such words at width $w$. The upper comparison (31) omits a **genuine** word. It supplies no combination reaching a particular forbidden word.

## Consequence for neighboring tests

At the [fractional decoding](fields.md#one-affine-combination-in-the-given-lift) the sole negative coefficient has magnitude $`d_j/(CK)`$. Applying that construction to a refined lift within its size range remains valid. Now (30) forces the projected distance in the bit one-norm from **every** omitted corner to be at least $`1-(1+d_j/(CK))/h`$. This coexists with a forbidden decoding and proximity to a one-bit genuine neighbor. Nothing in that proof forces proximity to the forbidden corner in raw distance. The same analysis works on the canonical lists and on all signed words with their physical bits. It is independent of the number of encodings, the decrease, free-gap decisions and the number of ties per column.

These are limitations on proposed contradiction witnesses. They neither preserve all possible signed extrapolations into auxiliary coordinates nor supply a separator for the cube by themselves. In particular the exponential cost claim in [the interval test](interval.md) used specific comparisons of actual readings. It did not require an affine assembly equal to the forbidden bits.

## Checks and prior methods

[Spread.lean](Spread.lean) checks the flow step, weighted off-diagonal inequalities, the common-mass subtraction and the distance estimate. [spread.py](spread.py) checks the deterministic label bound on 34,776 pairs, 670 weighted tests with actual signed assemblies reaching an omitted corner or an adjacent segment and 11,152 evaluations of the sparse support polynomials. In the assembly test omit two positions per map and retain all other bits. Any two words collide on at most a $2/n$ fraction of the maps. Each specified arc and each terminal bin times a single input bit misses at least one bit, so the alternating sum on the cube is zero. This realizes the omitted zero corner using all other paths with signs. These small test maps are separate from the asymptotic size constructions. The general counting and projection proofs are by hand. Use the [pinned commands](parity.md#provenance-and-checks) with `Spread.lean` and `spread.py`.

Evaluation labels are classical, see [Reed and Solomon, p. 300](https://sites.math.rutgers.edu/~zeilberg/akherim/ReedS1960.pdf#page=2) and [Guruswami's Notes 6, Section 1](https://www.cs.cmu.edu/~venkatg/teaching/codingtheory/notes/notes6.pdf#page=1). The random-label argument is the elementary union bound for a linear code. The squared-distance argument is the moment-curve proof of neighborliness. Compare [Bogomolov, Fiorini, Maksimenko and Pashkovich, Section 1](https://arxiv.org/pdf/1401.8138#page=2) on actual convex hulls of integer moment-curve points. Here fractional projections are allowed and only the powers at the corners are forced. I searched program and cumulative indexes for signed support, affine interpolation, moment curves and splitting slacks. I checked the offline title graph and citations for the preprint and the [Reed–Solomon DOI](https://doi.org/10.1137/0108018) which did not resolve a local corpus identifier. The [coverage limits](parity.md#provenance-and-checks) apply. The new application proposed here is the simultaneous weight and near-corner bound in a projection-preserving refinement. Priority and independent verification are open.
