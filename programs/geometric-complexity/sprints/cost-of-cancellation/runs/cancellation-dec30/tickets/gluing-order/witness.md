# Reassociating fractional witnesses

COARSE · [The same disk family](orders.md) · Author proof

For the priced rims, changing between the two natural lifts **in either direction** costs exactly $`4^m`$ whole-vector affine formulas with arbitrary guards, or exactly $`2m`$ physical binary maxima with affine wiring. Even total absolute error $`o(m)`$ in the observed means still costs $`2^{(2-o(1))m}`$ formulas. This concerns a required map on all supplied fractional witnesses. For one prescribed rim word, the corresponding change is linear.

## Which lifts?

Per rim let $`u,v,w`$ be the three disk bits and $`z=u\oplus v\oplus w`$. The left lift stores the two distributions

```math
(u,v),\qquad (s,w),\qquad s=u\oplus v,
```

agreeing on the marginal of $s$. The right lift stores $`(v,w)`$ and $`(u,r)`$ with $`r=v\oplus w`$, agreeing on the marginal of $r$. Ordering the two entries in a record is immaterial. Each lift uses eight nonnegative numbers with normalization and consistency equations per rim. Products across rims give the full lifts. They project to the expectations of $`(u,v,w,z)`$, with $`z=s\oplus w=u\oplus r`$. The projection uses the indicated two-bit records, hence is linear.

To convert a left witness, let $`a_j=\Pr(s=j)`$, $`p_j=\Pr(s=j,v=1)`$, $`q_j=\Pr(s=j,w=1)`$ for $`j=0,1`$. At $`s=j`$ put $`d_j=\min(p_j,q_j)`$ and assign masses to $`(v,w)=(0,0),(0,1),(1,0),(1,1)`$ respectively as

```math
a_j-p_j-q_j+d_j,\qquad q_j-d_j,\qquad p_j-d_j,\qquad d_j .
```

All are nonnegative and give the specified marginals. Set $`u=j\oplus v`$. This supplies a distribution on triples realizing the input, including at zero-mass states. Take its right records. Swapping $u$ and $w$ proves the converse. Thus the two lifts really have the stated image. Both preserve every tied label when viewed through a common distribution. If only the two left marginals are given, they need not encode which distribution produced them. For example equal masses on $`000,111`$ or on $`001,110`$ give identical left records and opposite right parities.

This selection uses two minima per rim with linear wiring, hence $`2m`$ binary maxima or at most $`4^m`$ expanded formulas. Sparse description length is $`O(m\log(m+1))`$ bits with bounded integer entries, maximum depth one and linear wires. Common-denominator masses with $B$-bit numerators take $`O(mB)`$ bit work on the numerators. A single joint lift can instead store eight triple masses per rim with **both** affine readouts. It need not select from a supplied marginal.

For prescribed $z$, the left pair $`(u,v)`$ determines $`w=z\oplus u\oplus v`$. Simply relabel its four masses and take both right marginals. This works on the full fixed-request face. Supplying $z$ as an external switch to choose a different map changes the cost convention.

## Forced choices on fractional inputs

Fix a list of $L$ affine maps to the entire right lift before the input. At each left point permit arbitrary selection of one successful map. Success requires feasibility and total $`\ell_1`$ error at most $E$ on the observed $`4m`$ means. No preservation of a particular joint distribution is required. The lower bound will even give each formula arbitrary features of the **entire first record array** and arbitrary features of the **entire second record array** separately. A joint nonlinear feature requires its own cost.

On every rim set $`a_0=a_1=1/2`$. Vary $`p=(p_0,p_1)`$ freely on $`[0,1/2]^2`$. Use the four columns $`q\in\{0,1/2\}^2`$. Write $`U=p_0+1/2-p_1`$ and $`V=p_0+p_1`$ for the first two observed means. One of $w$ or $z$ is deterministic, forcing the desired right mean $`\mathbb E r`$.

| $`2q`$ | Forced bit | Required mean $`T_q(p)`$ | Slope |
|---|---|---|---|
| $`00`$ | $`w=0`$ | $V$ | $`(1,1)`$ |
| $`01`$ | $`z=0`$ | $U$ | $`(1,-1)`$ |
| $`10`$ | $`z=1`$ | $`1-U`$ | $`(-1,1)`$ |
| $`11`$ | $`w=1`$ | $`1-V`$ | $`(-1,-1)`$ |

For approximate output the mean error on $r$ is at most the sum of errors on the forced bit and its partner. For instance when $`z=0`$, the output probability that $r$ differs from $u$ is its mean of $z$. The same reasoning with complements gives the other rows. Over all rims the right parity errors sum to at most $E$. Each column can even be tested on an exposed face at a nonzero score depending only on that column. Price each forced bit by its preferred sign and give the other bits price zero. All row points tie on that face.

Let $P$ collect the continuous row variables, $Q$ the four-way choices, and $`T_Q(P)`$ the resulting vector. The right parity means of each formula $c$ have form $`A_c(P)+B_c(Q)`$. The left entries already separate on the test, and arbitrary separate features still give this form. At zero error, one formula working on two different columns for the same $P$ requires

```math
T_Q(P)-T_{Q'}(P)=B_c(Q)-B_c(Q').
```

The left side has nonzero slope somewhere. Avoid finitely many proper affine subspaces of the row cube, over every formula and column pair. At the resulting row each formula serves at most one of the $`4^m`$ columns. This proves exact optimality. A binary-maximum graph with $G$ physical gates yields at most $`2^G`$ joint formulas by resolving each gate once, including its use at all outputs. Thus $`G\ge2m`$.

## Sublinear total error

The following strengthening uses the continuous row, as opposed to testing only integral words. For every integer $`k\ge2`$,

```math
L^k\sum_{j=0}^m \binom mj(4^{k-1}-1)^j\frac{(2kE)^j}{j!}
\ \ge\ 4^{m(k-1)}. \qquad (1)
```

At each row assign one successful formula to each column. By convexity the number of ordered $k$-tuples of columns assigned to the same formula, allowing repetitions, is at least $`4^{mk}/L^{k-1}`$.

Fix one formula and one such candidate tuple $`Q_1,\ldots,Q_k`$. Suppose $j$ rims vary within the tuple. On each varying rim $i$ choose the first index $`l(i)`$ whose column differs there from $`Q_1`$. Subtract the first and selected predictions on that coordinate. The row function cancels. The sum of absolute discrepancies between the following expressions is at most $`kE`$, since each column's budget is used at most once per coordinate, including the first column's budget.

```math
(T_{Q_{l(i)}}-T_{Q_1})(P)_i,\qquad
(B_c(Q_{l(i)})-B_c(Q_1))_i .
```

Draw the row uniformly with independent coordinates. In each differing rim choose one scalar with coefficient $`\pm2`$ in the first expression, then condition on all unchosen scalars. The $j$ discrepancies now have joint density at most one, being independent translates or reflections of unit intervals. The $`\ell_1`$ ball of radius $`kE`$ has volume $`(2kE)^j/j!`$ by splitting into orthants. For $`j=0`$ use one. These measurable necessary events bound the collision counts pointwise, so no measurability of guards or row features is needed.

There are $`4^m\binom mj(4^{k-1}-1)^j`$ tuples at this $j$. Sum the bounds over tuples and formulas and compare with the pointwise lower bound to get (1). The sum in (1) is at most

```math
\sum_{j\ge0}\frac{X^j}{(j!)^2}\le \exp(2\sqrt X),\qquad
X=2kEm(4^{k-1}-1),
```

by taking the diagonal of the square of the exponential series. For $`E=o(m)`$ and fixed $k$, the logarithm of this factor is $`o(m)`$. Hence $`\liminf_m(\log_2 L)/m\ge 2(1-1/k)`$ for every $k$. Letting $k$ grow after the limit gives two. The exact construction attains this rate. The case of linear total error is different. A fixed uniform distribution on triples already incurs at most $`2m`$ total error.

## Scope and verification

The [earlier witness comparison](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer/scope.md) at `70f2703fdc5adf744744c144b47acab0fff42128` separates common affine formulas from shared evaluation for two matching dictionaries. Its [separate-feature count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer/separate.md) uses integral rows, strict signs and pair collisions. Here the two marginal systems arise directly by changing the association. The forced affine slopes on fractional rows give an exact exponent, which the higher collision moments preserve at sublinear total error. These are different witness tasks. Neither comparison requires an affine section from an arbitrary scalar answer.

[Kaibel, Pashkovich and Theis, Definition 5 and following discussion](https://arxiv.org/pdf/0911.3712v3#page=6) consider a section defined on vertices. [Ben-Tal, El Housni and Goyal, introduction](https://arxiv.org/pdf/1801.06751#page=3) distinguish the number of affine policies from evaluation cost. The coupling above is the elementary nested-event coupling of two binary variables. No priority claim is made for that construction or for the general distinction. The count here is self-contained.

Run `python3 -B witness.py` in this directory. [The script](witness.py) checks 17,927 left witnesses in twelfths, including 1,768 with deterministic conditional columns and 910 with fixed rim. It checks the ambiguity example, all slope arrays through six rims, and the multiplicities in (1) through order four for one and two rims. These are finite checks. The general proof has no separate review or formal verification.
