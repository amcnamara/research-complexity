# A contact obstruction through almost all comparison rounds

DUAL · [slack](../../../../../../OBLIGATIONS.md) · [Direct mixtures](../../../../MODEL.md) with their fixed zero target winner · [SWITCH](../om-switch-local/local.md) in reversed pair slots. Use $`r=\lfloor n/12\rfloor`$, $k=3r$, $`d=\binom k2`$, and the [price and transfer checks](payment.md#1-price-and-controls). The unsimplified intermediate comparison premise is specified in section 3.

**Result.** Fix $`u\le r`$ with $`u/\log r\to\infty`$. Give away the whole epigraph lift of $H$. Let an extra polyhedral test have access to the raw pair vector $y$ and **every comparison in every copy** through round

```math
                  h=d-1-u-\binom u2 .                                  \qquad (1)
```

At contact it may use all those true intermediate values, including both slacks and the split convex variables. Require it to admit all actual mixture rows at contact. Whenever it admits a contact where a **boundary-only** vertex wins, require every direct loss $`a_x^\top y`$ to be nonnegative there. Even with arbitrary new real variables, coefficients, free equations and unbounded fibers, its lift needs $`2^{\Omega(u)}`$ inequalities. In particular, omitting only $`O(\log^4 r)`$ final rounds can still leave superpolynomial cost. Omitting a fixed positive fraction suffices for an exponential bound in $r$.

More precisely the test is the projection of one polyhedron in $y$ and the indicated signals, evaluated on their true values. Any test coupled to the comparison epigraph by just these variables must meet this condition at contact, since all the comparison variables are then forced [componentwise](refit.md#4-one-polynomial-refit-with-all-words-and-actual-losses). We grant all prefix values even if the test would use only linear combinations of them. The height $`h_H(y)`$, later comparisons and other information about the remaining graph are **excluded as inputs to the extra test**. They are unrestricted in the [exact contact characterization](contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd`. Thus the argument rules out a substantial extension of the [first-round refit](refit.md) at `d24b6a8278575f5daf80445000cbb2f88f99647e`. It leaves arbitrary joint width open.

## 1. A common tight span and its complement

Let $p,q$ be pins, $U$ a set of $u$ variable labels and $F$ the other $`3r-u-2\ge2r-2`$ labels. Use mode $01$ on $`\{p,q\}\cup V`$ for every $`V\subseteq U`$. On a mask with $j$ hits the loss is $`g(j)=(j-1)(j-2)/2`$. In units $`L=r(r-1)`$ the pair coefficients for zero, one and two marked endpoints are $2$, $`2-r`$ and $`B=(r-1)(r-2)`$.

Let $S$ be the span of the pair vectors of the following common tight masks.

* With no variable label take one or two pins.
* With one variable label take exactly one pin.

All remaining positions use $F$. On pairs among $`F\cup\{p,q\}`$, the first class spans just the kernel of the common loss. This is the [one- and two-hit argument](payment.md#5-why-a-separate-payment-costs-exponentially-much) using $`|F|\ge r+1`$. For each $`i\in U`$ the second class adds $`|F|+1`$ dimensions, since on the pairs from $i$ to the fixed labels it spans precisely

```math
               (r-2)(y_{pi}+y_{qi})=\sum_{f\in F}y_{fi}.
```

Indeed differences give all filler exchanges and the pin exchange, and one mask supplies a nonzero total. The different $i$ use disjoint new slots. Hence $`\dim S=h`$ as in (1). Equivalently, all variable pairs vanish, the displayed equations hold, and the loss for $`V=\varnothing`$ vanishes. These independent equations have the right codimension.

Put $`s=\lfloor u/3\rfloor`$ and choose $`r-s`$ fixed fillers. Let $`\xi`$ be the pair vector of any mixture of $s$-subsets of $U$, with marginals $`m_i=\sum_{j\ne i}\xi_{ij}/(s-1)`$ in $U$. Denote by $`w(\xi)`$ the full pair vector after adjoining the fixed fillers to every mask. In coordinate unit vectors define

```math
 E(\xi)=\frac{r-s}{r-2}\left(e_{pq}-\sum_{i\in U}m_i e_{pi}\right)
                +\sum_{\{i,j\}\subset U}\xi_{ij}e_{ij}.                \qquad (2)
```

Then $`w(\xi)-E(\xi)\in S`$. The cross equations and variable-pair equations are immediate. In fact on any pure tail with $j$ hits in $V$, the three parts of $`L a_x^\top E`$ sum to

```math
 (r-s)(r-1)+(r-s)(s-rj)+s(s-1)-r(s-1)j+L\binom j2=L g(j).
```

This verifies the last equation and shows the **entire** chosen loss list on (2). Negative entries occur only in the geometric decomposition. The rows used below are positive multiples of genuine mixtures.

## 2. A long sequence of fixed normalized directions

Take a basis of $h$ common tight masks. Add to their sum $2h$ copies each of two further common tight masks meeting in precisely two fillers $a,b$. Use opposite pins, the pair $ab$ and two disjoint sets of $r-3$ further fillers. Normalize the sum to have maximum one. The result $`D_1`$ is in the relative interior of the common mask cone by the positive basis weights. Its unique largest coordinate is $ab$, with count at least $4h$ against at most $3h$ elsewhere and denominator after normalization at most $5h$.

Append the following directions in order, writing $`b_e`$ for the integer coefficient of the two-pin word.

1. For each pair $e$ on the fixed labels other than $ab,pq$, take $`e_e-(b_e/B)e_{pq}`$.
2. For each $`i\in U`$, first take all $`e_{fi}+e_{pi}/(r-2)-e_{pq}/B`$ for $`f\in F`$, then $`e_{pi}-e_{qi}`$.

These directions lie in $S$. In particular, on the first two terms in a filler-variable direction the integer loss is $1$ regardless of membership of $i$ in $V$, explaining the last term there. There are now exactly $h$ directions $`D_1,\dots,D_h`$ of maximum absolute entry one, with individual denominators at most $`5d`$.

For $`\delta\gt0`$ sufficiently small use the affine section

```math
     Y(\xi)=\sum_{i=1}^h\delta^{i-1}D_i+\delta^h E(\xi).               \qquad (3)
```

For actual tails replace $E$ by $w$ and put the difference in the first sum. This sum stays in the common mask cone by relative interior and boundedness of (2). Thus (3) is in the cone of actual mixtures. For a possibly inhomogeneous extra test one may use the actual normalized row $`Y/\tau`$, where $`\tau=\sum_e Y_e/\binom r2`$ is **constant** in $`\xi`$ on the affine hull of the tails, by (2). The true signals are homogeneous. We use this normalization throughout. On all indicated words the losses are exactly the tail losses times $`\delta^h/\tau`$.

In each suffix of (3) beginning at $`D_i`$, after division by $`\delta^{i-1}`$ the norm is exactly one. The displayed pivot of a one-maximum direction is untouched by all later terms. All other entries stay below one in absolute value by the strict gap and small $`\delta`$. For $`e_{pi}-e_{qi}`$ the $qi$ entry stays at $-1$, while the $pi$ entry can only decrease from one because $`m_i\ge0`$. These statements persist on bounded neighborhoods in the affine tail space subject to $`m_i\ge0`$. We include the marginal signs among the tests in section 4.

## 3. Which comparisons can still change

Here we use the detailed intermediate premise of the supplied zero-function comparison list from [Black et al., Hexagon v1, (3), Lemmas 4.1–4.3](https://hexagonmath.org/pdf/2612.00451v1#page=9), [Section 6](https://hexagonmath.org/pdf/2612.00451v1#page=15), [Sections 7–8 through the induction in Lemma 8.1](https://hexagonmath.org/pdf/2612.00451v1#page=17), and the [SWITCH split and added comparisons](../om-switch-local/checks.md#what-the-external-input-supplies). This is more information than the existence of one successful copy per point. No variant of the graph is needed.

**Fixed digits.** In the notation of the preprint $`K=2^b`$, $`N=8(2dU_0)+1`$, $`U_0\ge(n+2)^2`$, and by (24)–(25) each shift satisfies $`0\lt\theta\lt1/(10d)`$, $`1/\rho=\theta/2`$. For each coordinate $x$ of each $`D_i`$, the fractional part of $`Kx`$ is either zero or at distance at least $`1/(5d)`$ from the two endpoints. Hence $`Kx+\theta`$ has fractional part strictly between $`1/\rho`$ and one. This persists with the same integer part for the normalized suffix of (3) by taking $`\delta`$ sufficiently small, uniformly across all copies and the bounded tail range. Every digit in (22) is then genuine by Lemma 6.2. Moreover the internal clipping comparisons there are fixed by its proof, since the tested expression is strictly negative for a zero digit and strictly above the upper clip for a one digit.

For clarity, induction gives the normalized suffix assertion for the actual residuals. At step $i$, suppose the incoming residual equals the suffix times a positive constant independent of the tail. The represented state and digit tuple are fixed in units of the norm. In the genuine step the integer data $`Q_i,v_i`$ (using $`Q_i`$ for the preprint's $`q_i`$) are therefore fixed. Lemma 4.2 at $`D_i`$ itself gives

```math
                  \|Q_iD_i-v_i\|_\infty\lt1/(2N)\lt1/(5d).
```

Indeed the rounded tuple there is identical. The denominator bound forces equality to zero. By the step in Lemma 8.1, (27) therefore removes exactly the leading term and multiplies the remaining suffix by $`Q_i`$. This proves the assertion from the initial row, including the fixed norm at every step through $h$. All statements use the induction only up to $h$. No success after this prefix is assumed.

**Intermediate values.** On this section a polynomial list of affine sign tests suffices for every remaining prefix comparison to be affine locally on each sign cell, including ties. Here are the details to account for internal maxima.

* The raw residuals are affine. All norms, including the one just after step $h$, use only order comparisons among the signed coordinate values of a residual. Use all pairwise differences of these affine forms.
* Through round $h$ the represented words and Boolean intermediate values are constant since each incoming norm is constant. At the output of step $h$ a change of scale takes a minimum with the last outgoing norm. It selects zero or that norm by contraction. The extra SWITCH contraction comparison also has fixed sign.
* If the auxiliary real updates from (27) are retained, their matrices and coefficients are fixed at each step. The projected coordinates and partial sums are affine by exactness of (20) in the same induction. For an internal clip with a zero bit, include the sign of its affine input. With a full bit the input is in the allowed interval by the bound in that induction. The same argument covers the residual clips. One may include both affine endpoint comparisons directly.
* The convex splitting preserves all such decisions. Comparing $`A+F`$ with $`E+B`$ in the split compares exactly $`A-B`$ with $`E-F`$ before the split. Induction over the prefix gives affinity of both convex parts, their variables and both slacks even where the two choices coincide.

Thus a list of $`r^{O(1)}`$ affine forms on $`\xi`$, fixed **before** the tail words and mixtures are chosen, suffices on this section. Include the $`m_i`$ themselves. Nothing is asserted about the full height.

## 4. Keeping the hard table in the affine section

We use the [paired-star proof, sparse checks through (5)](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#a-fixed-family-of-columns-with-sparse-checks) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e`, only on the $s$-subset layer of $U$. The consequence needed is as follows. For sufficiently large $u$ and any $`2^{o(u)}`$ prescribed affine tests of the pair vector, there are $`t=\lfloor s/40000\rfloor`$ free bits, columns indexed by $`X\subseteq[t]`$, a tail mixture $`\xi_0`$ tight on them all and tail mixtures $`\xi_J`$ with losses $`g(|J\cap X|)`$, such that **every test vanishing at $`\xi_0`$ vanishes at every $`\xi_J`$**.

To detail this use of the earlier argument, restrict to $3s$ labels. With uniform filler padding, any affine test on a mask padded from a set $T$ of nonfillers has the form $`c-\sum_{i\in T}l_i+\sum_{\{i,j\}\subseteq T}B_{ij}`$. This follows by the degree-one and degree-two filler probabilities there. Hence the equalities from the retained tight sets apply to these tests verbatim. The sparse-check and shattering argument in the cited report gives $`m=16t`$ complementary pairs, a matrix $A$ with every $`H_0=\lfloor m/8192\rfloor`$ columns independent, a nonzero vector $`b_0`$ and a family shattering $t$ positions. Its auxiliary labels fit the padding budget. Each choice of signs $`\sigma`$ designates an original member per pair.

For a fixed test, set $`B_{ii}=l_i`$, let $`y_i=l_{i^+}-l_{i^-}`$, and let $Y$ be the matrix of alternating differences across pairs in the fixed physical order. These data are independent of $`\sigma`$. If the test vanishes on all retained tight sets, the cited equalities imply

```math
                  Y_{ii}=c,\qquad A\,\mathrm{diag}(\sigma)Y=b_0 y^\top .
```

If $`Y=0`$, then $`c=0`$ and $`y=0`$. The two singles in each pair sum to $c$, so both vanish. The off-diagonal two-by-two blocks have zero row sums, column sums and alternating difference, hence vanish. In particular the test vanishes on every padded subset of the original members. Otherwise a fixed nonzero column of $Y$ needs support at least $`H_0`$ by (4) of that report. Reveal all signs off $`H_0`$ positions in that support. Independence leaves **at most one** assignment to these positions by the displayed equation. Thus a fair-sign union bound excludes this alternative simultaneously for all tests, since $`H_0=\Omega(u)`$. This use of signs proves existence only. A generic positive mixture of the retained tight sets now avoids all test equalities that do not hold on every such set. Use it as $`\xi_0`$. The padded subsets of original members on the shattered positions give $`\xi_J`$ and the chosen words give the stated losses. This deduction uses no negative body from the earlier comparison.

Apply this fact to section 3. Let $A_0$ be the affine span of $`\xi_0`$ and all $`\xi_J`$. Every zero comparison at the centre stays zero on $`A_0`$, and every strict comparison persists in a relative neighborhood. This includes nonnegativity of the marginals even if a marginal is zero at the centre. All prefix information on (3) is consequently affine on that neighborhood in $`A_0`$. Choose one small $`\eta\gt0`$ so it contains every $`(1-\eta)\xi_0+\eta\xi_J`$. The normalized (3) there consists solely of actual rows. The loss table on the chosen words is

```math
                     \frac{\delta^h\eta}{\tau}\,g(|J\cap X|).          \qquad (4)
```

## 5. Charging arbitrary extra lifts

Substitute the affine prefix expressions on $`A_0`$ in the extra test and allow their affine extensions on all of $`A_0`$. This costs no inequalities. The projected polyhedron contains the centre and the rows of (4). Every displayed loss is nonnegative **throughout this polyhedron**. Indeed if a feasible point has negative loss, take an arbitrarily short segment from the centre towards it. The loss at the centre was zero, so the loss becomes strictly negative. All prefix expressions are still the true ones. By finiteness every winning vertex there also wins at the centre, which is an actual row. A full winner would force all word signs by the [exposed-list argument](../../reports/2027-01-01-exposed-list.md). Thus a boundary-only vertex wins. The required contact implication gives a contradiction. This is a geometric test on the cone at an actual mixture. The short segment need not be a new price row.

By linear programming duality on the substituted lift, each displayed loss is a nonnegative combination of its inequality slacks modulo the equations. Its minimum zero is attained at the centre, so there is no constant term. Choosing a preimage per row now factors (4) with at most the number of extra inequalities, regardless of fiber boundedness. The [Kaibel–Weltge rectangle count](https://arxiv.org/pdf/1307.3543v6#page=3) needs at least $`(3/2)^t`$ factors. This proves the result. The common tight centre also gives a shared face where the relevant negative gaps approach zero. Scaling away from the centre never required a uniform lower bound on those gaps.

## Checks and limits

[Prefix.lean](Prefix.lean) verifies the cross correction, projected loss identity, denominator argument, tie inequality, suffix cancellation and the convex segment implication. Its six axiom reports at trust zero used only `propext`, `Classical.choice` and `Quot.sound`. [Finite checks](prefix.py) use the [modular rank check](checks.py) with $`(r,u,s)=(4,4,2),(5,5,3),(6,6,3)`$. They certify dimensions 55, 89 and 131, test 3,804 later pivots including 92 ties, and check 1,696 projected losses. These small fixtures use a fixed ratio only for checking the pivots. They do not instantiate the external graph or test the asymptotic shattering estimate. The subspace, guard, induction, contact and asymptotic arguments are by hand.

The [single order control](../om-switch/orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube) at `abe47e4e2c8e31489bbe56b7d865fbd8af47e959` preserves a square in a fixed pair order. Here the earlier paired-star equations handle even the intermediate affine comparisons in a long prefix. The new step is the sequence (3) and its use to force the cost of **any** extra lift coupled just through that prefix. The [prior checks and source limits](refit.md#5-checks-and-nearest-comparisons) apply. Further semantic and academic queries covered tight cubes, affine guards, hyperplane arrangements and nonnegative rank. The local historical index warned of staleness. Priority and independent verification are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/prefix.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Prefix.lean")
node graph/github_math.cjs "$d/prefix.md"
```
