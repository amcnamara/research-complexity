# Every perfect matching has a large face with many genuine support walls

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author counterexample. The necessary tests in [walls](walls.md) and [spaces](spaces.md) can all coexist in a **single inexpensive projection**. Even on those very faces the true joint width can still be cubic.

Use [the edge display](reduction.md) on $`N=2m`$ outsiders, $`m\ge3`$. Every mask is that triple plus the same fixed core. These are the original direct readings by negating the label pair coordinates in the image. Use $`N=\Theta(k)`$ leaving six other outsiders for the parity check. On the **fixed core** and these $N$ labels the following hold.

* One negative body has a real lift with $`O(N^2\log N)`$ inequalities. At **every perfect matching** of the $N$ labels there is a relatively open family of positive averages on its tight triples whose maximizing face has the entire possible difference space in the edge readings. Its dimension is $`1+\binom m2`$.
* On each face at least $`2^{\binom m2}`$ different edge directions give **actual changes of the optimum** arbitrarily close to such an average. If $M$ linear spaces cover these directions over all matchings, some space has codimension $`O(N^{3/2}\sqrt{\log(2M)})`$. In particular even a polynomial list must contain a space missing only $`O(N^{3/2}\sqrt{\log N})`$ dimensions out of $`\binom N2`$.
* For $`N=6l`$ with $l$ a power of two, every lift of this body with $a$ inequalities has $`a(H+l)=\Omega(l^4)`$ for the shared hidden rank of [spaces, equation (2)](spaces.md#a-consequence-after-projection). Direct descriptions need cubic size. The displayed lift must reuse $`\Omega(N^2/\log N)`$ hidden dimensions on a pair of overlapping active sets.
* The joint width is $`\Theta(N^3)`$. The lower bound works near **each** of these faces even with all singleton frequencies unchanged and a common strict pair order in the moving bank. The upper bound counts all words, ties and actual losses. The projection thus invalidates an inference from the necessary direction, rank and overlap tests to a cheap joint table. A different projection may behave differently.

## 1. One lift transports the same matrix in both coordinates

Use a doubly stochastic $`N\times N`$ matrix $D$, a scalar $`0\le w\le1`$ and a matrix $Z$ with $`|Z_{ij}|\le w/4`$. We describe linear constraints producing a matrix $B$ that at **every permutation** value of $D$ will satisfy

```math
                  B=(I-D)Z(I-D)^\top.                              \qquad (1)
```

Only this conditional property is needed. At fractional $D$ we use the actual linear constraints below, without imposing (1).

Apply the [sorting network formulation](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) of Goemans, Theorem 3, to the vector $`D(1,\ldots,N)^\top`$. Use the external [Ajtai–Komlós–Szemerédi size bound](https://doi.org/10.1007/BF02579338) of $`O(N\log N)`$ comparators. For inputs $a,b$ to a comparator and outputs $c,d$ require $`a+b=c+d`$, $`c\le a,b`$. Fix the final outputs to $`1,\ldots,N`$. All wires lie in $`[1,N]`$ by working backwards. If $D$ is a permutation, every comparison has the true ordered outputs. Indeed the increase in the sum of squares is $`2(a-c)(b-c)\ge0`$ and the total increase is zero. The two inputs are distinct integers in this case.

Transport bounded vectors backwards through these same comparators. With vector inputs $U,V$ at the smaller and larger output wires and returns $`U',V'`$ at the wires $a,b$, impose coordinatewise

```math
 \begin{aligned}
 |U'-U|,\ |V'-V| &\le a-c,\\[0pt]
 |U'-V|,\ |V'-U| &\le b-c .
 \end{aligned}                                                       \qquad (2)
```

All transported vectors have entries in $`[-1/2,1/2]`$. One right side is zero and the other at least one at a permutation, so (2) enforces exactly the required permutation there, with no restriction on the transported data inside the bounds. Wires not being compared just use equations.

First transport the rows of $Z$ from the final wires of the network to its initial wires. Subtract this returned matrix from $Z$, obtaining $A$. Bound its entries by $`1/2`$ in absolute value. Now transport the columns of $A$ in exactly the same manner and subtract the returned matrix from $A$ to obtain $B$. For a permutation the two returns are $DZ$ and $`AD^\top`$, giving (1). Require $B$ symmetric with every diagonal entry $`-w/2`$. All constraints used are linear. Bound only the new wires at each comparator, at cost $`O(N)`$ per comparator, plus $`O(N^2)`$ other inequalities. This defines a bounded polytope. At every permutation, zero vectors and $`w=0`$ are feasible.

With one fixed sufficiently small $`\eta\gt0`$ chosen in section 2, take the following affine image on the unordered edges.

```math
                q_{ij}=(D_{ij}+D_{ji})/2+\eta(B_{ij}-w/6).          \qquad (3)
```

## 2. Which face wins

Let $P$ be the permutation interchanging the endpoints of every pair of a specified perfect matching. A tight triple here means one containing such a pair. In the uniform law on these $`m(2m-2)`$ triples, each matching edge occurs $`2m-2`$ times, each other edge twice. Thus the first term of (3) is uniquely maximized in $D$ at $P$, by strict rowwise maxima. This remains true near the uniform law on that simplex.

At $`D=P`$ the possible $B$ in (1) have opposite rows at paired labels. Choose one positive representative in each pair. Between different pairs their entries are precisely

```math
        B_{ij}=\sigma_i\sigma_j u_{ab},\qquad
        -w\le u_{ab}\le w,\qquad 1\le a\lt b\le m ,
```

where $i,j$ have signs $`\sigma_i,\sigma_j`$ in pairs $a,b$. Within a pair the entry is $`w/2`$. Necessity follows from (1) and the bound on $Z$. For sufficiency set $`Z=B/4`$. Both multiplications in (1) double it and the wire bounds hold. The deviation in (3) sums to zero on every tight triple. Conversely the [opposite-copy calculation](walls.md#2-opposite-copies-and-a-necessary-matrix-equality) at `a05955782ae6ba6f5c0e31d0f017d8a25222dc71` bounds the entire vanishing space by $`1+\binom m2`$ dimensions. All these dimensions are realized independently, since the within-pair entry of the deviation is $`w/3`$ and the cross entries then recover every $`u_{ab}`$.

The feasible lift before (3) has finitely many vertices. At the uniform law all its vertices with $`D\ne P`$ lose strictly on the first term. Choose one positive $`\eta`$ retaining these strict gaps, simultaneously for all the finitely many matchings. The whole fiber at $`D=P`$ ties exactly. Hence this fiber projects onto the **whole** winning face. This persists on a relative neighborhood of the uniform law in the tight simplex. It also proves that after sufficiently small perturbations towards arbitrary triple laws, no other lift vertex wins. This step accounts for all fractional choices in (2).

In image coordinates each such face is a pyramid on a $`\binom m2`$-dimensional cube, with apex $`w=0`$ and base $`w=1`$. The contact statement is local. It need not persist uniformly up to the boundary of the tight simplex.
## 3. All apex edges are needed locally

At any law $`\mu`$ in that neighborhood let $`\rho`$ vary over distributions on triples on three distinct matching pairs. A triple contributes the three products of its signs to the three respective pair-of-pair coordinates. Write $`\theta`$ for the mean of these vectors. On $`(1-\epsilon)\mu+\epsilon\rho`$, after removing the common first term of (3), the optimal value divided by $`\epsilon\eta`$ is

```math
   \max_{0\le w\le1,\ |u_{ab}|\le w}
    \left(\sum_{a\lt b}\theta_{ab}u_{ab}-w/2\right)
       =\max(0,\|\theta\|_1-1/2).                                    \qquad (4)
```

The attainable vectors include the entire unit ball of the $`\ell_1`$ norm. For either signed unit vector at $ab$, fix the two signs giving that product and vary the sign in any third pair with equal weights. Thus every full sign pattern occurs on a relatively open piece of the boundary $`\|\theta\|_1=1/2`$ with no zero coordinate. The entire corresponding apex edge is optimal there. Either side gives its two different endpoints. The changes occur inside the actual row family with one common arbitrarily small $`\epsilon\gt0`$. The fan has at least the stated number of required distinct comparison hyperplanes, since the relative open pieces cannot be covered by finitely many different hyperplanes.

### A fixed polynomial list of spaces cannot explain these directions

Use the vector of the edge from the apex to a uniformly random base corner, in a uniformly random matching. Fix a linear space $U$ of codimension $h$ in the $`\binom N2`$ readings and let $R$ be the map to the quotient by $U$. Let $`e_{ab}`$ here denote the physical unordered-edge unit vector. For two matched pairs $`(a,b),(c,d)`$, the corresponding random sign multiplies, up to orientation and common scale,

```math
                  v=e_{ac}-e_{ad}-e_{bc}+e_{bd}.                     \qquad (5)
```

Conditional on the matching these signs are independent. If the $Rv$ span dimension $l$, the probability of lying in $U$ is at most $`2^{-l}`$. Fixing the remaining signs leaves at most one solution for any $l$ independent ones. This works for the constant part of the edge as well.

For $`h\ge64N`$, expose $`t=\lfloor h/(16N)\rfloor`$ disjoint quadruples successively in a random ordering, pairing the first two and last two in each. Complete the matching uniformly. Record one contrast (5) per quadruple. After $`j\lt t`$ draws, deleting the $`4j`$ used labels loses at most $`4jN`$ dimensions of the quotient span and passing modulo the earlier contrasts loses at most $j$ more. Fix any two distinct remaining labels $b,d$. The vectors (5) over distinct available $a,c$ outside $`\{b,d\}`$ span all remaining edge coordinates modulo the edges incident to $b$ or $d$. Hence even in the current quotient their span has dimension at least

```math
                    h-4jN-j-2N\ge h/2 .
```

At least $`h/2`$ choices of $`(a,c)`$ therefore increase the recorded rank. Its probability of increasing conditionally is at least $`h/(2N^2)`$. Each draw contracts the expected value of two to the negative recorded rank by a factor at most $`1-h/(4N^2)`$. Consequently

```math
 \Pr(\text{edge direction lies in }U)
   \le \mathbb E\,2^{-l}
   \le \exp\left(-h^2/(128N^3)\right).
```

A union bound gives the asserted covering requirement. This is stronger than the necessary near-full-space estimate of [spaces, equation (1)](spaces.md#result) at `453ad2b8d287b9a6cea62667c75ff877b255fb41` for polynomially many spaces.

## 4. The hidden rank is present

Take $`N=6l`$, with $l$ a power of two. Use the three banks of $l$ positive and $l$ negative labels each in [the signed graph calculation](spaces.md#a-consequence-after-projection). Pair the $Y$ literals by position. For each signed cyclic shift matching $Z$ to $X$, pair each $Z$ literal with its opposite in $X$ under that shift. This is a perfect matching. No opposite pair internal to $X$ or $Z$ is needed. In the cross space $W$ of that proof, opposite-row identities give exactly $`V=P^jU`$, where here $P$ denotes its signed shift. Indeed equality uses each newly matched pair and any $Y$ label. Conversely the relations make the two rows negatives, so every tight triple has reading zero.

By section 2 the matching faces realize the entire vanishing spaces, so the graphs are present with **zero** dimension deficit. The active-index count in [spaces](spaces.md#a-consequence-after-projection), itself from [SWITCH](../om-switch/intersections.md#3-intersecting-the-actual-row-sets) at `8a3ab0c9cbda7b7aab9a5485105c301ad301b9f8`, now gives

```math
           l^6\le a\big(l^3+l(l-1)H\big).
```

Here $H$ can be the maximum rank on a pairwise overlap of the linear dependencies between lifted changes that have zero edge readings. This uses only the geometry of this particular body. It assumes nothing about its joint width.

## 5. The missing cost on this projection

In (4) restrict to triples consisting of three positive representatives only. Then $`\theta\ge0`$ and $`\|\theta\|_1=3`$. The **same** corner $`w=1`$, all $`u_{ab}=1`$, maximizes throughout, with ties allowed. The words assigning complementary bits within every matched pair and turning the core off were tight on the whole anchor. In mode $`(0,1)`$ the residual losses are exactly $`\epsilon`$ times the monochromatic triple tests at that common vertex. The [rectangle count](walls.md#the-cubic-charge) with positive representatives alone requires $`b\ge(2/5)\binom m3`$. For a fixed core and these $N$ labels, taking every pure triple coefficient and using the lift slacks for every deficit gives the matching upper order at all vertices.

**Fixed singles and arbitrarily small changes.** There is a version with only a few atom weights changed per row. For a moving triple $e$ choose a tight triple $f$. Pair up their set differences. For each replacement $`a\mapsto b`$ choose a matched pair $L$ disjoint from $`\{a,b\}`$. The signed law
$`\beta_e=\delta_f+\sum(\delta_{L\cup\{b\}}-\delta_{L\cup\{a\}})`$
has mass one, exactly the singles of $e$, and uses only tight triples. Use $`\mu+\epsilon(\delta_e-\beta_e)`$, changing at most eight weights. One sufficiently small $`\epsilon\gt0`$ keeps all rows nonnegative and all earlier strict gaps. All the moving signs and targets just computed remain unchanged on the face and selected words. Take their convex hull for (4). In the tight simplex every two distinct edges have different occurrence lists. For two cross edges this follows by taking one endpoint's matched pair and the other endpoint as the third label, or interchanging the endpoints. A matching edge occurs more often than any cross edge. Distinct matching edges occur on disjoint lists. Thus choose $`\mu`$ near uniform with all pair frequencies distinct. All the perturbed rows keep that same strict order.

To work arbitrarily near either parity law of [walls, section 1](walls.md#1-keep-the-anchor-and-the-moving-triples-separate), mix in a common positive fraction of this entire test on disjoint labels and let the fraction tend to zero. The projection uses only the $N$ moving labels, so the support and losses scale exactly. The parity pairs can have the fixed opposite colors specified there. The strict pair order is on the moving labels.

Even adding an arbitrary second body whose support on this last positive-representative simplex has a polynomial list of walls still costs cubic width. Fix the common corner of (3), add each new vertex to it and interpolate in the actual sum. The old corner contributes zero deficit, leaving exactly the hypothesis of [walls](walls.md) on the smaller triple family. The corresponding [subspace test](spaces.md) also applies, since each correction $`\beta_e`$ can here be made **affine in the singleton readings**. Fix a reference label $o$ and for each $b$ choose once a signed tight difference with singles $`e_b-e_o`$ by the matched-pair insertion. Add the differences for the members of $e$ and subtract those for $f$.

The [earlier signed-shift control](../om-switch/control.md) at `df6e7ee6b5e9cfcda98254dabf6634ff8b07ec04` gives a smaller list of prescribed shifts throughout each tight simplex. The present faces range over all perfect matchings and have genuine exponential families of switching edges, with contact proved near their uniform laws. Neither statement substitutes for the other. The projection here fails decisively even on those neighborhoods. The remaining question is whether a different projection can avoid the common optimum on the residual triple laws while paying the same fixed columns on all losing and fractional choices.
