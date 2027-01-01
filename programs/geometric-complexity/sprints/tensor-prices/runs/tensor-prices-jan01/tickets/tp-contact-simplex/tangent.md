# Where simplex containment costs a large tie and direct words need one winner

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [direct table](../../../../TRANSFER.md#1-the-actual-table) · author result, 1 January 2027.

Let $P$ be the hull of the pair vectors of all $r$-subsets of $`k=3r`$, with $`d=\binom k2=\Theta(D)`$. Use $`r\ge300`$ to simplify constants. The earlier [volume test](../tp-contact/volume.md) counted winners across a large set of prices. Here the cost is forced **at each of a family of individual prices**. It separates payment using simplices in $P$ from payment on the actual word list, even if the latter uses equality and the minimum possible number of terms.

* For every matching of $r$ pairs of labels and every price $z$ supported on masks taking both or neither label of each pair, simplex containment requires
```math
 \log_2 |\mathrm{vert}(Q_z)|\ \ge \tfrac12\lfloor r/2\rfloor\lceil r/2\rceil \log_2 r-O(r^2),\qquad Q_z=\arg\max_{q\in Q} u_z(q).
```
The bound holds already for winners of full-dimensional cells through $z$. It charges $`\mathrm{xc}(Q_z)=\Omega(d\log d)`$ in the **exposed face itself**. One may use arbitrary new points of $P$ and completely unrelated simplices for different winners.
* There are such prices with **all** nontrivial word losses positive. From every $Q$, a single insertion gives a unique winner on fixed-radius neighborhoods of specified such prices for **all** matchings simultaneously. Write $`m=d+k+1`$. The lift costs at most $`a+m+1`$, weighted contact cost at most $`\eta+100`$, exact contact width at most $`e+m`$ and exact whole-table width at most $`b+m+2`$. These are simultaneous upper bounds. An added Minkowski summand enforcing simplex containment afterward must itself cost $`\Omega(d\log d)`$.
* For any one prescribed matching there is even a polynomial physical lift with $`f=\eta=e=d`$ and just one winner on a neighborhood of its specified price. On this **same** body a payment required to work for all nonnegative affine losses on $P$ would cost $`\ge (3/2)^{r-1}`$ already for fractional support. This last test uses extra columns.

Thus no lower bound on the true bill can assume that cheap representations must furnish simplices in $P$, even at optimal exact contact width. Existence of a counting-cost body using that sufficient condition remains open.

## Trace directions at a matched price

Given the matching, for a pure mask $A$ put $`\gamma_i(A)=\mathbf1_{i+\in A}-\mathbf1_{i-\in A}`$. Define the matrix $`G(w)=\mathbb E_w\gamma\gamma^\top`$ on prices by linearity. It depends only on pair frequencies since singleton probabilities are incident sums divided by $`r-1`$. This is twice the matrix $L$ in [the polar test](polar.md). On $P$ it is positive semidefinite. Its trace vanishes exactly on the indicated face, since that trace is the expected number of split pairs.

Let $`l=\lfloor r/2\rfloor`$, $`h=r-l`$, $`p=lh`$. Split the pairs into these two blocks. For positive trace project to the $p$ cross entries of
```math
 H(w)=r\,G(w)/\mathrm{tr}\,G(w).
```
Their Euclidean norm is at most $`r/2`$. For a pure mask this follows from $`2\|v\|\|u\|\le\|v\|^2+\|u\|^2`$ on the two blocks of its contrast. For a mixture, after normalization, each constituent receives its mass times its trace divided by the mixture trace. Terms of zero trace contribute zero. In particular all normalized images of points in any simplex in $P$ lie in the hull of the images of at most $d$ points in this ball.

For a sign vector $s$ of length $r$, take the equal mixture $`y_s`$ of three masks. The first takes one label in each pair according to $s$, the second according to $`-s`$, and the third takes all spare labels. Every singleton has probability $`1/3`$ and $`G(y_s)=2ss^\top/3`$. Use any mixture $y$ of these prices. For $`0\lt t\le1`$ the price $`(1-t)z+ty`$ has $`H((1-t)z+ty)=H(y)`$. Its cross block runs over
```math
 \mathcal C=\mathrm{conv}\{\alpha\beta^\top:\alpha\in\{-1,1\}^l,\ \beta\in\{-1,1\}^h\}.
```
These directions are visible even with **fixed singletons** if $z$ also has uniform marginals.

Full-dimensional closed winning cells cover $P$ by taking limits from its relative interior away from ties of distinct readings. Identical readings can be kept. Among the finite list of such cells, those missing $z$ stay a positive distance away. Thus all the cross blocks above are covered by the hulls from full cells through $z$, taking $t$ sufficiently small. This uses the **actual** optimizer cells of the body and works even when $z$ is itself a vertex of $P$.

### Volume in these directions

The $p$-th root of the volume of $`\mathcal C`$ is at least $`c/\sqrt r`$. To see this, choose $`\alpha`$ uniformly. Conditional on it, assign each sign $`\beta_j`$ an independently specified mean $`f_j(\alpha)\in[-1,1]`$. The attainable columns $`\mathbb E\alpha f_j(\alpha)`$ form a compact convex set with support in direction $v$ equal to $`\mathbb E|v^\top\alpha|`$. For a unit vector this is at least $`1/\sqrt3`$ by Hölder, since the second moment is one and the fourth is at most three by expansion. Consequently the product of $h$ Euclidean balls of radius $`1/\sqrt3`$ in dimension $l$ is contained in $`\mathcal C`$. Use their inscribed cubes to get the volume bound.

By contrast the root volume of any hull of at most $d$ projected points above is at most $`C/r`$. Affine dependence elimination covers it by at most $`2^d`$ simplices, each of volume at most $`r^p/p!`$ by the determinant bound. Use $`d=O(p)`$ and $`p=\Theta(r^2)`$. Comparing volumes proves the asserted logarithmic bound. Distinct vertex winners are vertices of the face $`Q_z`$. Each needs a distinct exposed face in any lift, and $a$ inequalities give at most $`2^a`$ faces by tight sets. Restricting a lift of $Q$ to $`Q_z`$ uses just an equation.

The same proof handles containment in the hull of $N$ arbitrary points of $P$ per full cell. The corresponding bound is
```math
 \log_2|\mathrm{vert}(Q_z)| \ \ge\ \frac{p}{2}\log_2\frac{r}{\log(2N)}-O(p).
```
Indeed the [empirical mean argument](../tp-contact/volume.md#two-volume-estimates) with squared radius $`r^2/4`$ gives root volume $`O(r\sqrt{\log(2N)}/p)`$ when $`\log(2N)\le p`$. For larger $N$ the displayed lower bound is trivial. With just one winner there is a simpler obstruction on these rays. Every matrix $`ss^\top`$ is extreme in the trace-$`r`$ positive semidefinite section by its rank one. A covering hull then needs at least $`2^{r-1}`$ physical directions, identifying $s$ and $`-s`$.

## A region containing every chosen center

For each matching choose a price $z$ by independently selecting, conditional on $b_0$, a uniform subset of $`b_0`$ pairs to take in full and a uniform subset of $`r-2b_0`$ spare labels. Here $`b_0`$ is a random rounding of $`r/3`$ to its two nearest bracketing integers, preserving the mean. Every marginal equals $`1/3`$. Pair frequencies are $`1/3`$ within a matched pair and otherwise expectations of
```math
 \frac{b_0(b_0-1)}{r(r-1)},\qquad \frac{(r-2b_0)(r-2b_0-1)}{r(r-1)},\qquad \frac{b_0(r-2b_0)}{r^2}.
```
Each expectation exceeds $`21/200`$ by the mean and $`\mathrm{Var}(b_0)\le1/4`$. All centers lie in the following closed region of $P$, with $`s_i`$ denoting the singletons.
```math
 U=\{y\in P:y_{ij}\ge 103/1000,\ s_i\le337/1000\}.
```
This includes the intersection with $P$ of the ball of radius $`1/2000`$ in maximum norm around every center, since $`(3r-1)/(r-1)\lt4`$. For the insertion use these $m$ affine functions on the mass-one hyperplane.
```math
 g_0=1,\qquad g_{ij}=y_{ij}-1/10,\qquad g_i=17/50-s_i.
```
All exceed zero uniformly on $U$. Let $J$ be the region in the entire hyperplane where they are nonnegative. There each word has a decomposition $`M_x(y)=\sum_j c_{xj}g_j(y)`$ with $`c_{xj}\ge0`$ that is an affine identity on the hyperplane. In modes $`00,11`$ use the selected pair sum, and in mode $`10`$ also the selected singleton sum obtained from incident pairs. In mode $`01`$ with $t$ selected labels use
```math
 M_x=1-\frac{17t}{50}+\frac{t(t-1)}{20} +\sum_{i\in V}g_i+\sum_{i\lt j,\ i,j\in V}g_{ij}.
```
The constant is at least $`(1+t^2)/100`$ by completing the square. For any actual price in $J$ there is thus a common estimate $`B_x/100\le M_x\le B_x`$, taking $`B_x=\binom t2`$ in modes $`00,11`$, $`t+\binom t2`$ in mode $`10`$ and $`1+t^2`$ in mode $`01`$. This includes all identically zero losses. For the singleton lower bound use $`s_i\ge(3r-1)/(10(r-1))`$.

## Inserting a single choice

Use [the insertion algebra](../tp-contact/insertion.md#inserting-a-cell-at-additive-cost) at `94ca2a1838f49907db02e84be39b347933e51a2f` with the $g$ above in place of barycentric coordinates. For clarity, translate any vertex of $Q$ to zero, write $h$ for the support, and let $`r_j`$ have reading $`-L g_j`$ using the fixed mass to represent constants. Put
```math
 Q'=\mathrm{conv}\big(\{0\}\cup (Q+\mathrm{conv}\{r_j\})\big),\quad \phi=\max_j(-L g_j),\quad h'=\max(0,h+\phi).
```
Choose one finite positive $L$ so large that $`h+\phi\lt0`$ on $U$ and $`L\ge\sum_j c_{xj}`$ for all words. The lift uses nonnegative weights on the $m$ points with sum at most one, scaling the old lift by their sum. Boundedness of the image gives zero projected recession, as required at weight zero. The inserted zero vertex wins uniquely on $U$, and wherever it wins we have $`g_j\ge0`$ for every $j$ since $`h\ge0`$. Every other vertex has a fixed decomposition $`q+r_j`$ into old and added vertices. Its contacts use only old contacts at $q$, including every tie.

Use the old contact factors on inherited columns and zero them on the new column block. There use $m$ exact terms with rows $`[g_j]_+`$ and columns $`c_{xj}`$ or one product with constant row, column $`B_x/100`$ and weight 100. All values off contacts remain finite. This argument transports any old solution on the finite table by first interpolating the row vector over cells. Every constituent used at a contact is a contact by nonnegativity of the affine deficits there.

For an **exact full** payment add the $`m+2`$ rows
```math
 \Delta=h'-h-\phi,\qquad b_j=\phi+L g_j,\qquad h'.
```
They are nonnegative. Inherited columns add $`\Delta+b_j`$ to the old columns. The old zero word at the translated origin already pays $h$. On inserted columns use
```math
 M_x+h'=\sum_j\frac{c_{xj}}L(\Delta+h+b_j) +\left(1-\sum_j\frac{c_{xj}}L\right)h'.
```
This follows from $`\Delta+h+b_j=h'+L g_j`$ on **all** rows. In particular losing values are correct even outside $J$. The overhead is $`2m+3`$ in the combined exact bill.

A Minkowski summand changing $Q'$ into a body with simplex containment must have an exposed face of cost $`\Omega(d\log d)`$ at each indicated center, since the new exposed face is a translate of its own there. This conclusion is about the summand itself. One may refit the lift of the whole sum. There is no claim of additive lower bounds after refitting.

**Reduction for arbitrary redesign.** For counting-order existence one can discard $U$ completely. Take the minimum or infimum on the exterior $`P\setminus U`$ over one body, using the actual continuum and a single set of finite products on it. Restriction gives the easy direction. Conversely the insertion above never uses old contact products on $U$, so zero extend those rows and the $`m+101`$ overhead for $`a+\eta`$ still suffices. For exact $`a+b`$ the same argument outside $U$ uses the old payment there. Inside $U$ add a separate list of $m$ rows for $M$ and up to $`a+m+1`$ for the actual deficits of $Q'$, supported just on $U$. This gives an upper bound $`2a+b+4m+4`$ from the exterior bill, enough for an equivalence at counting order. No finite-grid assumption is made on the open exterior. Only the original direct objectives are concerned. The [earlier slice](../tp-contact/slice.md#all-segments-to-a-background-with-a-positive-lower-bound) already paid large backgrounds with excess on a prescribed union. Here the insertion handles any proposed exterior representation.

## A polynomial lift at minimum contact width

Fix one specified center $z$. In the mass-one plane use the simplex $K$ with the $d$ vertices
```math
 z+\tfrac1{1000}(e_i-\mathbf1/d),\qquad 1\le i\le d,
```
using the unit vectors of **pair** coordinates. This simplex is in $J$ by the displayed margins and has $z$ in its relative interior. Its vertices need not belong to $P$. Triangulate the larger polytope $`\mathrm{conv}(P\cup K)`$ starting with $K$ and adjoining the masks one at a time, coning the visible boundary wherever a point lies outside the current hull. Skip points already in that hull. This preserves $K$ as a maximal simplex. Use the [relative coloring argument](../tp-contact/insertion.md#no-extra-contact-terms-at-the-minimum) based on Izmestiev, Klee and Novik, [Theorem 3.1 and proof](https://arxiv.org/pdf/1512.04384v3#page=8), [journal](https://doi.org/10.1016/j.aim.2017.08.036). It gives a proper $d$-coloring and leaves $K$ intact. The only additional points are means of faces on vertices of the initial triangulation.

All these points are word-nonnegative by convexity, since both $P$ and $K$ are. They have polynomial-bit rational coordinates by the moment formulas, including the rounding probabilities in thirds. Clearing denominators in a maximal simplex and using signed cofactors therefore gives defining homogeneous forms with polynomial bit length. Invoke the [unconditional comparison result](../tp-escape/flags.md#3-a-polynomial-lift-refining-all-the-required-signs) at `0472b75f210815668f2ea2896af33010f7d6fefd`, [reviewed](../tp-check-contacts/review.md) at `53953758afc181a0f8088cba385858107269c6dc`. It permits any integer one-norm bound with polynomial bit length. Its weak sign property puts each closed cell in one simplex of this **larger** triangulation, by testing a relative interior point of the cell and extending each segment through that point. No new comparison claim is needed here.

Now insert a vertex using the $d$ barycentric coordinates of $K$ with designated compact set $`\{z\}`$. It wins uniquely in a neighborhood by strictness. Its entire cell lies in $K$. Each inherited cell lies in its old simplex. Use [one barycentric coefficient per color](../tp-contact/flags.md#sharing-coefficients-across-every-optimizer) on the larger triangulation. The same $d$ continuous nonnegative row functions pay every direct word on all contacts exactly, with common coefficients at every tie. The independent [triangular lower certificate](../tp-contact/flags.md#one-law-against-arbitrary-redesign) still applies, so $`f=\eta=e=d`$. Yet there is no containment in simplices of $P$ at this price, by the trace argument. The lift is polynomial. Its count has not been reduced to counting order.

## What extra losses would detect

For any unique winner at $z$, take $s$ with $`s_0=1`$ and $`s_i=2\mathbf1_{i\in I}-1`$ on the other $`r-1`$ pairs. Use $`(1-t)z+ty_s`$ for a common sufficiently small positive $t$. Add the nonnegative affine losses $`v_J^\top G v_J`$ with
```math
 (v_J)_0=1-|J|/2,\qquad (v_J)_i=-\mathbf1_{i\in J}/2 .
```
At that single vertex their contact submatrix is
```math
 \frac{2t}{3}(1-|I\cap J|)^2 .
```
A rectangle avoiding the single hits contains at most $`2^{r-1}`$ of the $`3^{r-1}`$ disjoint entries by Kaibel and Weltge, [corrected v6, Theorem 1 proof and Section 3](https://arxiv.org/pdf/1307.3543v6#page=3), [journal](https://doi.org/10.1007/s00454-014-9655-9). Summing the support-cover weights proves the claimed exponential cost, also with excess. Interpolation would extend a cover on the finite cell vertices to these rows. Extend each rectangle to a row when any positive-weight constituent of its chosen convex decomposition belongs to the rectangle. A forbidden contact is forbidden on every such constituent, while a positive contact is positive on at least one, so the total covering weight there is at least one. None of these extra losses is a nonzero nonnegative combination of the original words. They vanish at $z$, where every nontrivial original word is strictly positive.

This gives two explicit gaps for the physical test. An unrestricted lower bound has to survive the insertion and work with the actual words. A construction exploiting this separation still owes one inexpensive body and its shared payment on the exterior. The [radial lower bound](polar.md) applies under its separate polar hypotheses. Neither argument proves a super-counting lower bound on $`a+\eta`$ or $B$, nor any improved bound on $V$.

## Verification and related work

[Tangent.lean](Tangent.lean) checks trace reweighting, ray invariance, the block inequality, the quadratic margin and decomposition and the sign reading. Six declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [tangent.py](tangent.py) checks 701 center sizes, 225 masks in a small center, 32 rays and 1,024 square evaluations, plus 9,000 inserted column identities including 1,500 ties. The small center tests projection only. The large-center inequalities, volume, lift geometry, external inputs and assembly are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact-simplex
python3 -B "$d/tangent.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tangent.lean")
node graph/github_math.cjs "$d/tangent.md"
```

I compared semantic program and history matches for tangent volume, matching and cut polytopes, the [earlier sign-volume comparison](../tp-contact/volume.md#two-volume-estimates) at `7a35f1ed11b82c8938cae7462d7cb7d0b9386339` and the two primary proofs linked above. The rectangular volume estimate here uses independent conditional means and fourth moments. On the [same incomplete snapshots](polar.md#checks-and-priority), the corrected rectangle proof had 13 local S2AG and nine Crossref citations, zero S2AG and one Crossref reference under the arXiv and journal identifiers. The coloring paper had one Crossref citation under arXiv, with no resolved S2AG paper under either identifier. The arXiv record flags the journal error in Lemma 2 of the rectangle paper. Only the corrected version's valid-set bound is used. Priority and independent review are open.
