# Approximate insertion past the exact row threshold

**Candidate key lemma for the leading exponent $1/2$.** We change the covered coefficients again. This time they can depend essentially on the order of the centers. There is exact consistency through a logarithmic number of marked rows, followed by a uniform, very small error per additional row on suitable observations. The bound comes from a product of sizes, one for each of the earlier thresholds.

## Coordinates

Take $k\ge2$, $`b_j=2^{k-j+1}`$ for $0\le j\le k$, $`m\ge2^{k+1}-1`$. We define signed permutation weights for every mark count $0\le i\le m$. Only counts polynomial in $\log m$ will be needed. Use [the gap coordinates](lines.md#rank-data) at `c9788c3eb12cb8a8119d4197a4dbdc616498b963`. We include the definitions and the two algebraic implications needed here.

A permutation with a specified set $A$ of $i$ marked labels has weight $`w_i/m!`$ depending on their increasing list of ranks, equivalently on the $i+1$ counts of unmarked labels in the gaps. Call the corresponding signed measure $`\lambda_A`$. Let $`P_i(z)`$ have the weights $`w_i`$ as coefficients with the gap counts as exponents, and put $`Q_i(y)=P_i(y_0,y_0+y_1,\ldots,y_0+\cdots+y_i)`$. For positive sizes $`\mathbf a=(a_1,\ldots,a_i)`$ with sum at most $m$ define
```math
\alpha=\left(m-\sum_j a_j,a_1-1,\ldots,a_i-1\right),\qquad
d_i(\mathbf a)=\frac{\prod_{j=0}^i\alpha_j!}{m!}\,[y^\alpha]Q_i .
\qquad (31)
```
This is an invertible specification of the weights. Start with $`d_0(())=1`$ and the uniform permutation measure.

**Observation interpretation.** Fix a specified order of the marked labels. At position $j$ the center must beat its own $`a_j-1`$ specified leaves, disjoint from the other groups and centers. Remaining labels are unrestricted. The signed sum of this event, including the specified order of the centers, is $`d_i(\mathbf a)`$. Indeed in a gap numbered $r$ the slot can take a leaf of any $j\le r$, or an unrestricted label. Expanding the substituted polynomial and permuting distinct labels within each type gives (31).

For a position $j$ delete it and add its size to the preceding size for $`L_j\mathbf a`$, to the following size for $`R_j\mathbf a`$. At the left boundary the size becomes unrestricted, and at the right boundary a term evaluated at $`R_i\mathbf a`$ means zero.

**Insertion implication.** Suppose
```math
a_j d_i(\mathbf a)
=d_{i-1}(L_j\mathbf a)-d_{i-1}(R_j\mathbf a)
\quad\text{whenever }a_j\le b_i .
\qquad (32)
```
Then on fixing all other marked ranks and summing the remaining rank in any one of their gaps, the $`w_i`$ weighted sum against a polynomial of degree less than $`b_i`$ equals $`w_{i-1}`$ times the unweighted sum. Indeed (32) says the coefficients with $`y_j`$ exponent below $`b_i`$ match those from
```math
\frac{P_{i-1}(z\text{ omitting }z_{j-1})-
      P_{i-1}(z\text{ omitting }z_j)}{z_j-z_{j-1}} .
```
In the substituted coordinates one substitution merges $`y_j`$ left and the other right. Their constant terms in $`y_j`$ cancel. The binomial factor from a merge, after the factorials in (31), gives $`1/a_j`$. In ordinary coordinates the difference from the displayed expression is therefore divisible by $`(z_j-z_{j-1})^{b_i}`$. The divided difference assigns the old weight to every split of that gap after removing one slot. Differentiate in $`z_{j-1}`$ and set the two variables equal through derivative order $`b_i-1`$. For each fixed set of other gap counts this equates the required falling factorial moments of the left split length, which is the rank minus a fixed offset. See also [the earlier derivation](../ge-order-peak/gaps.md#construction-by-low-powers) at `ffb7bca10aa3c29627448797b188afc22fe01e07`.

## Defining the new arrays

Induct on $i$. Denote the positions by $[i]$. For any proper subset $X$ of positions of size $d\lt k$ put
```math
R(X)=\sum_{j\notin X}a_j,\qquad
X\text{ is eligible if } R(X)\le b_{d+1}.
\qquad (33)
```
Use $`D^X_i(\mathbf a)`$ to denote the same ordered event as in (31), with all $i$ centers and all their stars, evaluated using only the $d$ centers in $X$ as marks. This uses previously constructed weights. Define
```math
d_i(\mathbf a)=
\begin{cases}
 D_i^X(\mathbf a)&\text{for any eligible } X,\\[0pt]
 0&\text{if none exists}.
\end{cases}
\qquad (34)
```
This defines even the coefficients with all sizes large at levels $i\le k$, and makes sense for every $i\gt k$. We prove independence of the choice and (32) for $i\le k$ together. Assume both conclusions at preceding levels in their respective ranges.

First suppose $j\notin X$. For the law marking $X$ the group at $j$ is entirely unmarked, giving
```math
a_j D_i^X(\mathbf a)
 =D_{i-1}^X(L_j\mathbf a)-D_{i-1}^X(R_j\mathbf a).
\qquad (35)
```
Indices of surviving marks are transported after deletion. If the surviving marks are all remaining centers the symbol on the right uses the full preceding law. To prove (35), the entire group must be after the predecessor, but not entirely after the successor. These two nested events give the two terms on the right, subject to the remaining center order and stars. The absent predecessor gives no condition and an absent successor contributes no subtraction. Among the group's labels the specified center must be earliest. By exchangeability this contributes exactly $`1/a_j`$ even for signed sums, proving (35). Each merge leaves the total outside $X$ unchanged or smaller. So on either side the right-hand evaluation equals the already defined $`d_{i-1}`$, by eligibility or by using all the remaining centers.

For two eligible choices $X,Y$ with a common omitted position, (35) gives equality immediately. Otherwise $X\cup Y=[i]$. Interchange them to have $`d=|X|\le |Y|`$. There is a $j\in X\setminus Y$ since $Y$ is proper. Then
```math
R(X)+a_j\le b_{d+1}+b_{|Y|+1}\le b_d .
\qquad (36)
```
Here $d\ge1$. We can forget the marking at $j$ without changing $`D_i^X`$. Indeed fix the other marked ranks and the gap of every remaining label relative to those marks. This includes the gap of the center at $j$. Its group and the groups outside $X$ together use at most $`b_d`$ labels. All requirements of the retained marked centers on their own leaves are already fixed. In the gap containing $j$, specify an order of the participating labels there, including $j$. The number of placements at a given rank for $j$ is a product of binomials choosing slots before and after that rank times a constant for the unused slots. Its degree is at most $`R(X)+a_j-1`$. Sum the compatible orders and apply the insertion implication at level $d\lt i$. This gives $`D_i^X=D_i^{X\setminus\{j\}}`$. By (36) the latter choice is eligible and has a common omission with $Y$. This finishes independence.

For $i\le k$ and $`a_j\le b_i`$, take $`X=[i]\setminus\{j\}`$. It is eligible, so (35) proves (32) and completes the induction. In particular, the new law has all required insertion widths. By (35) and induction we also have
```math
|d_i(\mathbf a)|\le \frac{2^i}{\prod_{j=1}^i a_j}
\qquad(0\le i\le m).
\qquad (37)
```
Indeed each merge only increases the other sizes. The empty choice in (33) imposes ordinary order weights in (31) for every tuple of total at most $`b_1`$. The whole $i$-mark measure for $i\gt k$ need not have mass one. We will use it only inside comparisons with other markings.

## Support at the first rank

For $1\le i\le k$ the first marked rank is at least $`b_i-1`$. It suffices to show $`d_i`$ vanishes if $`\alpha_0\lt b_i-1`$, since $`y_0=z_0`$ on reversing the substitution. If $X$ is empty, $`\alpha_0\ge m-b_1\ge b_1-1`$. For a nonempty eligible $X$ of size $d$, the earliest center of $X$ has at least $`b_d-1`$ predecessors by induction. All are unrestricted labels or belong to groups outside $X$. Hence
```math
\alpha_0\ge b_d-1-R(X)\ge b_{d+1}-1 .
\qquad (38)
```
When $i\gt k$, the same argument gives $`\alpha_0\ge b_k-1=1`$ on the support. Thus **no marked center can be first at any level**, even when (32) no longer holds.

## The cost of one missing insertion

For all $i\ge1$ and $`a_j=1`$ put
```math
e_i(\mathbf a,j)=d_i(\mathbf a)-d_{i-1}(L_j\mathbf a)+d_{i-1}(R_j\mathbf a).
```
If there is any eligible $X$ then $`e_i=0`$. Use (35) if $j\notin X$. Otherwise remove $j$ from $X$ by (36)'s forgetting argument since $`R(X)+1\le b_d`$. In particular the error is zero through level $k$.

If none is eligible then $i\gt k$ for a tuple having a unit entry. Write $`x_1\ge\cdots\ge x_i`$ for its sizes in decreasing order. Omitting all but the first $r$ positions in this sorted list as the choice of marks fails (33) for each $0\le r\lt k$. Therefore
```math
(i-r)x_{r+1}\ge\sum_{j=r+1}^i x_j\gt b_{r+1},
\qquad
\prod_{j=1}^i a_j\ge\prod_{r=0}^{k-1}(b_{r+1}/i)
=2^{k(k+1)/2} i^{-k}.
```
Deleting the unit size and merging it cannot decrease the product. The new coefficient in (34) is zero, so (37) on the two preceding coefficients proves
```math
\boxed{|e_i(\mathbf a,j)|\le 2^i i^k\,2^{-k(k+1)/2}.}
\qquad (39)
```
This is an additive error, uniform in the number of unrestricted labels. Neither a probability approximation in variation nor an estimate on individual ordinary rank weights is being asserted.
