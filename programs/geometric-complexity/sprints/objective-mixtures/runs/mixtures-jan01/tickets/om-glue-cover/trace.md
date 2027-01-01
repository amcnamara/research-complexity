# Connectivity of hidden directions using only triple contacts

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use [the fixed core, all actual triple laws and one-way transfer](contacts.md). The [dimension test](overlap.md) permits a large projection kernel assembled from small independent pieces. Here it costs something to separate those pieces, even with arbitrary total hidden dimension. We use a random signed matching, a common change of coordinates for a distribution of subspaces, and a second-moment estimate for **groups** of physical inequalities.

## Result

Let $R$ have a lift with $a$ inequalities. Work on the linear span $M$ of differences of feasible inequality slack vectors. They project linearly to physical edge differences by a map $P$, since a feasible direction preserving the equations and all slacks is a lineality direction, with zero projection by boundedness of $R$. Put $`K=\ker P`$ inside $M$. For a set $J$ of indices write $`K_J`$ for the subspace supported in $J$ and put

```math
                  \lambda(J)=\dim K-\dim K_J-\dim K_{\bar J}.
```

Use a tree on the $a$ indices as leaves, with internal degrees three. Let $w$ be the smallest possible maximum of $`\lambda(J)`$ on its edge cuts, zero for at most one leaf. Only the subspace invisible in the projection is measured. All equations are free.

Suppose $`H(R)\le cN^3/\log^3 N`$ for a sufficiently small absolute $`c\gt0`$. Then

```math
                 a^2\left(w+(1+H(R))^{1/3}\log N\right)
                                     =\Omega(N^5).                    \qquad (1)
```

In particular the desired contact conclusion holds for **arbitrary total kernel dimension** if $`a\le C N^2\log N`$ and $`w=o(N/\log^2 N)`$. Then $`H(R)=\Omega_C(N^3/\log^9 N)`$, also if the starting smallness condition fails. At counting cost and counting contacts this forces $`w=\Omega_C(N/\log^2 N)`$. At $`w=0`$ and $`H(R)=O(N^2\log N)`$ the cost is $`\Omega(N^{13/6}/(\log N)^{2/3})`$. The dimension bound is stronger when the whole kernel is small.

For the **joint factors**, either the width is at least cubic in order of growth or we obtain $`a^2w=\Omega(N^5)`$ where $a$ is their width and the hidden subspace uses all column differences invisible to all mixtures. It needs no assumption on contacts. Neither estimate rules out large hidden connectivity.

The earlier [DENSE proof for the full mask family](../om-dense/directions.md) at `3f3376a4f86bde944fa91a25a657cf7ba607685d` has stronger size regimes there, using unions of large blocks in one mask and a width bound for the joint factors. Such masks are unavailable in the triple restriction. We retain the slack cut argument. The main new estimate below applies to a random **one-sided** matching graph with arbitrary dense subspaces in the list. Even a low-dimensional fixed subspace can meet every graph in half its dimension by concentrating on one entire column. The change of coordinates and grouping are used to address that obstruction.

## A normal space from each signed matching

Put $`s=\lfloor N/6\rfloor`$. Use banks $L,R',B$ of $s$ pairs each with positive and negative labels. Let spare labels be extra positive copies of the first $B$ variable. Write
$`X=\mathbb R^{2s}\otimes\mathbb R^s`$ as two $`s\times s`$ tables $`(U,V)`$. Inject it into edge arrays via $`\iota`$ by putting the entries of $U$ across $L,B$ and of $V$ across $`R',B`$, multiplied by the two physical signs. Include all spare copies in these entries using the first column with positive sign. Use zero elsewhere. All spaces here have the ordinary coordinate inner product.

For any signed permutation matrix $Q$, on the positive labels of $L$ use sign variables $x$, on $`R'`$ use $`Qx`$ and on $B$ use independent sign variables $y$. The negative labels are their opposites. These are test words for the same prices. An array $`\iota(U,V)`$ vanishes on every permanently tight triple exactly when $`V=QU`$. For necessity use an opposite pair between the first two banks and any third label in $B$. Sufficiency follows from cancellation at every opposite pair. Denote this graph by $`G_Q`$ and its orthogonal complement by $`S_Q=G_{-Q}`$. This is the signed graph test of [SWITCH](../om-switch/intersections.md#1-signed-matches-define-disjoint-spaces-of-changes) on [the triple labeling of DENSE](../om-dense-triples/spaces.md#a-consequence-after-projection), here with arbitrary signed permutations.

For each $Q$ there is an index set $`I_Q`$ such that with

```math
    Y_Q=\{z\in X:\iota z=P v,\quad v\in M,\quad v|_{I_Q}=0\}
```

we have $`Y_Q\subseteq G_Q`$ and $`\dim Y_Q\ge s^2-D`$ for

```math
   u=\min\{j\ge3:4\binom j3\gt H(R)\},\qquad
   D=4s\lceil2u\log(4N^3)\rceil+1 .                                   \qquad (2)
```

Indeed choose the whole preimage face at a generic positive law on all its tight triples, with $`I_Q`$ the inequalities tight on it. Its direction space in slacks is exactly the subspace of $M$ vanishing there, by small moves of both signs at a relative interior point. On projection all tight readings are constant. As in [the contact-only dimension proof](overlap.md#whole-winning-faces-give-the-column-spaces), in the entire space vanishing on these tight triples the projected directions have codimension at most $D$. Intersect with $`\iota G_Q`$. Take $c$ sufficiently small that the dimension proof applies and $`D\le s^2/100`$ for large $N$.

**Joint factors.** Instead take $M$ to be the span of differences of the fixed column factors on every word and vertex. Applying the actual row factors to any such difference gives a linear function of edge frequencies because support levels cancel. A constant term can use total edge mass divided by three. The physical array is unique for $`N\ge5`$ by the [edge span](local.md#a-limit-on-amplification-by-this-argument), so $P$ is defined on all of $M$. Take $`I_Q`$ to be the union of supports of the row factors on a relatively open neighborhood of the generic tight law within its tight simplex, with the same whole winning face throughout. Vanishing there forces every tight reading to vanish. Conversely fix any one negative winning vertex there. All column factors at the indicated words and that vertex vanish on $`I_Q`$ by nonnegativity. Taking the signed averages with weights $`4x_i y_j`$ gives column differences in their span, since the weights sum to zero. Their images are the arrays $`\iota(U,QU)`$ for matrix units $U$, by the pair expansion of the monochromaticity loss. Hence $`Y_Q=G_Q`$ and we may set $`D=0`$ throughout in this case. The test permits all signed kernel changes before applying it to the final nonnegative factors.

## Arbitrary groups and their boundaries

Put $`Z=\{z\in X:\iota z\in PM\}`$. It has codimension at most $`2D`$, by using $`Y_Q,Y_{-Q}`$ in complementary graphs. Fix a linear map $`B_0:X\to M`$ with $`PB_0z=\iota z`$ on $Z$, extended arbitrarily elsewhere. It is fixed before selecting the random matching. For a set $J$ of physical coordinates let $`U_J`$ be the span of their coordinate functionals pulled back by $`B_0`$, identified with vectors in $X$. Changing one group of $h$ indices can add at most $h$ dimensions.

For a matching let $`A_Q`$ be the vectors supported in $`I_Q`$ and perpendicular to $K$ in $`\mathbb R^a`$. Put $`F_Q=B_0^\top A_Q`$. In $Z$, the common nullspace of $`F_Q`$ is exactly $`Y_Q`$. Indeed a lift of $`\iota z`$ vanishing on $`I_Q`$ exists just when the coordinates there of $`B_0 z`$ can be canceled by an element of $K$. This is equivalent by finite-dimensional orthogonality to vanishing against $`A_Q`$. Therefore
$`F_Q+Z^\perp=Y_Q^\perp\supseteq S_Q`$ and $`F_Q`$ exceeds $`S_Q`$ by at most $D$ dimensions modulo $`S_Q`$.

Let $`T:\mathbb R^s\to\mathbb R^b`$ be **any** surjection, with $`b\ge s/2`$. A prime on a space denotes its image under $`I\otimes T`$, so $`S'_Q`$ is still a signed graph and $`\dim F'_Q\ge sb-2D`$. For any partition into $g$ groups $J$, allowing empty groups,

```math
        sb-2D \le\sum_J
            \left(\dim(U'_J\cap S'_Q)+D+\lambda(J)\right).            \qquad (3)
```

To see this, restrict the vectors of $`A_Q`$ to $J$, padding by zero elsewhere. Evaluation of these restrictions on $K$ has rank at most $`\lambda(J)`$ since it vanishes on $`K_J+K_{\bar J}`$. The kernel of evaluation consists of restrictions still in $`A_Q`$. Thus after pullback and applying $`I\otimes T`$ the restricted space lies in $`U'_J`$ and exceeds $`F'_Q`$ by at most $`\lambda(J)`$ dimensions modulo $`F'_Q`$. Use the error $D$ modulo $`S'_Q`$. Summing now bounds the dimension of $`F'_Q`$, since summing all restrictions restores every original vector. This is an upper bound on the contribution of the groups, with overlapping images allowed.

## Spreading the average partial trace

For a subspace $U$ of $`\mathbb R^{2s}\otimes\mathbb R^b`$, let $`C(U)`$ be the sum of the $`2s`$ diagonal $`b\times b`$ blocks of its orthogonal projector. This partial trace is positive semidefinite, with trace $`\dim U`$. Equivalently, in an orthonormal basis of $U$, take the outer product of every row of every basis table with itself and sum.

We need one choice of $T$ for a finite random subspace $U$ of $X$, made before its realization. If $`\mathbb E\dim U\le d`$, $`d\gt0`$, there is a surjection as in (3) with

```math
                   \mathbb E C(U')\preceq (2d/s)I .                  \qquad (4)
```

Here is a proof. Put $`c_0=2d/s`$. While there is a nonzero subspace $L$ of the current second factor with
$`\mathbb E\dim(U\cap(\mathbb R^{2s}\otimes L))\ge c_0\dim L`$,
quotient that factor by $L$ and take the image of $U$. Use the current distribution each time. The mean dimension drops by at least $`c_0`$ times the dimension removed, so at most $`s/2`$ dimensions can be removed. Identify the remaining factor with $`\mathbb R^b`$. The resulting inequality is strict in the other direction for every nonzero $L$.

For each remaining $U$ write $`D_U`$ for a matrix of orthonormal basis columns. Over positive definite $`Y\preceq I`$ minimize

```math
      \Phi(Y)=\mathbb E\log\det(D_U^\top(I\otimes Y)D_U)
                             -c_0\log\det Y .
```

Use determinant one at dimension zero. To check existence, consider a sequence approaching singularity. Order the eigenvalues $`1\ge y_1\ge\cdots\ge y_b\gt0`$ and pass to a subsequence with converging orthonormal eigenbases. For each $U$ select a full minor of its basis in the **limiting** eigenbasis by scanning rows greedily in increasing order of eigenvalue index, taking all $`2s`$ possible rows at each index in turn. For $`L_i`$ the span of the last $`b-i+1`$ limiting eigenvectors, the number of selected rows at indices at least $i$ equals
$`\dim(U\cap(\mathbb R^{2s}\otimes L_i))`$,
by subtracting the rank of projection to the earlier rows. Each chosen minor stays bounded away from zero along the tail, simultaneously because the distribution is finite.

By Cauchy–Binet, that one squared minor times the product of its selected eigenvalues lower bounds the determinant. Put $`y_0=1`$. On taking logarithms, $`\Phi`$ is bounded below by a constant plus

```math
 \sum_{i=1}^b\left(c_0\dim L_i
     -\mathbb E\dim(U\cap(\mathbb R^{2s}\otimes L_i))\right)
                         \log(y_{i-1}/y_i).
```

All coefficients are strictly positive and the logs sum to $`-\log y_b`$, which diverges. Compactness on the closed bounded domain including singular matrices now gives an interior positive definite minimizer, possibly at the upper bound $I$.

For any positive semidefinite $H$ use the feasible one-sided change
$`Y^{1/2}(I-\tau H)Y^{1/2}`$
at small positive $`\tau`$. The derivative of the first log determinant is $`-\mathop{\rm tr}(H C((I\otimes Y^{1/2})U))`$ by the log determinant derivative and the projector formula $`A(A^\top A)^{-1}A^\top`$ with $`A=(I\otimes Y^{1/2})D_U`$. The other term contributes $`c_0\mathop{\rm tr}H`$. Nonnegativity for rank-one $H$ proves (4) using the quotient followed by $`Y^{1/2}`$. No conditioning assumption on the original subspaces is required.

## Signed reflection and variance

For fixed $U$ in the smaller tensor space and uniform $Q$ with independent uniform signs,

```math
         \mathbb E_Q\dim(U\cap S'_Q)
                  \ \le\ \mathop{\rm tr}(C(U)^2)/s .                \qquad (5)
```

Indeed $`S'_Q`$ is an eigenspace with eigenvalue minus one of the reflection interchanging the two tables by $Q$ and its transpose. Compress the reflection to $U$. Its squared Frobenius norm is at least the intersection dimension by completing an orthonormal basis of that intersection. Write $`u_i=(A_i,B_i)`$ for the basis of $U$, with $s$ rows on each side. A compressed entry is
$`\langle B_i,Q A_j\rangle+\langle B_j,Q A_i\rangle`$.
The expected square of the first summand is $`1/s`$ times the sum of squared inner products over all row pairs of $`B_i,A_j`$, by independence of signs and uniform assignment. Use $`(x+y)^2\le2(x^2+y^2)`$ and sum over $i,j$. This gives at most $`4\mathop{\rm tr}(C_A C_B)/s`$, where $`C_A,C_B`$ are the two partial sums in $`C(U)`$. The squared Frobenius norm of $`C_A-C_B`$ is nonnegative, proving (5).

Fix **any** partition of the $a$ inequalities into pieces of at most $h$ indices. Independently send each piece uniformly to one of $g$ groups. In a specified group $J$, membership of the pieces is independent Bernoulli with parameter $`p=1/g`$. Apply (4) to $`U_J`$ with $`d=pa`$. Use the resulting $T$ for all groups, which have identical marginals. Write $`C=C(U'_J)`$. We have

```math
 \begin{aligned}
       \mathop{\rm tr}((\mathbb E C)^2)&\le 2p^2a^2/s,\\[0pt]
       \mathbb E\|C-\mathbb EC\|_F^2&\le p(1-p)\sum_i h_i^2\le pah ,
 \end{aligned}                                                       \qquad (6)
```

where $`h_i`$ are the piece sizes. For the first inequality use (4) and the mean trace bound $`pa`$. For the second, including one further piece of size $`h_i`$ gives nested subspaces. The change in projector is positive semidefinite of rank at most $`h_i`$, so the change in partial trace is positive semidefinite of trace at most $`h_i`$ and Frobenius norm at most $`h_i`$. Average out one bit at a time. The loss in mean squared norm on this averaging is $`p(1-p)`$ times the mean squared difference between the two outcomes. Averaging earlier bits preserves all remaining difference bounds by convexity. Summation proves the variance estimate. This use of the partial trace after the common change of coordinates is essential to the estimate.

## Price of the cuts

Average (3) over the matching, independently of the grouping. The partial trace estimate (5) and both terms in (6) give the following bound, for every original partition into pieces of size at most $h$ and every $`g\ge1`$.

```math
          \frac{s^2}2 \le (g+2)D+
                      \frac{2a^2}{gs^2}+\frac{ah}s
                      +\mathbb E\sum_J\lambda(J).                    \qquad (7)
```

In particular it is the expected sum for actual cuts in $K$ that pays. Independence between groups is unnecessary.

For a tree of width $w$ split the leaves into pieces of size at most $h$ by at most $`2a/h`$ cuts. Root at a subdivided edge and, while more than $h$ leaves remain, remove a deepest subtree with more than $`h/2`$ remaining leaves. It has at most $h$ by the binary branching. Each union of pieces has connectivity at most the sum of widths of its boundary edges. Indeed $`\lambda(J)`$ is the rank of coordinate restriction $`K\to\mathbb R^a/K`$ sending $v$ to $`v|_J`$ padded by zeros modulo $K$. Its kernel is $`K_J+K_{\bar J}`$. A union indicator on leaves is the root indicator plus a signed sum of descendant-side indicators at transitions, giving the bound by rank subadditivity. The root term vanishes modulo $K$. Every cut contributes to at most two groups, so the final term is at most $`4aw/h`$.

For $`a\le s^3/32`$, set $`g=\lceil32a^2/s^4\rceil`$, $`h=\lfloor s^3/(16a)\rfloor`$. Positive $a$ follows from $`\dim Y_Q\ge s^2-D`$. The middle two terms of (7) are each at most $`s^2/16`$ and $`h\ge s^3/(32a)`$. Since $`D\le s^2/100`$, this leaves

```math
           s^2/4 \le 32a^2D/s^4 +128a^2 w/s^3 .
```

Together with (2) this proves (1). For $`a\gt s^3/32`$ the negative conclusion is immediate. On the joint side $`D=0`$, giving $`a^2 w=\Omega(N^5)`$ **for $`a\le s^3/32`$**. Stated without a width range the conclusion is $`a=\Omega(N^3)`$ or $`a^2 w=\Omega(N^5)`$. A direct cubic-width dictionary may have $`w=0`$.

## Verification, sources and gap

[Trace.lean](Trace.lean) proves the finite Bernoulli variance step with vector-valued outputs in coordinates, propagation of the difference bounds, the signed second moment from diagonal covariance, and the two scalar square inequalities. Use the list of pieces once each and flatten the partial trace into entries. Lean 4.19 at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound` for the five printed theorems. [trace.py](trace.py) tests 1,472 signed reflections, 15 variance instances on all 32 subsets of five pieces, and two elementary examples of heavy directions and unequal scales with exact rational arithmetic. It checks the cut rank identity for all 1,072 cuts across all binary subspaces on four indices. Use [the same commands](contacts.md#evidence-and-scope). The quotient and minimization proof, geometric input, interpretation of the variance and covariance, tree argument and asymptotics are hand proofs.

For context on the log determinant method see [Franks, Theorem 77](https://arxiv.org/pdf/1801.01412#page=30), concerning approximate isotropy of vectors with prescribed weights and target. The one-sided bound (4) above concerns a distribution of subspaces after a quotient and is proved here. I used no external scaling assertion. In the [partial snapshots](contacts.md#evidence-and-scope), `arxiv:1801.01412` and `doi:10.1145/3188745.3188932` each gave two citing records in each of S2AG and linked Crossref, zero S2AG references and six linked Crossref references. I checked the stated preprint result, with full edition comparison unresolved. The local semantic shortlist on isotropy and log determinants did not identify a direct equivalent. The original tree cut charge and the distinction from ordinary width come from [DENSE](../om-dense/directions.md#charging-actual-groups-of-rows). Priority for the present combination is open.

The obstacle is the last term of (7). A projection can have high connectivity between many groups, independent of ambient rank and of the number of optimizer walls. The proof gives a necessary condition on that interaction. It does not show that all inexpensive lifts violate it.
