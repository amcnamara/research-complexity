# Recovering groups of overlapping terms from binary moment identities

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. This is a positive test on the [two-control image](slice.md) at `9e3983e47149ebcb1f23c48878231af3604f2ef2`. The hypothesis is checkable directly from the observed coefficients. Both the global rank and the rank inside each returned group may be large. No labels, matching, latent factors or private variables are supplied.

## The test

For a nonzero genuine input at mask size $s$, form the augmented second moment
```math
 G=\begin{pmatrix}M&B^\top\\[0pt] B&\mathrm{diag}(B)+E Y\end{pmatrix}
   =\sum_A E w_A v_A v_A^\top,\qquad v_A=(1,\mathbf1_A).
```
Use the symbols of [the forward map](slice.md#forward-map-and-signs), with diagonal zero for $Y$. All entries are visible in the polynomial. Each $`v_A`$ of positive weight belongs to $`V=\mathrm{im}(G)`$, since a null vector is orthogonal to each summand. The positive directions span $V$.

1. Write $V$ in coordinates on $`d=\dim V`$ independent rows including the constant row. Let $U$ express the ambient coordinates in this basis, so every $`v_A=U a_A`$, with $`a_A`$ a binary vector. Write $`u_i`$ for row $i$ of $U$ including the constant $`u_0`$. Compute a rational basis for the linear space
```math
 \mathcal L=\{X=X^\top:\ u_i X u_i^\top=u_0 X u_i^\top\text{ for every }i\}.
```
2. By another linear elimination, find an integral basis over the reals for
```math
 \mathcal D=\{D:\ DX=XD^\top\text{ for every }X\in\mathcal L\}.
```
Use the basis of $`\mathcal L`$ to write the equations. Every $`a_A a_A^\top`$ belongs to $`\mathcal L`$. Hence $`D a_A`$ is parallel to $`a_A`$. Indeed the symmetry of $`(Da_A)a_A^\top`$ gives this identity by looking at any nonzero coordinate. This applies to every intersection of the cube with $V$ having leading one.
3. Split the pivot space into simultaneous eigenspaces of the integral basis matrices. They admit a common basis of eigenvectors, since one can take $d$ independent $`a_A`$ on a genuine input. This justifies the splitting for completeness. No such basis of masks is needed in the procedure. See the bit calculation below.
4. For each resulting space $W$ let $`\Pi_W`$ be its projector along the sum of the other spaces. With $`G_0`$ the pivot principal submatrix, form
```math
 G_W=U\Pi_W G_0 U^\top
     =\sum_{A:\,a_A\in W} E w_A v_A v_A^\top .
```
The formula uses a single projection on the left. In **every** representation of $G$, each positive vector belongs to one summand. Thus this calculation gives its group mass, singletons and pairs, without recovering the individual weights.

Fix caps $`b\ge2`$ and $`l\ge1`$. Check on every nonempty group that either its normalized positive singletons are at least $`1/b`$ or $`\dim W\le l`$. In the first case propose just the positive support. In the second use $`\dim W`$ independent coordinates on $`UW`$, enumerate binary assignments on them and extend linearly. Keep actual binary vectors of leading one and size $s$ in the data. These are pure supports. Passing the test on a **genuine** input suffices for coverage. A failed calculation or rank check can issue empty proposals. The actual [slot inequalities](slice.md#lift-price) still enforce all signs and a single common witness at every input. At zero use zero masses.

This recovers one useful partition of the moment sum. It can leave multiple explanations inside a group. It uses no pair array of a conditional law as an input wire. The example below separates all groups even with no coordinate specific to any one group.

## Exact price

The overall proposal count is at most $`d(1+2^l)`$. Compute $U$ by independent columns and an invertible row minor. Only constantly many successive systems of linear equations are used before the spectral step, with polynomial dimensions and polynomial input bit lengths. Minor bounds and clearing denominators give polynomial bit lengths for the integral matrices, including if different basis matrices require different scalings.

Here is an explicit way to perform the spectral step. For an integral matrix $D$ of the basis, every required eigenvalue is an integer between $`-H`$ and $H$, where $H$ is the maximum absolute row sum. This follows by using an eigenvector with entries zero and one. The characteristic polynomial has coefficients of bit length $`O(d\log(d(H+2)))`$ by expansion. Compute it for example by traces of powers and the coefficient recurrence from differentiating
```math
 \prod_i(1-\lambda_i z)=\det(I-zD).
```
Comparison of the logarithmic derivative gives $`j c_j=-\sum_{i=1}^j c_{j-i}\mathrm{tr}(D^i)`$ with $`c_0=1`$. The trace identity is needed only on the simultaneous eigenbasis case.

Count eigenvalues strictly above an integer $p$ by sign changes of the coefficients of the polynomial shifted by $p$, ignoring zeros. For clarity, on a real-rooted polynomial with zero factors removed, the variation count is exact. Multiplication by $`X-a`$ with $`a\gt0`$ raises variation by at least one. In increasing degree, take the first new coefficient and then the coefficient immediately after the last nonzero index in each old run of one sign. These have alternating signs, starting with the negative of the initial old sign. Thus variation bounds the positive roots with multiplicity. Apply this also after changing $X$ to $`-X`$. The two variation counts sum to at most the degree, since two successive nonzero coefficients at index gap $j$ contribute at most $j$ in total. All roots are real, proving equality for each count.

Bisect $`(-H-1,H]`$ using differences of these counts. There are at most $d$ retained intervals at any level and $`O(\log(H+2))`$ levels. At integer endpoints explicitly test the roots. This avoids scanning an exponentially long interval. With all matrices processed in sequence, intersect each current space with each kernel for the next matrix. Recompute intersections directly by stacking the original eigenvalue equations, avoiding growth through repeated basis changes. Keep at most $d$ nonzero spaces and check that they sum directly to the entire pivot space. Impose these bounds also on malformed inputs and fail this proposal branch on inconsistency. Compute projectors by one basis inverse. All new numbers have polynomial bit length in the original bit width and label count by the same minor and polynomial bounds. No numerical spectral gap is required.

The readout and generator thus have cost polynomial in $`k,w,2^l`$, where $`k=3s`$ and $w$ is the grid width. The [continuous price](slice.md#lift-price) with the above number of positions is polynomial for fixed $b$ and $`l=O(\log k)`$, and quasipolynomial for polylogarithmic $`b,l`$. In particular each component has its own rational squares and the original signed names, zero, ties, strict losses, common winner and free gap have exactly the guarantees there. None of the spectral equalities is used to exclude a violation without those slot inequalities.

## Many overlapping terms, no label dedicated to a group

Choose $`a\ge4`$ groups and $`p\ge3`$ binary choices in each group. Choose a group with arbitrary positive probabilities. Inside it use any law with fair individual bits whose positive words affinely span the $p$-cube. Every full-support fair law qualifies. Either parity law also qualifies, since any two bits are independent and the covariance is nonsingular.

An elementary indicator $f$ asks for a named group and one prescribed value of one of its bits. Its opposite within that group is a different indicator. For **every** two or three different groups and one indicator from each, create a data label whose incidence is the sum of the named indicators. This sum is binary since only one group occurs. None of the individual indicators is supplied as a label. The number $n$ of labels and the number $j$ present at each mask are
```math
 n=\sum_{i=2,3}\binom ai(2p)^i,\qquad
 j=\sum_{i=2,3}\binom{a-1}{i-1}p(2p)^{i-1}.
```
Take $`s=n`$, append $`s-j`$ fixed labels and leave the remaining data positions unused. These are genuine $s$-mask laws. Use grid realizations, for example equally likely groups and uniform parity words cleared by the sample count. Permute all labels arbitrarily. Each varying label belongs to two or three groups. The pure terms overlap in many positions. A varying label occurs in many terms even under a single parity law.

On the possible vectors the elementary indicators are linear forms on the visible rows. Subtract a pair from a triple on the same two choices plus the desired third. The group indicators are sums of two opposite elementary ones. Thus the span is the direct sum of the group spans of dimension $`p+1`$, with total dimension $`a(p+1)`$. Equivalently the coordinates on a group are its indicator and its $p$ one-bit indicators. The affine span assumption gives their independence. The constant and all label rows are linear combinations of them.

For a fixed $`X\in\mathcal L`$, write $`X(f,g)`$ for the corresponding evaluation on two row forms, and put $`e_f=X(f,f)-X(1,f)`$ with $`1`$ denoting the constant row. The pair labels for different groups give
```math
                     e_f+e_g+2X(f,g)=0 .
```
The corresponding triple label then gives $`e_f+e_g+e_h=0`$. With four distinct groups use the four triples to conclude that each of the four errors vanishes. Therefore $`X(f,g)=0`$ across groups. Since the elementary indicators span the coordinate dual, all $X$ are block diagonal in these coordinates. Each projection to a group belongs to $`\mathcal D`$.

There can be no finer split. Even if the actual law omits some words, all cube vectors in that group belong to $V$ and their outer products satisfy the identities. Any $D$ in the test acts by a scalar on each such vector. On a two-bit square the four vectors have the relation $`v_{00}+v_{11}=v_{01}+v_{10}`$. Comparing the two bit coordinates and the leading coordinate after applying $D$ forces the four eigenvalues equal. Each cube edge lies in a square, hence the whole group has one eigenvalue for $D$. This proves exact recovery of the groups, up to ordering.

Each group now needs just one position at cutoff two. All its positive singleton probabilities are one or one half. With equal group probabilities, the varying labels originally had means $`1/a`$ or $`3/(2a)`$. The component ranks can grow without bound. The opposite parity laws have disjoint sets of pure masks with the same observed moments and give the same returned group moments. The rule has no access to the elementary indicators in their named order.

## Comparison and checks

The [previous count method](../cc-rational/counts.md#group-counts-of-the-hidden-mask) at `e164d7cda9791564bddd32837af59085c47966dd` uses transposition classes and covariance rank. Here a linear identity on the visible span separates overlapping groups without row equivalence. [Kueng and Tropp, Theorem II, pp. 550–551](https://tropp.caltech.edu/papers/KT21-Binary-Component-I.pdf#page=7) concerns unique binary components under Schur independence. The present test asks for the moments of whole groups and permits dependencies and nonuniqueness inside them. Its criterion uses linear equations and integer spectra on the observed mask space. The source theorem is for comparison only.

Run `python3 -B saturated.py`. The [finite test](saturated.py) supplies only pair and augmented singleton readings to the [linear calculations](directions.py). It checks 584,821 common entries for two laws on disjoint words, obtains dimension 16, a space of 28 symmetric candidates and four independent operators, and recovers four spaces of dimension four with their correct singleton totals. Duplicate constant rows and zero rows are suppressed in the replay. The uniform four-subset law on twelve labels gives just the scalar operator on dimension twelve. [Blocks.lean](Blocks.lean) checks the eigenvector implication, the triple and four-group error steps and equality around a square. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. Completeness of the group argument, generation costs and the geometric conclusion remain hand proofs. This supplies no guarantee that arbitrary full-rank groups will have the required singleton floor.
