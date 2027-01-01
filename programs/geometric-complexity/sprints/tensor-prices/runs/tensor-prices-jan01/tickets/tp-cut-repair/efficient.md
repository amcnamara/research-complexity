# A repair can require new variables even on a nearly optimal input

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Use the [fixed cone requirement](guards.md#fixed-cone-requirement) at `529207bdf758af98c31ecf78b1581a59fb29e9a7`. The [first dimension example](dimension.md#a-necessary-resource) at `28c20af7c5802beb245f7cf472ea88d27a50a5ee` paid for a large list of legal masks. Here the input and repair can both be supplied within a vanishing fraction of the optimal exact price. Every forbidden contact used for the count exposes a whole face of dimension proportional to $D$.

## Result

Write $B=B(n)$ for the [optimal exact price](../../../../TRANSFER.md#1-the-actual-table), $`d=\binom{3r}2`$, $`\ell=\lfloor(d-2)/4\rfloor=\Theta(D)`$ and $`T=B/\ell`$. The [reviewed list count](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-lists/review.md#the-two-charges-and-the-uniform-alternative) at `f93e0499e457245ce8f06b39f814b6ff76da0dd2` gives $`T=\Omega(\log D)`$. No upper rate for $B$ is needed.

At every sufficiently large size there is one fixed pair $P,C$ satisfying [condition (3)](../tp-cut-ever/ever.md#same-size-geometric-criterion) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2`. The minimum input costs satisfy $a+b=B+o(B)$, and we supply specific lifts within that bound. There is a face $F$ of $P$ over which the supplied physical lift has **no extra dimensions**. The following statements hold.

1. Every repair lift with $O(B)$ inequalities requires at least $`(1/2-o(1))\ell`$ additional dimensions, already over the face $F$. This includes arbitrary redesigned lifts of arbitrary repairs. For a repair $R$ and lift $L$ with affine map $`\pi`$, the local count is
   $`h_F=\dim(L\cap\pi^{-1}(F))-\dim(R\cap F)`$.
   It is at most $`\dim L-\dim R`$ by restricting the kernel on direction spaces.
2. In particular, keep the supplied physical lift and its output map. Allow arbitrary added linear inequalities and equations, with $k$ new real variables and arbitrary coefficients on old and new variables. If the resulting projection is a repair, $O(B)$ total inequalities require $`k\ge(1/2-o(1))\ell`$. **Adding $`\lceil\ell/2\rceil-1`$ variables suffices** with total cost $B+o(B)$ including the cone.
3. Under a polynomial inequality budget in $n,a+b$, the sharp order for the number of variables added to this supplied lift is
   $`\Theta(\ell\log T/\log B)`$.
   The same lower bound applies to $`h_F`$ in any repair lift. In particular, arbitrary cuts in the supplied lift without new variables cannot give polynomial relative cost.

These are restrictions on possible size proofs. This family **admits** linear cost when the lift dimension is unrestricted. It gives no larger lower bound on $B$ and leaves the universal fixed-pair question open. The choice of a starting minimizer is existential.

## One common vertex on both sides of a wall

Start with any exact witness in pair coordinates, a polytope $Q$ with a lifted cone $`C_0`$ covering its genuine support graph, above its support everywhere, and with **all** graph contacts in the word cone $W$. An exact witness of total cost $B$ supplies this by the [row equations](../tp-cut-ever/ever.md#same-size-geometric-criterion), including every vertex and the zero word. Physical realization uses the negative pair section.

Let $`p=y_{12}`$, $e$ its coefficient vector, $m$ mass. Choose $c$ generic in the relative interior of the genuine face $p=0$. By the [pair span](../tp-cut-visible/cone.md#a-price-exposing-at-most-one-edge) at `eb0da87baa87f1834d36e2746b42002511834e83` this face spans $p=0$ linearly. Avoiding all vertex comparison hyperplanes that do not contain it makes the maximizing face of $Q$ at $c$ either a point $`v_*`$ or a segment $`[v_*-\lambda e,v_*]`$, $`\lambda\gt0`$. In the second case use just one cut, with $`\epsilon\gt0`$ small,

```math
       (c-\epsilon e)^\top v\le(c-\epsilon e)^\top v_* .
```

Call the resulting body $`Q_*`$, leaving it unchanged in the point case. Every old vertex except the lower endpoint survives by finiteness, and that endpoint is weakly dominated by $`v_*`$ on all genuine prices. Support on the whole genuine set is preserved, even where the removed endpoint was tied. On the old maximizing segment only $`v_*`$ remains. Thus $`v_*`$ wins uniquely throughout an ambient neighborhood of $c$, including prices with $`p\lt0`$. A graph contact of $`Q_*`$ in $`C_0`$ must also be a graph contact of $Q$, so the same cone works for $`Q_*`$.

We can also pin the old lift over $`v_*`$ at cost one. Use its inequality slacks as coordinates. Equal slacks imply equal physical output since a direction fixing all slacks and equations is lineality, and the output is bounded. Thus the output is affine in the slacks on their affine hull. Pick a preimage $`z_*`$ of $`v_*`$ of smallest support. Among preimages in this fiber it is the only one zero on $`I=\{i:z_{*,i}=0\}`$. Otherwise move from $`z_*`$ along the difference of two such preimages, choosing a sign that decreases some positive coordinate, until another coordinate hits zero. All affine equations and nonnegativity persist, contradicting minimality. Add

```math
         \sum_{i\in I} z_i\le K(c^\top v_*-c^\top v).
```

Choose one lift point over every other vertex of $`Q_*`$. All their right-hand deficits are strictly positive, so some finite $K$ keeps them all. The projection is unchanged. This also handles an originally unbounded fiber.

## The blocks and the common face

Take any integer $`q\ge2`$. Use $`4\ell`$ readings $`(u_i,v_i,w_i,z_i)`$ independent with $m,p$. Here $`v_i`$ is a scalar reading and $`z_i`$ is unrelated to the old lift slacks. Choose them to vanish at $c$ and at a fixed direction $`b_0`$ with $`m(b_0)=0,p(b_0)=1`$. Complete to a basis with the same vanishing rule for unused readings. Multiply the block readings by a large common scale. At $m=1,p=0$ and unused readings zero, every prescribed bounded box of block values then occurs at genuine prices close to $c$. Indeed the displacement from $c$ lies in $m=p=0$ and tends uniformly to zero. At $`m=1,p=-\theta(2\ell+2)`$, for sufficiently small $`\theta\gt0`$, the same box still lies in the open region where $`v_*`$ is uniquely optimal for $`Q_*`$. The further displacement is just $`-\theta(2\ell+2)b_0`$. Choose the scale and $`\theta`$ for all prices below together.

Write a linear form also for its coefficient vector. In block $i$ take the sum $`G_i`$ of three hulls with lists

```math
 \begin{aligned}
 A_{ij}&=2j u_i-j^2 w_i,\qquad B_{ij}=2j v_i-j^2 w_i
                            \quad(1\le j\le 2q+1),\\[0pt]
 \Delta_i&=\{u_i-v_i,\ v_i-u_i,\ w_i-z_i\}.
 \end{aligned}
```

The first two lists are separate. The last list gives the vertices of one triangle. Put

```math
     g=-p/\theta-m-\sum_i z_i,\qquad
     G=[0,g]+\sum_iG_i,\qquad P=Q_*+G .
```

The blocks and interval form a direct product in their linear span. Each block has $`O(q^2)`$ faces, so we may use a **direct** description. Each parabolic list has just $O(q)$ maximizing faces since it is a plane polygon, the triangle has seven nonempty faces, and every exposed face of a sum is a sum of exposed faces. The resulting lift has just the old coordinates, block points and the interval coefficient.

At the stated negative $p$ with all blocks zero, the guard $g$ reads $`2\ell+1`$. We have the exposed face

```math
                          F=v_*+g+\sum_iG_i .
```

Every lift preimage over $F$ must have old point $`v_*`$ and the upper guard endpoint. Its old slacks are pinned and its block points are uniquely determined by the physical output. These preimages depend affinely on that output. Hence retaining this supplied lift and adding $k$ variables always gives $`h_F\le k`$ whenever a repair is obtained.

## Strict winners and entire excluded faces

For $`\sigma,\tau\in[q]^\ell`$, $`\sigma\ne\tau`$, let $`s_i`$ be the sign of $`\sigma_i-\tau_i`$ when nonzero and otherwise the sign of the lexicographic comparison of the two strings. Interchanging strings reverses every $`s_i`$. Define

```math
 \begin{aligned}
 d_{\sigma\tau} &= v_*+g+
       \sum_i(A_{i,2\sigma_i}+B_{i,2\tau_i}+s_i(u_i-v_i)),\\[0pt]
 d_{\sigma\sigma} &= v_*+g+\sum_i(A_{i,2\sigma_i}+B_{i,2\sigma_i}),\\[0pt]
 F_\sigma &= d_{\sigma\sigma}
               +\sum_i[-(u_i-v_i),u_i-v_i].
 \end{aligned}
```

All these sets and points belong to $F$. Each off-diagonal point wins **uniquely** at a genuine law. Use $p=0$, $m=1$, $`M=4\ell+10`$, and the readings

```math
 (u_i,v_i,w_i,z_i)=
 \begin{cases}
 (8\sigma_i+s_i,8\tau_i,4,4)&\sigma_i=\tau_i,\\[0pt]
 (2\sigma_iM,2\tau_iM,M,-4\ell-2)&\sigma_i\ne\tau_i .
 \end{cases}
```

The closest labels to $`u_i/w_i,v_i/w_i`$ are uniquely the required even labels. The triangle scores have $`|u_i-v_i|\gt w_i-z_i`$ and the required orientation wins strictly. Since at least one block differs, $`\sum_i z_i\le-6`$. The guard and the prior vertex both win strictly.

No point of $`F_\sigma`$ can win at a genuine law, even in a tie. Take its displayed decomposition and suppose it wins. At a matching label $`j=2\sigma_i`$ the neighboring labels $j-1,j+1$ are both available. Comparison gives

```math
  (j-1/2)w_i\le u_i,v_i\le(j+1/2)w_i .
```

Thus $`|u_i-v_i|\le w_i`$. Some orientation endpoint must be maximal, hence $`w_i-z_i\le |u_i-v_i|`$, giving $`z_i\ge0`$ in every block. Selection of the guard is impossible at $`m=1,p\ge0`$. This uses the displayed decomposition even when other decompositions exist.

## One cone

The first summand $`C_a`$ uses the sum of heights from $`C_0`$ and the support epigraph of $G$ at the **same** price. It covers the genuine graph of $P$ and any graph contact in $`C_a`$ has $`y\in W`$. In a second cone $`C_b`$ set unused readings to zero and require

```math
 \begin{aligned}
 m&\ge0,\quad p=-\theta(2\ell+2)m,\quad
    w_i=m,\quad z_i=2m,\quad 2m\le u_i=v_i\le 2q m,\\[0pt]
 t&\ge y^\top v_*+m+2\sum_i H_i,\\[0pt]
 H_i&\ge(4j+2)u_i-4j(j+1)m\qquad(1\le j\lt q).
 \end{aligned}
```

Project away the auxiliary $`H_i`$. At mass one the old vertex wins uniquely, the guard scores one and the triangle contributes zero, tying its two orientations. Each parabolic list has value at most $`u_i^2`$. The minimum $`H_i`$ interpolates the squares at successive even labels, strictly above $`u_i^2`$ between those labels. Thus $`C_b`$ lies in the epigraph of $P$ with nonzero graph contacts precisely on the rays of the even tuples. At $`u_i=2\sigma_i`$ the **full** maximizing face is $`F_\sigma`$ of dimension $`\ell`$. At zero mass only zero price and nonnegative heights are possible.

Now fix $`C=C_a+C_b`$, adding prices as well as heights. A contact for this cone requires each maximizing point to be tight in both summands, since their nonnegative gaps add to zero. Every contact outside $W$ requires a nonzero contribution from $`C_b`$, so its full face is contained in one $`F_\sigma`$. Conversely each $`F_\sigma`$ occurs at a contact outside $W$, since the pair word reads $`p\lt0`$. This verifies the mixed condition simultaneously. The excluded union is exactly $`\bigcup_\sigma F_\sigma`$.

## Counting and attaining the extra variables

Every repair $R$ contains all $`d_{\sigma\tau}`$ for $`\sigma\ne\tau`$ and misses all $`F_\sigma`$. Put $`R_F=R\cap F`$. Reversal of orientations gives

```math
       d_{\sigma\sigma}+d_{\tau\tau}
                      =d_{\sigma\tau}+d_{\tau\sigma}.
```

Each omitted center is in the affine hull of $`R_F`$. For three distinct strings add the two equalities involving the given center and subtract the third, then divide by two. No affine inequality valid for $`R_F`$ can exclude two centers, since their midpoint belongs to $`R_F`$. Hence $`R_F`$ needs at least $`q^\ell`$ relative facets. In fact the faces $`F_\sigma`$ are disjoint since their block coefficients on $`w_i`$ determine the labels. In a lift with $`M_0`$ inequalities restrict to the preimage of $F$ by an equation. By [the projection count (7)](dimension.md#every-admissible-output-needs-exponentially-many-facets),

```math
                   q^\ell\le\sum_{i=1}^{1+h_F}\binom{M_0}i .          \qquad (9)
```

For the upper bound let $`D_i(j)`$ be the deficit of the variable block point at $`u_i=v_i=2j`$, $`w_i=1,z_i=2`$, against $`8j^2`$. On an endpoint sum using labels $`a',b'`$ this is
$`(2j-a')^2+(2j-b')^2`$ plus one if the third triangle point was used. On the whole block it is nonnegative and vanishes precisely on the oriented interval at those matching labels. Partition the blocks into $s$ groups $I$ of size at most $l$. As in [the grouped cuts (8)](dimension.md#upper-bound-with-a-limited-number-of-additional-variables), require

```math
        \sum_I c_I=\alpha,\qquad
        0\le c_I\le\sum_{i\in I}D_i(\sigma_i)
                  \quad(\sigma\in[q]^I),
```

where $`\alpha`$ is the upper guard coefficient. This takes $s-1$ new variables by substitution and at most $`s(1+q^l)`$ new inequalities. Every vertex of $G$ with $`\alpha=0`$ survives. With $`\alpha=1`$, unless all blocks lie in matching intervals, some block vertex has every deficit at least one, so its group can receive the full coefficient. If all blocks match, the corresponding guard and block choices cannot maximize at a genuine price by the neighbor argument. Thus support is unchanged. Every lift over an excluded face is pinned to the displayed decomposition at the level of blocks by membership in $F$. All group coefficients would be zero while $`\alpha=1`$. This excludes the entire face. The [one-scale argument](guards.md#fixed-cone-requirement) pays **all** words and vertices of the new body, including ties and losers after one finite dilation, at width at most $b$ on this same $C$.

## Costs near the optimum

Take $`q=\lfloor\sqrt T/\log T\rfloor`$ for sufficiently large sizes. Then $`\log q\sim(\log T)/2`$ and $`\ell q^2=o(B)`$. The old body with at most two extra inequalities and $G$ cost at most the old physical price plus $`O(\ell q^2)`$. The first cone uses the old cone and the epigraph of $G$. The second costs $`O(\ell q)`$, and their sum needs only equations to combine them. Total supplied cost is at most $B+o(B)$.

Even using minimum costs of this fixed pair gives $`B\le a+b+O(\ell q)`$. Indeed $`C_b`$ alone covers a contact for each excluded face and every nonzero point in it is strict against all legal winners. Apply [the strict-cone upper construction (2)](separator.md#general-charge) at `90edaef9c8d7aaa0a7ea29ef51bb10fa92e41ab5` directly to $`P,C_b`$, then use the whole $C$ for payment. Thus the estimate for $a+b$ is two-sided. It does not depend on padding any formulation.

More generally for a budget scale $`N\ge B`$ take $`M_0=O(N)`$ and write $`s=1+h_F`$. For $`s\le\ell`$ we have $`M_0\ge\ell\log_2 q`$ by (9), so the binomial bound yields, for $`x=s/\ell`$,

```math
              \log q\le x\log(N/\ell)+O(1).
```

Here $`x\log(1/x)`$ is bounded on $(0,1]$. This gives
$`s\ge(1-o(1))\ell\log q/\log(N/\ell)`$
uniformly, also trivial for $`s\gt\ell`$. At $N=B$ the lower bound is $`(1/2-o(1))\ell`$. With $l=2$ the grouped construction gives $`\lceil\ell/2\rceil`$ groups at extra cost $o(B)$, proving the first two assertions. For $`N=B^2`$ use
$`l=\max(1,\lfloor\log(N/\ell)/(2\log q)\rfloor)`$.
Then $`\lceil\ell/l\rceil=O(1+\ell\log T/\log B)`$ and the cost is polynomial. For any fixed polynomial budget the lower bound has the matching order, since $`\log(n+a+b)=\Theta(\log B)`$ and $`\ell\log T/\log B`$ tends to infinity. The latter follows by splitting at $`T=\ell`$.

## Unrestricted lifts at larger alphabets

One can force $`h_F=\Omega(B)`$ at $O(B)$ cost if the supplied physical lift is also allowed to have many extra dimensions on $F$. Use $`q=2^{\lceil T\rceil}`$, keeping the same $`Q_*`$ and choosing the scale of the readings for this new finite box. The cost is now $`a+b=\Theta(B)`$.

For the upper bound, a polygon on consecutive integer squares has a lift with $`O(\log q)`$ inequalities by [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1, pp. 3–4](https://arxiv.org/pdf/1401.8138#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)). Explicitly, to build the hull for labels $`0,\ldots,k`$ start from $`(a',b')`$ in the hull through $`\lfloor k/2\rfloor`$, take $`0\le t'\le k-2a'`$ and map to $`(a'+t',b'+kt')`$. The endpoints give the old and reflected lists, hence convexity and iteration prove the bound. Translations and dilations of labels give affine images. This pays both parabolic lists and also the chord epigraph in $`C_b`$, using the even polygon with an upward ray and homogenization. Thus $`G,C_b`$ each cost $`O(\ell\log q)=O(B)`$. The strict-cone upper construction again supplies an unrestricted repair at $O(B)$. Its additional dimension can be taken $O(B)$ using slack coordinates.

For the lower bound, distinct exposed faces of $P$ have distinct lift preimages specified by subsets of active inequalities. The $`q^\ell`$ disjoint exposed faces therefore give $`a\ge\ell\log_2 q\ge B`$. Also (9) forces $`h_F=\Omega(B)`$ for any $O(B)$-inequality repair. Otherwise along a subsequence $s=o(B)$, the logarithm of the sum is at most $`s\log(eM_0/s)=o(B)`$. At polynomial cost (9) still gives $`h_F=\Omega(B/\log B)`$. In this large alphabet regime even the input contains many vertices on $F$. These bounds concern absolute lift dimension. The earlier choice with a direct description on $F$ is the one that separates adding cuts from adding variables.

## Checks and limits

The old [boundary polygon](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/parity.md#2-the-reflected-polygon) at `2302f5228603fa7871c75c95fc9c7bd1cfa58e65` uses reflection and an exposed old face. The [threshold calculation](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md#3-paying-the-negative-body) at `18c5ee4c42549440eb9ad71603465ca2408e01bf` uses the same polygon recursion. The argument here needs a common old vertex on both sides of the pair wall, a lift pinned over it and one cone exposing all the forbidden faces. The count in (9) uses [the earlier comparison and search](dimension.md#comparison-and-verification). For the polygon I checked the primary lemma, the shared semantic indexes and references and citations under the arXiv and journal identifiers. The S2AG CS snapshot of 10 November 2026 returned two citing records, OpenAlex through 30 December 2026 returned twelve, and the checked local reference lists were empty. The [coverage gaps](separator.md#comparisons-and-replay) remain. Priority and independent review are open.

[Truncate.lean](Truncate.lean) checks the replacement of a dominated maximizing endpoint, strict exposure after the tilt, the single slack cap given the exposing zeros, the common component at equality, the matched-label triangle comparison with ties and the three-string center identity. Six trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](faces.py) use $r=6$ and a smaller list of blocks, with payload pairs on ten labels and six fillers. They test 30,378 prices including strict exposures by actual mask mixtures, bad directions, a prior square switching at the wall, 9,342 endpoint deficits and the chord test. The general position choice, lift and face geometry, asymptotic bounds and common payment remain hand proofs.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
python3 -B "$d/faces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Truncate.lean")
```
