# How many pair readings can the winning faces ignore?

**Supervisor · mixtures-jan01 · [faces and slack](../../../../../OBLIGATIONS.md) · 1 January 2027.** Based on `10758aa8a3f886d01e8387ee9f67d2ea7f6eae02`. Work only with the [direct common-zero table](../../../MODEL.md), $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$ and $`d=\binom k2`$. For a random mask with indicator $`a`$ let $`M=\mathbb E aa^\top`$. Give the designer the diagonal of $`M`$, the whole matrix $`MW`$ for any fixed real $`k`$ by $`p`$ matrix $`W`$, and $`q`$ additional arbitrary fixed scalar linear readings of $`M`$. A fiber consists of all laws with equal values of these observations. There is no restriction on the real precision.

**Finding.** If a single negative point can win throughout each fiber, polynomial joint width requires nearly all projection directions even when the designer chooses them. With $`q=0`$ the number of independent directions, including the all-ones direction, must be at least $`k-\sqrt{2k}-o(1)`$. At the other extreme, every fixed positive fraction of directions left out already forces **exponential** width. The first conclusion uses the independently checked rank input. The second has an elementary proof which also prices short lists of winners.

Write $`b`$ for joint width, $`t=k-\mathrm{rank}[\mathbf1,W]`$ and $`m=k-t+q`$. Suppose each fiber admits at most $`L`$ points of the physical body meeting every maximizing face on that fiber. The points may vary between fibers. Any positive integer $`N\le 2r`$ satisfying the following condition can be used, when $`t\gt0`$.

```math
 N\le\max\left\{t-m,\ \left\lceil\frac{t^2}{t+2m}\right\rceil\right\}.
                                                                    \qquad (1)
```

For $`N\ge3`$ put $`h=N-2`$. Then on a single fiber

```math
 bL\ \ge\ \sum_{j=0}^{\min(h,r)}\binom hj 2^{-j}
       \ \ge\ (3/2)^h \big(1-(8/9)^{r-1}\big).                       \qquad (2)
```

In particular when $`2p+q+2\le r`$ the exponential rate is at least $`(9/4)^r`$ up to a constant. At $`L=1`$ this is sharp up to polynomial factors by [the singleton upper bound](2027-01-01-thresholds.md) with [the exact table estimate](../tickets/om-kernel-radial/parity.md). The latter table estimate was [independently checked](../tickets/om-check-partition/review.md) at `b92deb64da72a62a6992701a229eddcb60643f7e`. A body may ignore those extra observations. When $`p\le(1-\delta)k`$ for fixed $`\delta\gt0`$ and $`q=O(k)`$, (1) still gives $`N=\Omega_\delta(k)`$ with the implicit constant also depending on the linear budget.

[GLUE's two-basis bound](../tickets/om-glue/fiber.md) at `4f6187b95cd22cefb5a2e85ec5b94e7d43295898` gave an exponential bound through $`p\le(1/2-\delta)k`$ and exponent $`r`$ at small $`p`$. Here we take free entries of an invisible symmetric matrix, then use the larger truncated display of [the threshold comparison](2027-01-01-thresholds.md) and the weighted point count of [the cycle test](2027-01-01-cycle.md). Neither argument uses the external comparison systems.

## 1. Finding unconstrained edges

Let $`\mathcal K`$ be the vector space of symmetric matrices $`X`$ with zero diagonal, $`X\mathbf1=XW=0`$, and zero extra readings. Choose a $`k`$ by $`t`$ basis matrix $`Z`$ for the orthogonal complement of the columns of $`[\mathbf1,W]`$. Then $`X=Z S Z^\top`$ for a unique symmetric $`S`$ with the diagonal and extra equations imposed. Indeed the orthogonal projection onto the columns of $`Z`$ fixes $`X`$ on either side.

Make $`t`$ rows of $`Z`$ the identity by a basis change. The diagonal of $`S`$ must vanish. On its unordered pairs only $`k-t+q=m`$ equations remain, possibly dependent. Take pivot columns of this system and draw their edges on the $`t`$ labels. Any values on nonpivot coordinates extend to a solution, since those pivot columns span the image. An independent set in this graph therefore gives **all** pair entries on that set freely in $`\mathcal K`$.

Deleting one endpoint per pivot leaves at least $`t-m`$ labels. Also in a uniform ordering keep every vertex coming before all its neighbors. No adjacent vertices survive together. With degrees $`d_i`$ the expected number is $`\sum_i(1+d_i)^{-1}\ge t^2/(t+2m)`$ by Cauchy's inequality. This proves that some $`N`$ labels $`U`$ from (1) have the required surjection.

For **generic** measurements a different sufficient condition for this surjection on *every prescribed* $`N`$-set is

```math
                 \binom{t+1}2\ge k+q+\binom N2 .                       \qquad (3)
```

Here the $`p`$ columns with the constant are independent, $`t=k-1-p`$ and generic means outside a proper algebraic exceptional set. First take the rows of $`Z`$ without the sum constraint. The $`N`$ selected rows can be coordinate vectors. Their squares and symmetric products give $`\binom{N+1}2`$ independent linear functionals on $`S`$. Add the remaining rows with independent square functionals modulo this list. This is possible one at a time by (3), since all rank-one squares span the dual by polarization. These independence conditions are open nonvanishing minor conditions. Simultaneously require every $`t`$ rows to be independent, also generic. As $`k\gt t`$ the rows have a dependence with every coefficient nonzero. Indeed the dependence space lies in no coordinate hyperplane and cannot be covered by their finite union. Rescale the rows by those coefficients. This preserves every independence above and gives column sums zero. Now complete $`\mathbf1`$ to a basis $`[\mathbf1,W]`$ of the orthogonal complement. Extra readings supply $`q`$ further independent constraints generically since every functional on $`S`$ extends along the injection into $`X`$. Solving with arbitrary values on the selected off-diagonal entries proves the claim. Equivalently use a nonzero basis minor of $`[\mathbf1,W]`$ to write $`Z`$ rationally and clear denominators. Intersecting finitely many generic conditions permits all choices of $`U`$.

For example $`p=r-2,q=0`$ generically allows $`N=2r`$. With no $`W`$, even $`\binom k2-k-\binom{2r}2`$ generic extra scalar readings allow that same $`N`$. If $`\binom{t+1}2\le k+q`$, generic observations instead determine the entire matrix. Take as many independent squares as possible up to the dimension, then fill any remaining dimension with the extra readings, using the same rescaling argument. For $`t=0`$ this holds immediately. In that range a fiber condition alone imposes no restriction on the winning sets.

## 2. From free edges to a hard fiber

Use two pins $`a_0,a_1`$ inside $`U`$, $`h=N-2`$ other labels there, and all $`k-N\ge r`$ labels outside as fillers. Display the mode $`01`$ words selecting both pins and any free subset. Call a mask tight when it hits every displayed word once or twice. Thus it contains one pin with at most one free label or two pins with no free label.

**Quadratics vanishing on the tight masks.** Modulo the fixed-size identities every such quadratic is a polynomial of degree at most two on $`U`$ alone. To see it, let $`c_{ij}`$ be the unordered pair coefficients. For fillers $`i,j`$ and any further distinct labels $`l,m'`$ outside that pair,

```math
                  c_{il}-c_{jl}=c_{im'}-c_{jm'}.                      \qquad (4)
```

Take the four masks selecting one endpoint from each of the pairs, plus a fixed background of size $`r-2`$. If the second pair is the pins, take only fillers. Otherwise take an available pin and $`r-3`$ available fillers. If that leaves too few fillers, the second pair consists of fillers and one may take both pins and $`r-4`$ fillers. This last case requires $`r\ge4`$. All four masks are tight. Their alternating sum proves (4).

The common differences in (4) add along triples of fillers by using a common outside label. Thus there are numbers $`u_i`$ on fillers with these differences. For each $`l`$, $`c_{il}-u_i`$ is independent of eligible filler $`i`$. On fillers $`l`$ symmetry makes this value $`u_l`$ plus a common constant. Absorb half the constant into all filler values, then define the remaining $`u_l`$ by the same difference rule. This makes $`c_{il}=u_i+u_l`$ whenever a filler occurs. Subtract these pair coefficients on **all** edges and add $`(r-1)u_i`$ to the corresponding linear coefficients. This preserves every mask evaluation. The filler linear coefficients now agree by a single tight exchange. Subtract their common value times the fixed-size equation.

On $`U`$ the constant determines the two pin coefficients and their mutual pair by vanishing on each pin and the pin pair. Each free linear term determines both its pin interactions by vanishing on either pin with that label. The free pairs remain unrestricted. Consequently the space of readings vanishing on tight masks has dimension at most $`1+h+\binom h2`$.

**Surjection removes every remaining term.** Apply this reduction to a linear combination of observed functions and a constant vanishing on all tight masks. Pair its reduced coefficients with any $`X\in\mathcal K`$, counting unordered pairs once. The pairing is zero since the original readings annihilate $`X`$ and the fixed-size corrections use only row sums and diagonals. By surjection, every remaining pair coefficient is zero. In particular the pin pair kills the constant and the pin interactions kill the free linear coefficients. Thus the reading vanishes everywhere.

It follows by finite linear duality that the observation vector of every mask, augmented by one, lies in the span of those of tight masks. For every free subset $`J`$ of size at most $`r`$ pad it with fillers to an $`r`$-mask $`A_J`$. Write its augmented observations as a signed combination $`\beta_J`$ on tight masks. These coefficients sum to one. For one fixed positive base law $`\mu`$ on tight masks and a common sufficiently small $`\epsilon\gt0`$, the laws

```math
                 \mu+\epsilon(\delta_{A_J}-\beta_J)
```

are genuine and share all observations. Each gives precisely $`\epsilon g(|J\cap Y|)`$ on the word for $`Y`$, $`g(j)=(j-1)(j-2)/2`$. Give each row to a maximizing point of its list, interpolating that point's column once over the original physical vertices. For each point the positive supports of $`b`$ products miss all one-hit entries, so each covers at most $`2^h`$ disjoint pairs by the [verified rectangle induction](../tickets/om-check-lists/Lists.lean). Division by $`2^h`$ gives (2). The omitted fraction is at most $`2^{-r}(4/3)^h\le(8/9)^{r-1}`$ by multiplying each term of size $`j\gt r`$ by $`2^{j-r}`$. The same base and step allow a relative neighborhood of observations by choosing the positive tight weights in a small neighborhood of $`\mu`$. The support spans the whole observation image.

## 3. Almost every pair direction is necessary globally

This part has **no observation hypothesis**. Use the physical vertices' readings on pair frequencies, merging identical readings. Let $`Z_*`$ consist of the points uniquely maximizing on some relatively open region, and $`V_*`$ be the linear span of their differences in pair space. They supply the support on every mixture by closure. As in [the physical facet test](2027-01-01-facet-shrink.md), the pure pair vectors linearly span the $`d`$-space and their affine hull is the hyperplane of fixed total. Write

```math
 E=1+2^{146}\log_2^8(2b)\big(\log_2\log_2(4b)\big)^2 .
```

I obtain

```math
                d-\dim V_*\le \frac{k(k-1)}{r(r-1)}E .                 \qquad (5)
```

The essential input is [DESCENT's rank result](../tickets/om-descent/descent.md), independently [checked at `5484d957c`](../tickets/om-check-rank/review.md) on `ab5e9809d`. I use the restriction principle of [DENSE (3)](../tickets/om-dense/signs.md) with the two pins of section 2. These source reviews do not cover (5).

Take **any** set $`T`$ of $`r`$ free labels, two other pins and the rest fillers. Choose a positive law on all tight masks avoiding the finitely many proper hyperplanes of equal readings between members of $`Z_*`$. Thus the differences among its winning list vanish on every tight mask. Variations from this law with one fixed sufficiently small positive weight toward arbitrary mixtures of the padded $`A_J`$ retain a maximizer in this list by the strict gaps to the others. Take the padding uniformly among fillers of the required size, separately for each $`J\subseteq T`$. A filler occurs with probability $`(r-|J|)/(2r-2)`$ and two specified fillers occur with probability $`(r-|J|)(r-|J|-1)/((2r-2)(2r-3))`$. Hence the restricted differences are quadratics in the bits of $`J`$. On these words and every column of the winning list, the factors still give the full subset test with a common positive target scale over the whole probability simplex. No column assignment varies along the restriction.

The rank result therefore gives at least $`\binom{r+1}2-(E-1)`$ independent differences, since the signed coefficients there are a linear image of these readings. By section 2 the entire space annihilating the tight masks has dimension at most $`1+\binom{r+1}2`$. Every free-pair coordinate lies in that space. Consequently the span of those coordinates has image of dimension at most $`E`$ in the quotient by $`V_*`$. Choose coordinate images forming a basis of that quotient. A uniformly chosen $`T`$ contains in expectation $`(d-\dim V_*)r(r-1)/(k(k-1))`$ of the corresponding edges. Those retained are independent, proving (5). This averages indices of **one basis**. No ranks on different faces are added.

There is a local version. At any pure mask $`A`$ restrict the differences to the members of $`Z_*`$ winning there and count only coordinate directions on the $`2r`$ outside labels. Their image modulo these differences has dimension at most $`2r(2r-1)E/(r(r-1))`$. In the same proof choose $`T`$ outside and both pins inside $`A`$. The pure mask is tight, so the generic law can be taken close enough that only its winners at $`A`$ remain. Average now over the outside set.

## 4. The projection threshold at polynomial width

Suppose each fiber has a common maximizing point, even if its other maximizers vary. Then $`V_*`$ annihilates $`\mathcal K`$. Indeed any $`X\in\mathcal K`$ is tangent to the price affine hull. Join interior prices strictly exposing two given members of $`Z_*`$ by a segment. Choose the endpoints off all pairwise equality hyperplanes. One sufficiently small fixed step along $`X`$ keeps the whole segment in the price hull by compactness in its relative interior. At all but finitely many parameters the original strict winner also wins at the shifted price, by the common point premise. The support difference divided by the step is then one of finitely many vertex readings on $`X`$. Continuity on the whole segment forces it to be constant. This proves the assertion, including a possible switch through a tie of several vertices.

Thus for **every** choice of the projections

```math
       \binom{t+1}2-k-q\le\dim\mathcal K\le d-\dim V_*
                     \le \frac{k(k-1)}{r(r-1)} E .                   \qquad (6)
```

At $`b`$ polynomial in $`k`$, $`E=o(\sqrt{k})`$. In particular $`t\le \sqrt{2(k+q)+1/4}-1/2+o(1)`$. For $`q=0`$ this leaves only the rounding boundary compared with generic injectivity in section 1. Even full observation of the pair matrix does **not** supply a cheap body. The bound concerns how much information a shared optimizer can ignore. It does not charge the number of inequalities above counting order.

## Checks and scope

[Exact rational controls](mixture_projection.py) include nine displays with all 153 padded rows and 5,008 word comparisons, varying projected and scalar dimensions, a one-dimensional kernel and a zero kernel. The latter two fixtures check ranks only. A coordinate observation on a filler gives the required span, while moving that observation onto a pin loses one dimension on the same display. Indeed the dummy equation $`(1-a_{a_0})(1-a_{a_1})=0`$ is then visible on all tight masks and fails off them. The proof chooses the display after the measurements. [Lean](MixtureProjection.lean) checks five steps, including the reciprocal sum inequality, the two coefficient identities, the block defect arithmetic and annihilation under surjection, at trust zero. The pivot choice, generic argument, geometric application and asymptotics are hand proofs. Priority and independent review of these extensions are open.

The direct transfer from a full pair still gives $`B\le V(C_n)`$ by fixed preimages and supporting multipliers. The older aligned table comparison is for a single order. The observations are extra hypotheses for (2) and (6). Even (5) cannot exclude a high-dimensional polytope with a short lift. No new unrestricted price order follows.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/mixture_projection.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MixtureProjection.lean")
node graph/github_math.cjs "$d/2027-01-01-projections.md"
```
