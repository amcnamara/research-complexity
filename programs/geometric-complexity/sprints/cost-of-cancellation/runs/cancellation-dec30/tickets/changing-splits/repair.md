# Sharp slack cost of repairing the specified changes

**COVER · further common additions with no height restriction.** Continue [Neutral](neutral.md) at `3efd0c1dae24ef02a9d87953710bfe56e919c673`. For its restricted list we can price a later repair and give a matching one. At balance, if the final width is polynomial and payments agree on all specified changes at the tested zero prices, every fixed new primary winner must incur loss of order at least $`Mn/\log n`$ on a constant fraction of the rows below. A further addition with $`O(D)`$ inequalities achieves that order as an **upper** bound on all those rows while paying the specified changes exactly at **every** price. This is a statement about an amount of slack. It does not lower bound the unrestricted number of inequalities.

## 1. Tests and order of choices

Start with $`C_n+Q_0=R_0`$. Make the addition $H$ of Neutral (1) at the indicated scale $M$, taking $`M\ge n^2`$ also. Now let $A$ be **any** later common addition, after seeing $H$. Use any exact table of width $B$ on the final body $`R_0+H+A`$. Fix a pool $P$, core and anchor label $h$ as in Neutral, and fix any $`v\in F_{Q_0}(-e_h)`$ and $`z\in F_A(-e_h)`$. Take all the columns of Neutral translated by this one $z$. All the specified changes are still separated with identical outside totals in their respective splits. These choices can be made after the table is given.

Put $`k=\lfloor |P|/8\rfloor`$. In $P$ choose $k$ disjoint ordered pairs of labels and an extra label $d$ outside them. For $`x,y\in\{0,1\}^k`$ take $`X(x)`$ to contain the first label of pair $j$ if $`x_j=1`$ and its second otherwise. Write $`i_j`$ for the chosen label at position $j$. Let $`Y(y)`$ contain $d$ and the first label of each pair with $`y_j=1`$. Thus $`|X\cap Y|=x\cdot y`$ and $Y$ is always nonempty and proper.

At the row $`w_Y`$ put

```math
  \lambda_y=\epsilon_Y+\frac{h_A(w_Y)-w_Y\cdot z}{M}\ \ge\ 0 .          \qquad (1)
```

Use the old $`\epsilon_Y\le 2^{-10n}`$ of Neutral. In units of $M$ the masses are exactly (4) there with $`\epsilon_Y`$ replaced by $`\lambda_y`$. In particular on disjoint inputs the center and endpoints all have mass $`1+\lambda_y`$. Write $`d_j(x,y)`$ for half the distance in sum norm between the endpoint $`i_j`$ and center payments **divided by their common mass**, so $`0\le d_j\le1`$. This uses only the actual payment vectors on disjoint inputs. None of the changed coordinates has a nonzero price. When the intersection is uniquely at $j$, the endpoint $`i_j`$ has mass $`\lambda_y`$.

Sample the coordinate pairs $`(x_j,y_j)`$ independently with probabilities $`1/2,1/4,1/4`$ on $`00,10,01`$. Denote $`|y|=\sum_j y_j`$. For **every** $`1\le t\le k`$,

```math
  \mathbb E\frac{|y|}{k(1+\lambda_y)}
    \ \le\ \frac{4\ln(B+1)}{t}
           +t\,\mathbb E\frac1k\sum_{j=1}^k d_j(x,y).                 \qquad (2)
```

No precision or height parameter for $A$ enters this estimate. The sampling is solely for the mathematical test. The table is fixed and exact.

When all these distances vanish take $t=k$. For every $`L\ge0`$,

```math
 \Pr[\lambda_y\le L]\ \le\space
 \Pr[|y|\lt k/8]+\frac{32(1+L)\ln(B+1)}{k}.                            \qquad (3)
```

The first term tends to zero by the binomial variance. Thus for polynomial $B$ and $`k=\Theta(n)`$ the loss in (1) excluding the old negligible error is $`\Omega(Mn/\log n)`$ with probability at least $`1-\delta`$ for **any fixed** $`\delta\in(0,1)`$, with constant depending on $`\delta`$ and the polynomial. The exceptional set can depend on the chosen anchor $z$. Taking a new $z$ for each priced row is not justified by (3).

If the expectation on the left of (2) is $`c\gt0`$ and $`t=\lceil8\ln(B+1)/c\rceil\le k`$, then the mean normalized distance is at least $`c/(2t)`$. Thus the test also records partial payment changes, without postulating exact absorption.

## 2. An information estimate with missing mass

We give the full argument to distinguish the hypothesis from a fixed shift of unique disjointness. The method comes from [Braun and Pokutta](https://doi.org/10.1007/s00453-016-0132-0), especially the conditional information and cut-and-paste argument for their Theorems 4.1 and 4.4. Here singleton entries are only bounded above, the gaps depend on the input, and missing disjoint mass is charged directly.

On $t$ coordinates suppose a sum of $B$ nonnegative rank-one terms has mass $`1-r(x,y)`$ on disjoint inputs, $`0\le r\le1`$. On inputs with unique intersection $j$ let the mass be at most $`1-\beta(x,y)`$, $`0\le\beta\le1`$. Use the same independent disjoint distribution as above and write $`\mathbb E_{j,ab}`$ to replace just coordinate $j$ by $ab$. Then

```math
 \sum_j\mathbb E_{j,11}\beta\ \le\space
    16\ln(B+1)+\sum_j(\mathbb E_{j,10}r+\mathbb E_{j,01}r).              \qquad (4)
```

To prove it, sample independent fair selectors $`W_j`$. The selected side gets a fair bit and the other side zero. This gives the stated disjoint law. Conditional on both inputs, draw an index $K$ by the $B$ summands, adding one extra index of probability $r$ on disjoint inputs. The extra index has no product requirement. Entropies below are in nats. Conditional on all selectors the coordinate pairs $`V_j`$ are independent, so the chain rule and subadditivity of conditional entropy give

```math
                \ln(B+1)\ge I(K;V\mid W)\ge\sum_j I(K;V_j\mid W).
```

Fix $j$ and the other selectors. For coordinate value $ab$ let $`p_{ab}`$ be the **first** $B$ index masses averaged over the remaining bits. This includes the formal experiment $11$ using the given terms. The two sides are independent under the fixed selectors. Each entry is therefore a product of an average on the first side and an average on the second. In particular

```math
        \sum_l\sqrt{p_{10,l}p_{01,l}}=\sum_l\sqrt{p_{00,l}p_{11,l}}
                         \le\sqrt{1-\bar\beta}\le1-\bar\beta/2,
```

where bars are averages at the fixed other selectors and $`\bar\beta`$ uses $11$. For the three disjoint settings append their missing average masses to obtain probability vectors $`P_{ab}`$. Put $`H^2(P,Q)=1-\sum_l\sqrt{P_lQ_l}`$, so $H$ is Euclidean distance on square roots divided by $`\sqrt2`$. The appended term contributes at most $`(\bar r_{10}+\bar r_{01})/2`$ to the affinity. Hence

```math
         H^2(P_{10},P_{01})\ge
                    (\bar\beta-\bar r_{10}-\bar r_{01})/2.
```

The mutual information of a fair bit with conditional laws $`P,Q`$ is at least $`H^2(P,Q)/2`$. Indeed it is the average relative entropy against their midpoint $U$. The scalar bound $`-\ln x\ge1-x`$ on the square-root likelihood ratio gives $`D(P\Vert U)\ge2H^2(P,U)`$ and likewise for $Q$. Apply the triangle inequality and $`(a+b)^2\le2(a^2+b^2)`$. Averaging the two choices of selector $`W_j`$ thus gives at least

```math
 \frac{H^2(P_{00},P_{10})+H^2(P_{00},P_{01})}{4}
 \ \ge\ \frac{H^2(P_{10},P_{01})}{8}
 \ \ge\ \frac{\bar\beta-\bar r_{10}-\bar r_{01}}{16}.
```

Average over the other selectors and sum to obtain (4).

## 3. The column choice in (2)

Fix a subset of size $t$ $J$ of positions and freeze a disjoint draw outside $J$. Take the **entrywise minimum of the column factors** of the endpoints $`i_j`$ for $`j\in J`$, before multiplying by the row. The column depends on $x$ alone. Divide the row factor by $`M(1+\lambda_y)`$, which depends on $y$ alone. This gives a matrix of width $B$ of the type in (4). On a disjoint input its total is at most one, and

```math
                      r(x,y)\le\sum_{j\in J} d_j(x,y).
```

Indeed the missing mass is the sum of the differences from the normalized center, and is at most the sum of the positive decreases toward each individual endpoint. Each such decrease has mass exactly half its distance from the center. At a unique intersection the corresponding endpoint upper bounds the minimum, so take $`\beta(x,y)=1/(1+\lambda_y)`$ there.

Average (4) over the frozen disjoint inputs. For each active $j$ the term on the left is $`\mathbb E[4y_j/(1+\lambda_y)]`$ since the gap depends only on $y$ and $`\Pr[y_j=1]=1/4`$. The sum of the missing-mass terms is $`4\mathbb E[(\sum_{j\in J}(x_j+y_j))r(x,y)]\le4t\,\mathbb E\sum_{j\in J}d_j(x,y)`$. Averaging over uniform $J$ and dividing by $4t$ proves (2). There is no common optimality requirement between different rows. It is essential that each column be the same at all of them.

## 4. A matching repair with one addition for every anchor

Choose an integer block size $`1\le l\le n`$ and partition **all** labels into $`p_*= \lceil n/l\rceil`$ blocks of size at most $l$. In (1) of Neutral keep the same coordinate bounds and balances $`A_j`$, but raise the capacity from $M$ to $`p_* M`$. Denote this body by $`H_*`$. Add the following single body on both sides,

```math
  A=\mathrm{conv}\left(\{-e_j:1\le j\le n\}\ \cup\space
             (H_*+U)\right),\qquad
  U=\{u:u_j=0,\ 0\le u_{ij}\le1\}.                                    \qquad (5)
```

The notation $`u_j=0`$ in $U$ applies to every single coordinate. At $`-e_h`$ the sole winner of (5) is $`-e_h`$ since all base singles are nonnegative. Also $`w_Y\cdot(-e_h)=0`$ on the tests. The support of $`H_*`$ is at most $`p_*M`$ at any $`w_Y`$ by summing the balance inequalities. The correction $U$ contributes at most $`\binom n2`$, and each apex scores at most $n$. Thus **all** the tested values in (1) are bounded by $`p_*+2`$.

### An interval formulation for the base

Use variables $`L\le u\le V`$ with the original lower bounds on $L$ and upper bounds on $V$. For each block $E$ use a variable $`g_E`$ and impose

```math
      g_E\ \ge\ \max_{L\le w\le V}\sum_{j\in J} A_j(w)
       \quad(J\subseteq E),\qquad \sum_E g_E\le p_* M.                 \qquad (6)
```

Each right side of an individual inequality is a **fixed linear form** on $`L,V`$, obtained by coefficient signs after the sum. Include the empty subset so $`g_E\ge0`$. The projection is precisely $`H_*`$. At a single point, the largest subset sum in a block equals the sum of positive parts in that block. Thus (6) enforces the enlarged capacity at every point of the interval. Degenerate intervals realize every point satisfying the enlarged capacity.

Crucially, **every box contained in the original $H$** can use its full bounds in (6) with $`g_E=M`$ throughout. Every subset score separately is at most $M$ everywhere in the box. There is no need to choose the point achieving the maximum consistently from one subset to another.

The interval formulation costs at most $`4D+p_*2^l+1`$ inequalities. The fixed correction $U$ adds $`2\binom n2`$. For (5) use nonnegative coefficients for each apex and the base summing to one. Scale the base right sides by its coefficient and take the weighted output, using the scaled base variables directly. At base weight zero all its variables are zero by the coordinate bounds and (6). This adds $n+1$ inequalities. Thus both supplied budgets rise by $`O(D+p_*2^l)`$ beyond the addition $H$ already charged. The old lifts for $`R_0`$ and $`Q_0`$ need no special properties.

### Assign all the point columns at once

On a tested sum $`S^i_X-e_h`$ with the old choice $v$ the following assignment includes $i=0$.

* In the old positive body take the target word with just bit $h$ changed to zero from all ones, plus the same $v$. Use zero in the first addition $H$.
* In (5) take the base at full weight. In $U$ put one on precisely the pairs incident to $h$, restoring all removed target pairs. In $`H_*`$ take the point $`u^i_X`$ with the **whole** box of Section 2 of Neutral for $X$ in (6). This includes both signs on every pair inside $X$ and uses $`g_E=M`$ in every block.

This assignment works simultaneously for every pool, split, $h$ and even every old $v$ in the indicated primary face. To check consistency, the displayed single at $h$ is the minimum of that single in $`Q_0`$. Every other single exceeds its respective minimum by at least one. This identifies $h$. The positive single increments of $`u^i_X`$ are at least $`M/n`$ since $`k\ge3`$, larger than the full old diameter. Thus $X$ and then $k$ are determined from the singles. Distinct marks for that $X$, including the center, differ in a pair by at least $M$, again greater than that diameter. Hence the displayed point determines $v$ too. Use one old preimage per required old point and arbitrary preimages at all remaining sums.

Only the two slacks of $`L\le u\le V`$ at each changed coordinate move. To price the lift, first eliminate $u$ at given interval bounds. This uses precisely the positive and negative price parts. Optimize the remaining linear form over the remaining variables of the formulation and take optimal multipliers. This produces exact row payments at all prices including ties. The signed payment equality of Components therefore holds for **every mixture of the specified changes**, even across these tests.

With $`l=\lfloor\log_2 n\rfloor`$, the additional cost of (5) is $`O(D)`$ and the loss is $`O(Mn/\log n)`$ throughout. This matches (3) in order for polynomial final width at balance, conditional on a polynomial starting budget. More generally for widths between polynomial and subexponential, (2) gives a scale controlled by $`\ln(B+1)`$ and (6) trades larger blocks for more inequalities. The construction covers only the tested changes translated by a winner of (5) at the specified primary. The many other separated sums of the final identity are outside this conclusion.

## 5. Verification and comparison

[Replay](repair.py) checks 6,561 local information estimates with logarithms at tolerance $`10^{-12}`$, including 338 strictly positive right sides. The 31 filler identities, 20,090 subset bounds and 3,255 presentations giving 2,170 distinct repaired points are exact. [Lean](Repair.lean) checks the product identity, missing-mass estimate, constants of the information argument given its triangle and entropy bounds, scalar tradeoff and block summation with axioms contained in `propext`, `Classical.choice` and `Quot.sound`. The information proof including its entropy premises, distributional argument and lift are hand proofs.

[Small defect](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/result.md) at `fda31633227b3e9164f7121e13aa9cded62c1014` already forces a growing loss above one fixed point on target square-score rows and gives a matching single-table control. Here the added body itself has a small ordinary lift, its test boxes are all contained and the rank obstruction arises from the **payment requirement** across several columns. The new repair certifies the intervals in an actual formulation for all prices. The fixed-point quantifier in (3) remains important.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits
python3 -B "$t/repair.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Repair.lean")
```
