# Lower bounds by removing mass inside each parity class

Independent CHECK of the two lower orders in [the assigned comparison](https://github.com/amcnamara/research-complexity/blob/77dfa8d7162dc0c30661dc85a6c04cb8dccb935a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-simplex/simplex.md) and [its transition](https://github.com/amcnamara/research-complexity/blob/77dfa8d7162dc0c30661dc85a6c04cb8dccb935a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-simplex/transition.md). I use fractional deletion in the product step, bound the two exceptional masks directly and obtain the endpoint bound from **opposite pairs**. The [replay](comparison.py) checks these operations with integers and rational numbers.

## A test that keeps every interaction

Take blocks of sizes $`r_i\ge0`$, with $`N=\sum_i r_i`$. Write $`\pi(x)`$ for the vector of block parities of negative counts. In the three-block problem choose either a single linear functional on the parity vector or the quotient by the line through $000$ and $111$. Call this map $L$, of rank $`d=1`$ or $`d=2`$, respectively. We also use the zero map with $`d=0`$ for one block. Define

```math
 B_j=\binom{j}{\lfloor j/2\rfloor},\quad B=\prod_i B_{r_i},\qquad
 H(j)=\max(1,j-1)^{d/2},\qquad M=B H(N).
```

For every center $c$, cap $`t\ge0`$ and unnormalized weight $`f=\exp(q)`$ with $q$ a real quadratic including a constant, I obtain

```math
 \underbrace{\sum_{\pi(x)=c}\min(f(x),t)}_{a}
 -\underbrace{\sum_{\pi(x)\ne c,\ L\pi(x)=Lc} f(x)}_{b}
 \le Mt . \qquad (A)
```

A class consists of labels having the same $L$ value. No distribution conditioned on a class is assumed to be a quadratic law.

## Why the cost of a product is bounded

First allow any finite labelled weights. Suppose the tests in (A) hold with coefficient $R$ for all centers and caps. In each class independently, call the weights balanced if no single label has more than half the class mass. Leave balanced classes intact. In an unbalanced class, let $j$ be the unique heavy label. Remove just its excess over the sum of all other label masses there, starting with the largest atoms and splitting the last if needed. The remaining weights are balanced. The **sum of fractions removed** in the class is at most $R$.

Indeed, let $u$ be the weight of the last atom touched and $`\alpha_x`$ the fraction removed from word $x$. At label $j$,

```math
 \min(f(x),u)=(1-\alpha_x)f(x)+\alpha_x u .
```

At ties this holds for any fraction. Summing and subtracting the unchanged other labels gives $`u\sum_x\alpha_x`$ in this class, bounded by $Ru$ with $`u\gt0`$. If the class is empty or tied at half, take all fractions zero.

Now combine two weighted sets by multiplying weights and adding their labels over the binary field. Fix the target sum $c$. For a left class $v$ the only right class charged, positively or negatively, is $`Lc+v`$. These rectangles are disjoint. Within a rectangle use removal fractions $`\alpha_x,\beta_y`$ and coefficients $R,V$. The part of the product with fraction $`1-\alpha_x\beta_y`$ is the sum of two nonnegative products

```math
 ((1-\alpha_x)f(x))g(y)+(\alpha_x f(x))((1-\beta_y)g(y)).
```

The first has a balanced left side, the second a balanced right side. Fixing a word on the other side specifies exactly one required label. In each product, uncapped mass on the target sum is therefore at most the mass on the other sums in this rectangle. In the clipped test, keep the full negative terms. For a hit of weight $z$, use

```math
 \min(z,t)\le(1-\alpha_x\beta_y)z+\alpha_x\beta_y t .
```

The two balanced contributions cancel against at most the available negative mass. The remaining positive bound is at most $`t\sum_{x,y}\alpha_x\beta_y\le tRV`$. Summing the $`2^d`$ rectangles gives coefficient $`2^dRV`$. Empty classes cause no problem. This factor cannot generally be dropped. On each side take one unit atom with the same representative in each class. Each coefficient is one, yet at zero target and unit cap all $`2^d`$ diagonal hits count and all other pairs lie in different classes.

## Squaring with a direct bound on exceptional masks

Induct on $N$, starting with the one-word system at zero sites. In $`a^2-b^2`$ retain the positive pairs and only the negative pairs with identical full parity vectors. This increases the expression weakly. Each remaining ordered pair has the form $`(x,x^E)`$ where $E$ flips an even number of signs in every block. There is exactly one such set per pair. For a proper nonempty $E$ bound a product of two clipped weights by the product clipped at $`t^2`$. Its paired score $`q(x)+q(x^E)`$ has no interaction crossing the cut. Each such monomial changes sign, as do the fields on $E$. The two remaining parts are separate quadratics, and their labels add to the original parity vector. This holds for arbitrary fields and all cross interactions.

Put $`e_i=|E\cap\text{block }i|`$, $`j=|E|`$ and $`W_E=\prod_i B_{e_i}B_{r_i-e_i}`$. The product bound and induction give a contribution at most

```math
 t^2 W_E\,2^d H(j) H(N-j)\le t^2 W_E H(N)^2 .
```

For these masks $`j\ge2`$ and $`N-j\ge1`$, hence $`(j-1)+\max(1,N-j-1)\le N-1`$. Apply twice the geometric mean bounded by the sum and raise to $d$. The case $`d=0`$ is equality. Also $`\sum_E W_E=B^2`$, including the empty and any allowed full mask. Count two ordered central subsets in each block by their symmetric difference. The first takes exactly half the difference and both share a central subset of its complement.

For each exceptional mask, bound the second clipped positive factor by $t$ and drop its entire negative contribution. This gives $ta$ without a recursion on the original size. There are $`k\in\{1,2\}`$ such masks for $`N\gt0`$, each with $`W_E=B`$. Thus

```math
 a^2-b^2\le (B^2-kB)H(N)^2 t^2 + kta
 \le (M^2-kM)t^2+kta .
```

If $`a\gt Mt`$, rearrangement gives
$`(a-Mt)^2+(2M-k)t(a-Mt)\le b^2`$.
Since $`M\ge1`$, (A) follows. For $`a\le Mt`$ it is immediate. This argument handles all small sizes and empty subblocks directly.

## One list and two charges for the same simplex

Let $`b_n=2^{-n}B_n`$. For three equal blocks every supported word has target mass $`t=2^{1-3n}`$. Apply (A) to the weighted labels of one list. Their probabilities enter the constant terms. Zero weights and limits follow by continuity of sums and minima. Subadditivity of the cap means the positive terms across labels cover at least the overlap of the mixture with the target on the chosen cell. Total overlap is at least $`1-\epsilon`$ and outside mass is at most $`\epsilon`$. Both concern the same whole-word TV.

* On $`D=\{000,001,010,100\}`$, use the total parity functional at $000$ and the corresponding coordinate functional at each unit vector. Each selected class meets $D$ only in its center $c$ and contains all outside cells except $`c+111`$. Each outside mass is charged three times. Rank one gives $`1-4\epsilon\le 8K b_n^3\sqrt{3n-1}`$.
* On the same list use the rank-two quotient, represented by $`L(z)=(z_1+z_3,z_2+z_3)`$. The class through $c$ consists of $c$ and $`c+111`$. These four partners exhaust the outside exactly once. Thus $`1-2\epsilon\le8K b_n^3(3n-1)`$. Its left side stays at least one half through the endpoint.
* The affine control $`\{000,011,101,110\}`$ specifies even total parity. Regard all $`3n`$ signs as one block and take rank zero. This gives $`1-2\epsilon\le 2K b_{3n}`$.

The elementary bound $`b_n=O(n^{-1/2})`$ follows from $`b_{2j}=\prod_{i=1}^j(1-1/(2i))\le (j+1)^{-1/2}`$ and $`b_{2j+1}\le b_{2j}`$. Taking the larger of the two simplex bounds gives at least half their sum. It follows that $`K=\Omega(\sqrt n+n(1/4-\epsilon))`$ uniformly on the requested interval and $`K=\Omega(\sqrt n)`$ on the affine control at TV $`1/100`$.

The counting and endpoint-mask steps use the [earlier direct induction](https://github.com/amcnamara/research-complexity/blob/25c4fde753344fcd173c3b4d536c6317efa3e761/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/induction.md). The removal argument adapts [the cutoff method](https://github.com/amcnamara/research-complexity/blob/da940943257207aec5d2839e593d6920dd0b27ca/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds/proof.md) to a separate half-mass test in each class.
