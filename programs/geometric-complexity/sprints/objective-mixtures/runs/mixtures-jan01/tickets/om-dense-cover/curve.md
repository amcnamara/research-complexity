# Full direction span on every segment at linear cost in the edge dimension

DENSE · [faces](../../../../../../OBLIGATIONS.md). Author adverse control for [the local direction test](local.md) at `4d579fd7cc2a31a412c7aaa531abd344ad4290df`. Use only [the direct physical triangle prices](order.md#1-prices-and-contacts) with the given winner. Let $`p=\binom N2`$ and number the physical edges from one to $p$.

**Theorem.** A single body of cost at most $`p+O(\log N)`$ has the following properties for all sufficiently large $N$.

* Every vertex of a closed optimizer cell is an original price or lies on a segment between two original prices. No two pure prices share a winner.
* On **every** segment between two pure prices, genuine changes of slope at interior cell vertices have edge directions spanning all of $`\mathbb R^p`$. Each such edge is also exposed at prices with positive and strictly ordered physical pair frequencies.
* Yet the actual contact count is $`\Theta(N^3)`$, even using singleton-preserving changes of four atoms. In particular a low count of pure contacts and maximal span along every segment together are insufficient.

Every switching face on such a segment has dimension one. This example fails the [sharper face and persistence tests](local.md#5-deductions-and-scope). It rules out paying superlinear cost for the aggregate dimension along one segment, or adding these dimensions across segments without charging their reuse.

## 1. One parabola with additional coordinates

Put $`B=4N^3`$ and $`a_i=i+B i^2+B^2 i^3`$ for label $`1\le i\le N`$. Define the array $L$ by $`L_{ij}=2p(a_i+a_j)`$. On a pure triple its reading is $`4p`$ times the sum of the three $a$ values. These sums are distinct. The three digits give the first three power sums with no carries, hence the three elementary symmetric polynomials by expanding the square and cube of the first sum. They determine the multiset as roots of the monic cubic. Thus every pure reading is a multiple of $`4p`$, with the entire range bounded by a polynomial in $N$.

Let $u$ have every entry $`1/3`$, so $`u\cdot W=1`$ for every legal price $W$. Let $`e_1,\ldots,e_p`$ be the coordinate vectors and set $`e_0=0`$. Take an integer $`k=O(\log N)`$ so $`K=p\,2^k`$ exceeds every pure reading by at least two. For $`0\le j\le K`$ write $`r=j\bmod 2p`$ and put

```math
         v_j=e_{\min(r,2p-r)},\qquad
         q_j=2jL-j^2 u+\rho v_j,\qquad \rho=1/8 .                    \qquad (1)
```

Use $`R=\mathrm{conv}\{q_j:0\le j\le K\}`$. Its lift starts with the simplex of convex combinations of $`(j,j^2,v_j)`$ for $`0\le j\le p`$, at cost $`p+1`$. From the convex hull through $m$, where $m$ is $p$ times a power of two, one step to $`2m`$ takes

```math
                 (x,y,v)\ \longmapsto\ (x+t,y+2mt,v),
                  \qquad 0\le t\le2(m-x).                            \qquad (2)
```

At the second endpoint the projection at each old integer state is $`(2m-j,(2m-j)^2,v_j)`$. The period and reversal symmetry give $`v_{2m-j}=v_j`$ exactly. For an arbitrary old point the output is on the segment between that point and its affine reflection. Conversely all old and reflected vertices occur, and the projected set is convex. This proves exactness for every fractional choice at every step. After $k$ steps project by (1). The cost is $`p+1+2k`$.

The planar reflection is the method of [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1](https://arxiv.org/pdf/1401.8138#page=3), [journal](https://doi.org/10.1007/s00454-015-9682-1), related to [Kaibel and Pashkovich, Corollary 1](https://arxiv.org/pdf/1011.3597#page=5). The added coordinates follow the reflected order in the same lift. This is what produces $p$ independent directions even though adjacent states of the planar curve alone give only a plane.

## 2. The actual switching faces

For $`x=L\cdot W`$, the score difference of two successive states is

```math
 d_j\cdot W=2x-(2j+1)+\rho(v_{j+1}-v_j)\cdot W,
                   \qquad d_j=q_{j+1}-q_j .                          \qquad (3)
```

Each perturbation has magnitude at most $`1/8`$ because the physical pair frequencies lie in $`[0,1]`$. These successive differences strictly decrease in $j$ for every legal price, so a zero difference exposes exactly the two adjacent states. They are distinct since (3) has both signs at the endpoints of any segment across this threshold. The corresponding maximizing face is an edge of $R$. At an integer $x$ there is just one maximizing state, indexed by $x$. This proves the assertion about pure winners, using also the spacing of their readings.

The only possible cuts of the price hull are the hyperplanes $`d_j\cdot W=0`$. No two meet in that hull. A vertex of a cell which is not an original price must lie on a price edge. Otherwise the minimal face of the price hull containing it has dimension at least two, and one could move in both directions inside that face while retaining the one possible active cut. Every price edge joins two pure triples. Conversely every segment between pure triples is an edge as in [the segment argument](segments.md). An interior threshold crossing on such an edge is a vertex of the closed cells of the adjacent states.

## 3. Full span on every segment

Take two different pure prices with readings $`x_0\lt x_1`$. For every integer $`x_0\le j\lt x_1`$, (3) is strictly negative at the first price and strictly positive at the second. In particular the segment sees at least two complete periods of differences. The span contains $u$ by $`d_{j+2p}-d_j=-4p u`$. It then contains $L$ by summing one complete period in (3), since the changes in $v$ telescope. Equation (3) now gives all increments $`e_{i+1}-e_i`$ for $`0\le i\lt p`$, spanning all $p$ coordinates. These are actual edge directions, regardless of nonunique lifted preimages.

For each of these hyperplanes the two strict signs also occur on positive laws on **all** triples by small perturbation. The hyperplane thus meets the relative interior of the price hull, whose affine span is $`u\cdot W=1`$ by [the triangle span calculation](cells.md#1-what-a-pure-subdivision-buys). No such section is contained in an equality of two physical frequencies. Indeed this would force $`d_j`$ to be proportional to a difference of two coordinate vectors. Every entry of $`2L-(2j+1)u`$ has magnitude at least $`1/3`$, because after multiplication by three it is an odd integer. The perturbation in (3) cannot make any entry zero. A generic point of the section therefore has all pair frequencies positive and distinct. The same two adjacent states win there.

## 4. All patterns still occur together

Keep three labels for one pure anchor. Give two of them opposite constants. Use one matched pair of opposite literals for each of $`m=\lfloor(N-3)/2\rfloor`$ bits on the other labels and ignore a spare label. At the anchor the maximum is strict. It remains strict with the same state on a sufficiently small positive mixture with the uniform law on all outside matched triples.

For each signed pattern use the [four-atom change](order.md#5-two-copies-suffice-to-restore-a-cubic-count) on that outside law. The two decremented matched atoms are present. All the laws preserve the singleton readings and retain the same unique winner for one sufficiently small common step. Thus $`4\binom m3`$ different patterns share one point even with no commonality at distinct pure prices. This experiment also explains why the proof of [the local requirement](local.md#3-an-actual-crossing-edge-with-both-contacts) uses an edge tied on a **whole tight list**. No difference in (3) vanishes at even one pure price. Having individual crossings throughout the price hull cannot replace that additional incidence.
