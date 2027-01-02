# A fixed reference for all corrections

Work on the [real triple table](heights.md#exact-price). Treat an entry of the dictionary as a nonnegative function on **all** word and vertex columns. Normalize every nonzero such function to maximum one, scaling the row coefficients inversely. Write $`F(x,q)`$ for their vector at a column. For any fixed choice of pure vectors $`c_e`$ put
```math
 A_\lambda=\sum_e\lambda_e c_e,\qquad
 \Delta_\lambda=\sum_e\lambda_e h(t_e)-h(W),\qquad W=\sum_e\lambda_e t_e .
```
A feasible correction at a positive drop satisfies
```math
           v_\lambda^\top F(x,q)=1,\qquad
           \Delta_\lambda v_\lambda\le A_\lambda .                    \qquad (1)
```
The remaining row is nonnegative and gives exactly the mixed table. One can allow either sign in $`v_\lambda`$.

## Two refits

Let $`p=\lceil\log_2 m\rceil`$. Given **any** initial costs $`a,b`$ and **any** $`\epsilon\gt0`$, we can refit with

* lift size $`a+O(m^2)`$ and width $`b+O(m^2)`$ allowing signed corrections, or
* lift size $`a+O(m^2)`$ and width $`O((b+m^2)p^2)`$ requiring nonnegative corrections.

In either case all pure heights are zero and the average $`A_\lambda=A(W)`$ is linear in the measured pairs. There is **one fixed** nonnegative vector $w$ with at most $`mp`$ ones, all other entries zero, such that at all positive drops
```math
  w^\top F(x,q)=1,\qquad
  \|v_\lambda-w\|_1\le\epsilon,\qquad
  c(W)=A(W)-\Delta_\lambda v_\lambda\ge0 .                            \qquad (2)
```
Both $`v_\lambda`$ and $`c(W)`$ depend only on $W$. At zero drop use $`c(W)=A(W)`$. The selection $c$ can be continuous piecewise linear, zero at zero. The **entries of the table are exact** throughout. No precision or uniform generation bound is asserted, even for fixed $`\epsilon`$. The number of inequalities and products is independent of $`\epsilon`$.

### Signed construction

Start from the [class refit](classes.md) with lift size $`a_0=a+O(m^2)`$, width $`b_0=b+O(m^2)`$, support $`h_0`$, linear pure list $P$ of length $`2m^2+1`$, and class costs $`L_G`$ with minimum $`L_*`$. On the unit price hull take the common subdivision into optimizer cells of this body and of the minimum of the class costs.

Concatenate the pure list and the full list. At a cell vertex with $`L_*=0`$ take the linear average $`(P(W),0)`$, which pays its whole row by the class property. At any other vertex take $`(0,c^0(W))`$ with $`c^0`$ any full payment there. Interpolate as in [the finite cell argument](drop.md#paying-for-all-mixed-rows-with-decreases-alone), including on all common faces. On the locus $`L_*=0`$ every vertex used with positive weight has zero cost too, since this minimum is nonnegative and affine on each cell. Thus the difference $`D_0(W)`$ of the pure average and the chosen coefficients vanishes there. It evaluates to $`-h_0(W)`$ on every column. It may have negative entries. Continue to the common last step below.

### Nonnegative construction

Use instead a list with fewer copies than assigning a whole width $`b_0`$ to every class. We need linear scores whose minima vanish jointly exactly on the single classes, allowing a different minimizing answer at each test. Write $`y_s(i)`$ for bit $s$ of label $i$. For each $`1\le s\le p`$ take $`4p`$ answers $`u=(d,\beta,k)`$ with $`1\le d\le p`$ and $`\beta,k\in\{0,1\}`$. Write $`I=\{i:y_d(i)=\beta\}`$, $`J=\{i\in I:y_s(i)=1\}`$ and let $`i_{\lt d}`$ denote the prefix of label $i$ before bit $d$. Use
```math
  C_{s,u}(W)=
     \sum_{i\lt j:\ i_{\lt d}\ne j_{\lt d}}W_{ij}
       +\sum_e\lambda_e\left[(|e\cap I|-1)^2+(|e\cap J|-k)^2\right],
       \qquad D_s(W)=\min_u C_{s,u}(W).
```
These are nonnegative costs on genuine prices, linear before the minimum by the [count expansion](drop.md#a-family-of-counts). On a triple, zero forces a common prefix, a split at $d$ with minority bit $`\beta`$ and the correct bit $k$ of the minority label. Exactly one answer gives zero. All $p$ answers together determine the class $`(d,i)`$ and are constant throughout that class. Hence $`\sum_s D_s=0`$ exactly where $`L_*=0`$.

Use the body of [classes](classes.md) and add the $p$ hulls of scores $`-Kb_0 C_{s,u}`$, with $`K\gt0`$ common. Keep $P$ and take **two** entries per $`(s,u,j)`$ for $`j\le b_0`$. They are the normalized full entry $`f_j`$ and $`1-f_j`$, both gated to columns choosing answer $u$ at test $s$. Work with the full Cartesian list of decompositions for the proof. On the pure rows take $P$ and coefficient $`K C_{s,u}`$ on both entries of each pair. Their average is linear in $W$. At any single-class row use that average unchanged.

Use the common subdivision for the original body, these answer hulls and $`L_*`$. At every remaining cell vertex fix $`s_0`$ with $`D_{s_0}\gt0`$. Put zero on the special pure list and take the pair of coefficients
```math
 \big(K(C_{s,u}-D_s)+1_{s=s_0}c^0_j(W),\quad K(C_{s,u}-D_s)\big).
```
We may choose $K$ once by requiring $`K D_{s_0}\ge c^0_j(W)`$ at this finite set of vertices for every $j$. Scaling the answer hulls does not change the common subdivision. Exactly one answer at $`s_0`$ contributes the old payment at each column and the remaining terms supply all the added deficits. Both entries lie between zero and their pure averages. Interpolate as before. The difference $`D_0`$ is now entrywise nonnegative and vanishes on $`L_*=0`$. It evaluates to $`-h_0+Kb_0\sum_s D_s`$. This step costs $`4p^2`$ inequalities on top of $`a_0`$, with total width $`2m^2+1+8p^2 b_0`$ before the last step.

### Common last step

Write $g$ for the drop so far and $N$ for the number of nonempty classes. Add a last hull of $N$ scores $`-T L_G`$, using $`N\le mp`$ further inequalities and $N$ products. It has a single indicator entry per class $G$ for the choice of that score in the column decomposition. The pure average on this entry is $`T L_G`$ and the row payment is $`T(L_G-L_*)`$. Put ones on these $N$ coordinates of $w$ and zero elsewhere. Thus
```math
     \Delta=g+T L_*,\qquad
     v_\lambda=\frac{(D_0,0)+T L_*w}{g+T L_*}
                    \qquad(L_*\gt0).
```
This gives (1) and the desired sign in each version. Normalize the earlier entries before choosing $T$. On the finite subdivision $`D_0,g`$ are piecewise affine and vanish on $`L_*=0`$. Hence
```math
                  \|D_0\|_1+Ng\le C L_*
```
for a finite $C$ independent of $T$. Take the maximum ratio at vertices with positive denominator, and use convexity of the norm within each piece. It follows that $`\|v_\lambda-w\|_1\le C/T`$ throughout, even arbitrarily close to a zero drop. Choose $T$ accordingly.

Each actual body vertex has a decomposition among the columns used here. Restrict to those choices and discard any zero dictionary entries. Rescaling to unit maximum can only shrink the earlier coefficients and leaves the surviving indicator entries unchanged. Every class occurs because a pure triple of that class chooses its last score uniquely. This proves (2), including for every strict loser and every tied winner.

## A price for concentrating around one vector

Here is a converse for arbitrary real bodies and any width $b$. Use any fixed pure coefficients, even if two equivalent laws give different averages. Suppose a vector $w$ evaluates to one on the whole column list and has $s$ positive entries. Allow signs both in $w$ and in the corrections. Suppose that each positive-drop law admits (1) with
```math
                    w_i-v_\lambda(i)\le 1/(2s)\quad\text{for all }i .
```
No regularity or consistency between laws is required. Then
```math
      b s\ \ge\ \tfrac25\binom m3,\qquad
      b\|w_+\|_1\ \ge\ \tfrac15\binom m3.                              \qquad (3)
```
Thus a fixed reference of polylogarithmic positive support under this tolerance would charge the proposed rate on this local price. The first construction achieves $`s\le mp`$ starting at arbitrary costs. At near-quadratic width these scales agree up to logarithms. The existence of such a low-width starting witness remains open.

For the proof let $`I=\{i:w_i\gt1/(2s)\}`$ and $`E_i=\{e:c_e(i)=0\}`$. For $`i\in I`$ all triples in $`E_i`$ must have a common winning vertex. Otherwise their uniform law has strictly positive drop, since an average of nonnegative deficits is zero only when every one vanishes. But $`A_\lambda(i)=0`$ forces $`v_\lambda(i)\le0`$, impossible. Empty sets cost nothing. In fact a nonempty zero set admits a common winner exactly when $`A_\lambda(i)\ge\eta\Delta_\lambda`$ for all laws and some $`\eta\gt0`$. In the other direction, at its common winner take $`\eta`$ small enough to pay $`\eta`$ times every pure deficit from that coordinate. At each pure triple with a positive deficit the chosen coordinate is strictly positive, and the list of triples is finite. Averaging dominates the drop.

At that common vertex restrict the table to $`E_i`$ and all two-color words. There are $`|E_i|2^{m-2}`$ positive entries. In a positive rectangle of the monochromatic table, connect labels occurring in the same row triple. Each nontrivial component of size $`r_j`$ has to be constant on each word of the rectangle. There are at most $`\sum_j\binom{r_j}3`$ rows and $`2^m/\prod_j2^{r_j-1}`$ words. For $`r\ge3`$,
```math
               \binom r3\le(5/8)2^{r-1}
```
by inspection through five and the successive ratios thereafter. The sum of these powers is at most their product for a nonempty list. Each product in the dictionary therefore covers at most $`5\cdot2^m/8`$ positive entries, giving $`|E_i|\le 5b/2`$. This is the [rectangle calculation](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md#the-cubic-charge) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf` applied with just one pattern per triple.

For each triple $e$ select any winner $`q_e`$. Write $`f_{ei}=F_i(\ast,q_e)`$. Nonnegativity and zero payment at this column imply $`f_{ei}\gt0`$ only for $`e\in E_i`$. Since $`0\le f_{ei}\le1`$,
```math
   \sum_{i\in I}w_i f_{ei}\ \ge\ 1-s/(2s)=1/2 .
```
In particular the $`E_i`$ for $`i\in I`$ cover all triples. This proves the first bound. Summing the same inequality over triples and using $`\sum_e f_{ei}\le|E_i|`$ gives the second.

The proof needs the approach from below only on the coordinates in $I$, and there only at their zero-set laws. More generally for any threshold $`\eta`$ with $`s\eta\lt1`$ the argument gives $`b\|w_+\|_1\ge (2/5)(1-s\eta)\binom m3`$ under the corresponding one-sided tolerance. It does not bound arbitrary corrections by a fixed short vector.

## Two boundaries of the comparison

**Exact constancy.** An exactly constant feasible correction $w$ on all positive-drop laws forces cubic width even with law-dependent pure averages. Indeed at any law, including zero drop,
```math
              \Delta_\lambda=\min_{i:\ w_i\gt0} A_\lambda(i)/w_i .
```
A larger subtraction would make the zero word negative at a winning vertex. Thus $`h(W)`$ is the maximum of at most $b$ linear forms in the **law**. Every form active on an open set of strictly positive weights factors through $W$. Vary the weights there along each element of the kernel of the pair map. The form is unchanged since $`h(W)`$ is unchanged. Work homogeneously so all kernel directions are allowed. Discard duplicates and forms active only at ties with other forms, using density and continuity. This leaves at most $b$ linear forms on the readings giving the support on the entire genuine cone. For $`b\le m^3`$ the resulting polynomial list of comparison hyperplanes gives cubic width by [the fixed-wall theorem](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md) at the same pin. For $`b\gt m^3`$ the cost is immediate.

**Mixing intermediate rows.** The entrywise decrease is relative to **all pure laws**. It does not imply that every selected coefficient is convex between arbitrary mixed rows. For instance, in the nonnegative construction choose an open piece inside the unit hull where the support and all the coefficients are affine, $`L_*\gt0`$ and some class $G$ loses strictly. Such pieces exist by avoiding the finitely many boundaries and proper tie planes. Duplicate that last indicator entry, splitting its coefficient and pure average evenly. Add a small positive piecewise linear tent to one half and subtract it from the other, supported in a closed ball in this piece for the infinity norm. Both halves have room above zero and below their pure averages there since $`0\lt T(L_G-L_*)\lt T L_G`$. Choose the height within this room and extend homogeneously. The table and all pure-to-mixture bounds persist at the cost of one extra product. For (2) split the reference in half there and start with half the tolerance, choosing the tent also smaller than $`\epsilon\Delta/4`$ on its support. Yet at the center the first coefficient exceeds its average at opposite endpoints on the ball boundary, even though the support is affine. This test separates a stronger proposed requirement on selected payments from (1).

[Classes.lean](Classes.lean) checks the zero-capacity implication and the weighted summation for (3). [classes.py](classes.py) checks all answer signatures and pairs of triples on eight labels. See [the checks](classes.md#checks) for commands and coverage. The common subdivision, construction, contact argument and asymptotic claims are hand proofs.
