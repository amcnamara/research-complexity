# A limit on successive mixtures with few distinct label patterns

DESCENT · [Faces](../../../../../../OBLIGATIONS.md) · Structural control confined to the [direct mixture family](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`, with the known all-zero target winner. Author proof, pending review.

**Result.** For a mixture, call two labels equivalent when they have identical membership bits on every mask with positive weight. Fix $`M\ge2`$ before selecting the body. There is one added polytope $Q$ and one dictionary working simultaneously on **all** mixtures with at most $M$ equivalence classes. The partition need not be known when choosing $Q$ or the columns. Writing $`k=3r`$, $`D=n(n+1)/2`$, we get

```math
\mathrm{xc}(Q) \le 11MkH,\qquad b\le 12MkH+ 2^M H \left(1+2k+4\binom k2\right),\qquad H=\left(1+(M-1)\binom M2\right)24^M.                             \qquad (1)
```

All real weights, all words, all vertices, ties and losses are included. No lower bound on a positive weight is needed. Coefficients of the lift can be large. Its sole purpose is a control for this restricted table.

* Every row supported on at most $L$ masks has at most $`2^L`$ classes. For any fixed $L$ the entire union of these simplices therefore has total price $`O_L(D)`$. In particular, successive convex averaging with bounded branching and bounded depth, starting from pure masks, cannot force more. Even the choices of the masks and all intermediate weights can differ between tests.
* More generally (1) gives polynomial price through $`M=O(\log n)`$, in particular through $`L\le\log_2\log_2 n+O(1)`$. The same control works if each row has **some** representation with the stated number of classes, since objective readings and their actual supports determine the row.
* The full simplex can contain many more classes. For fixed $M$ this very body must fail at larger mixtures by the [two-vertex test](descent.md). The negative size in (1) is $`O_M(k)`$, hence the signed rank on the initial $r$-bit cube is at most $`O_M(k)`$ by boundedness and the slack map. In the rank case of (4) there take $`h=\lfloor r^2/4\rfloor`$ and $`t=\lfloor c(r/\log r)^{1/4}\rfloor`$ for a sufficiently small absolute $`c\gt0`$. This gives $`b_{\rm full}\ge 2^{\Omega((r/\log r)^{1/4})}`$ for that body, allowing an entirely new dictionary. This deliberately uses only the rank test. Stronger estimates with a low-dimensional negative body are available from the earlier selection argument.

The first use of a generic average in a descent can already involve many masks. A single such average can exceed this control. An unlimited number of restricted rows with the stated bound on **each** row is harmless, even if the union of their supports uses every mask.

## 1. A few projections of the disagreement probabilities

Let $`a_i`$ denote membership of label $i$ in a random mask of the mixture. The quantities

```math
d_{ij}=\Pr(a_i\ne a_j)=\mathbb E[a_i+a_j-2a_i a_j]
```

are linear in the mixture and use only the designated price coordinates. Set $`d_{ii}=0`$. If there are $`m\le M`$ classes, the rows agree within each class and are constant on each class of columns. Different rows $`i,j`$ differ by $`d_{ij}`$ at column $i$.

Fix $`P=1+(M-1)\binom M2`$ vectors $`w^s\in\mathbb R^k`$. We can ensure that for every partition into $`m\le M`$ classes, **any** $m$ vectors, summed within the classes, are linearly independent in $`\mathbb R^m`$ when $`m\le P`$. Indeed each determinant is a nonzero polynomial, as one may set the selected vectors to unit vectors on one representative per class. Avoid their finite union of zero sets. There is $`\xi\gt0`$ such that for any $m$ selected vectors and any vector constant on the classes, the largest absolute pairing is at least $`\xi`$ times its maximum absolute entry. Use compactness on each unit sphere and the finite list of choices.

Use the scalar readings $`x_i^s=\sum_j w_j^s d_{ij}`$. For each pair of different classes at most $`m-1`$ projections can have $`|x_i^s-x_j^s|\lt\xi d_{ij}`$. The union bound gives **one** projection $s$ such that

```math
|x_i^s-x_j^s|\ge\xi d_{ij}\quad\text{for all }i,j. \qquad (2)
```

For equal classes both sides vanish. The proof of (2) does not estimate $`\xi`$ by the smallest probability of the mixture. We fix $`\xi`$ as part of the body.

## 2. A fixed family of interval tests

Each test uses one of the $P$ projections and a rooted ordered full binary tree on at most $M$ leaves. For an interior node with $`a,b`$ leaves in its left and right subtrees, respectively, choose one of the first $`2\min(a,b)+1`$ fractions in the list

```math
\frac1{4M},\quad 1-\frac1{4M},\quad \frac2{4M},\quad 1-\frac2{4M},\quad\ldots
```

Only the first $`M+1`$ fractions are needed. Put $`\rho=1/(16M)`$. At the root use the vector $`x=x^s`$. At a node with current vector $x$, use $`l=\min_i x_i`$, $`u=\max_i x_i`$, range $`R=u-l`$ and threshold $`v=l+\gamma R`$ at the chosen fraction $`\gamma`$. Form the vectors for the two children by

```math
x_i^{\rm left}=\min(x_i,l+\rho^{-1}(v-x_i)_+),\qquad x_i^{\rm right}=\max(x_i,u-\rho^{-1}(x_i-v)_+).                  \qquad (3)
```

Here $`z_+=\max(0,z)`$. For each label $i$ and each leaf $e$ define $`P_{ie}`$ as the sum along the path to that leaf of $`(x_i-v)_+`$ at a left turn and $`(v-x_i)_+`$ at a right turn, using the current vector at each node. Every $`P_{ie}`$ is nonnegative. For every $i$ there is always a zero leaf penalty, by following a side containing the current value. This holds for every test, including ties.

**One test works throughout a row.** For the projection in (2) we can separate all $m$ distinct scores at the leaves, with one leaf per class. At a node with at least two distinct scores take the first fraction for which every score has distance at least $`\rho R`$ from the threshold. The tested fractions are at separation at least $`4\rho`$ and away from the endpoints. Each failure needs a different interior score. Thus success occurs by index $`m'+1`$ with $`m'`$ the current number of distinct scores. At a successful index $j$ both children are nonempty. The earlier failed fractions on the left and right were each closer to their respective endpoint than the successful one. At least $`\lfloor(j-1)/2\rfloor`$ different interior scores are therefore on each side. Counting the endpoints as well gives $`j\le 2\min(a,b)+1`$ for the two resulting numbers of scores. The chosen fraction is present in our family.

In (3) all scores on the desired side are unchanged, and all others collapse to that side's old extreme. The extreme is present there already. By induction the distinct values at every node are exactly the original values in its interval, including when all $k$ entries participate in the minimum and maximum. Stop a branch at one value. The resulting tree is in the fixed list.

Write $`j(e)`$ for a representative of the class at leaf $e$ in this test. If label $i$ belongs to another leaf, at the first differing turn both original scores still occur in the interval and the penalty is at least $`\rho R`$. Thus

```math
P_{ie}\ge\rho |x_i^s-x_{j(e)}^s| \ge\rho\xi d_{i,j(e)} .                \qquad (4)
```

This is the required margin even at an arbitrarily small split. It also holds for its own leaf, where the right side is zero.

**Count.** For a tree with $m$ leaves the product of the smaller child sizes over its interior nodes is at most $`2^{m-1}/m`$. Induct using $`\min(a,b)/(ab)=1/\max(a,b)\le2/(a+b)`$. At each node there are at most $`3\min(a,b)`$ fractions. There are at most $`4^{m-1}`$ ordered full binary tree shapes, for example by the preorder interior/leaf bit string with its final leaf omitted. Summing the resulting $`24^{m-1}`$ bound over $`1\le m\le M`$ and including the projections gives at most $H$ tests.

## 3. One lifted body pays for all the tests

Here are explicit constraints for the interval terms just defined. They involve only the disagreement readings and the permitted mixtures. Denote by $`W_j`$ the following finite list of scalar maxima in order of dependency.

* For each node in (3) use maxima for $`u,-l`$, the two positive parts per label and the two clamped values per label, negating the left minimum. This takes $`2k+4k+4k=10k`$ alternatives in total per node. All threshold expressions are linear combinations of earlier values.
* For each label in each test use one terminal maximum over leaves of $`-P_{ie}`$. Its value is zero. A terminal value is never used by a later term. It takes at most $M$ alternatives.

Write the alternatives in this list as

```math
W_j = \max_h \left(\phi_{jh} + \sum_{i\lt j} c_{jhi} W_i\right). \qquad (5)
```

Here each $`\phi_{jh}`$ is a fixed linear combination of the $`d_{il}`$. The coefficients in (5) are fixed by the list of tests. In particular these expressions use no target optimization. Each $`\phi_{jh}`$ has the form $`u_\lambda(q_{jh})`$ for one fixed vector in the direct model, since $`d_{il}`$ uses $`e_{tv_i}+e_{tv_l}+2e_{v_iv_l}`$ for $`i\ne l`$. Zero terms use the zero vector.

Put $`K=k/(\rho\xi)`$. Specify constants from last index to first. At terminals let $`B_i=U_i=K`$. Else put

```math
S_i=\sum_{j\gt i} U_j \max_h |c_{jhi}|,\qquad B_i=1+S_i,\qquad U_i=1+2S_i .
```

The lift, its affine output and the added body are

```math
z_{ih}\ge0,\qquad \sum_h z_{ih}=B_i+\sum_{j\gt i,h} c_{jhi} z_{jh},\qquad q(z)=\sum_{i,h} z_{ih}q_{ih},\qquad Q=\{q(z):z\text{ feasible}\}. \qquad (6)
```

All test copies coexist. By backward induction the prescribed mass is $K$ at terminals and between one and $`U_i`$ at every other position. Hence the lift is nonempty and bounded with at most $`11MkH`$ inequalities and free equations. The signs of $`c_{jhi}`$ can be arbitrary. At a vertex of the lift each terminal puts its entire mass on one leaf. Otherwise perturb two positive coordinates oppositely, preserving the total. Propagate both perturbations to the earlier positions by keeping the original fractions of the new positive totals. The two results average to the starting point by linearity and backward induction. Each image vertex admits a lift vertex above it. Fix one such preimage for every vertex of $Q$, once for all prices.

Define $`D_{jh}=W_j-\phi_{jh}-\sum_{i\lt j} c_{jhi}W_i\ge0`$. Expanding and using (6) gives

```math
\sum_{j,h}z_{jh}D_{jh} =\sum_i B_i W_i-u_\lambda(q(z)).                         \qquad (7)
```

The left side can attain zero by putting each prescribed total on any attaining alternative in backward order. Thus (7) is the **actual** negative deficit at each chosen vertex. The right side makes no assumption about a designated vertex winning at a tie. In particular, at label $i$ of a given test its terminal contribution is $`K P_{ie}`$ for the leaf $e$ chosen by that column, including every wrong leaf.

## 4. A single dictionary, including losing vertices

Take all the following column functions in advance. Choices of which row coefficients to activate are made only for the row in question. For each row in the restricted family select one successful test from section 2. Keep the factors $`z_{jh}`$ of (7) on all nonterminals and all terminals outside that test, with coefficients $`D_{jh}`$. Set those coefficients to zero for the terminals of the chosen test. At its label $i$ and leaf $e$, take the indicator that the column selects $e$ at this terminal and use row coefficient

```math
K P_{ie}-k d_{i,j(e)}\ \ge\ 0                 \qquad (8)
```

by (4). This uses at most $`MkH`$ additional column functions over the whole list. What remains to pay at the column, with $`e(i)`$ its chosen leaf, is the target loss plus

```math
k\sum_i d_{i,j(e(i))}.
```

For a pure mask $a$ of the row, put the bit $`a_{j(e)}`$ on each leaf $e$ of that test. Call the resulting leaf pattern $`\tau`$, and let $`b_i'=\tau(e(i))`$ at the column. The pattern uses only the row and its mask, so we may stock every possible $`\tau`$ in advance. Write $`E_i=|a_i-b_i'|`$. Then $`\mathbb E_a E_i=d_{i,j(e(i))}`$, with the expectation taken in the given row. This argument uses the membership lists under the stated mixture. It needs no inference of those lists from the priced coordinates.

Use [DENSE's replacement identity (5)](../om-dense/segments.md#one-set-of-factors-including-inconsistent-columns) at `ba570853c34418fbcf763174913c108e2cc76a42`. For clarity, let $`H_x(a)=t(1-s)+(s-t)\sum_i a_i v_i+\sum_{i\lt j}a_i a_j v_i v_j`$ in the actual word $x$, including its modes $`s,t`$. For every provisional binary list $`b'`$ its corresponding $`H_x(b')`$ is nonnegative by the same hit identity. Expanding gives

```math
\begin{aligned} H_x(a)+k\sum_i E_i &= H_x(b')+\sum_i\big(E_i+(s-t)(a_i-b_i')v_i\big)\\[0pt] &\quad+\sum_{i\lt j}\big(E_i+E_j+(a_i a_j-b_i'b_j')v_i v_j\big). \end{aligned}                                                       \qquad (9)
```

Each bracket is nonnegative by the bit difference bound. For each test and each leaf pattern include $`H_x(b')`$ as a column function, two functions per single bracket indexed by $`a_i`$ and four per pair bracket indexed by $`a_i,a_j`$. Multiply them in the row by the total weights of masks inducing the indicated leaf pattern and indicated true bits in the chosen test. All coefficients for other tests in this part are zero. Thus the average of (9) is paid by at most $`H\,2^M(1+2k+4\binom k2)`$ functions. Together (7)–(9) give the claimed width, with **no separate factors per mixture**. This treats the all-zero winner, the other three modes, unpriced bits, changing negative optimizers, redundant representations and every losing column.

## Scope and checks

This is an adverse case for descent by small-support averages. The threshold for a price lower bound must account for how many different label patterns the **composed** rows can distinguish. A count of the number of successive choices alone misses this. Conversely the [successive mixtures test](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md) at `a15027aa27475cf4b7aa00504922400ba2805579` can put many independent label patterns in one average. Its depth parameter belongs to the **added body**. It does not bound the branching or support of the mixtures here.

The [two-mask baseline](../om-dense/segments.md) above couples a dense section and pays variable margins on segments. The present test drops that section requirement. It covers arbitrary fixed support size by the disagreement probabilities and (3), even when weights are unboundedly disparate or the mixture admits multiple descriptions. The constants in (1) are loose. The argument is purely geometric and makes no claim about efficient indexing, bit complexity or full cancellation. Body (6) and its certificate are used only on this mixture family with its given target winner. The full-price floor is unnecessary here. The first missing step for extending this control to the whole simplex would be affordable sharing of the interval tests and of their leaf patterns when $M$ grows up to $k$. No such sharing is assumed.

Hand proof. Independent review and priority remain open.
