# Signed upper bounds with a degree allowance

**Candidate tradeoff.** In [the same independent matrix model](compositions.md) take $`2\le a\le b`$ and an integer $`s\ge0`$. Set
```math
D_0=2b+a-2,\qquad R=\max\left(1,\frac{b}{a+s}\right).
```
At maximum degree at most $`D_0+s`$, let $C$ be any one of the four minima of support or total absolute coefficient sum over real or integer coefficients. Uniformly,
```math
\log_2 C=\Theta\left(a+\log_2 b + a\log_2 R\right).
\qquad (11)
```
The upper bounds are simultaneous for one fixed signed integer list. At $s=0$ the sharper polynomial-factor comparison (1)–(2) uses a positive partition. For $`b=a^2`$ the desired $`2^{O(a)}`$ times a polynomial in $b$ is possible if and only if $`s=\Omega(b)`$ along the family. In particular **each fixed positive fraction** of $b$ as extra degree suffices.

## Compress whole columns of comparisons

Fix a positive integer $t$ with $`(a-1)t\le b-1`$. Split the columns into $`r=\lceil b/t\rceil\ge a`$ nonempty consecutive blocks of size at most $t$. In the positive [deletion partition](../ge-order-joint/proof.md) at `c1507a07aa1b869743f6d0d11779198f17f96f99` on $a$ rows and $r$ columns, substitute
```math
y_{iB}=\prod_{j\in B}x_{ij}.
\qquad (12)
```
The symbols $y$ describe literal substitutions only. Expand every product below into a signed list on original cells. Because the partition is exact for every Boolean array, its value after (12) is one on every input, including arrays with both a rectangle and a source.

An ordinary positive test costs one term, its entire block in the tested row. An ordinary negative test uses the two terms $`1-y_{iB}`$. Neither of these rules by itself ensures that each expansion still certifies a violation. Reserve the tests of the actual output as follows.

* **All-one row.** Its positive tests cover the entire original row. Leave them in every term.
* **Alternating block rectangle.** Retain the two positive tests. For each of the two negative tests on this rectangle use the disjoint first-zero expansion in its block, at cost at most $t$ each. The chosen columns belong to different blocks. Their two zeros and the two crossing ones in the positive tests form a genuine alternating rectangle. The remaining negative tests are ordinary.
* **Zero block column.** This event is the product over all rows of $`1-y_{iB}`$ in the winning block $B$. Replace the whole product by the local identity below. Other tests are outside $B$, so no product uses any hidden state of the block.

The row and rectangle cases cost at most $`t^2 2^{2a-1}`$ signed units per leaf. In the first deletion stage there are at most $a$ row losses, the only negative tests. A column root makes at most $a-1$ more negative tests. A row root makes at most one more, having eliminated at most $a-1$ rows. In the zero block case the $a$ designated losses are already paid for by the local identity, leaving at most $a-1$ others.

### Paying for the whole zero block

Here is the needed part of [the first-zero identity](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333`. Within block $B$ of length $`l\le t`$ let $`P_i(j)`$ be the product of the first $j$ cells of row $i$, including $`P_i(0)=1`$. We need a sum that equals one when every row has a zero in this block and zero otherwise.

Choose the row $i$ whose first zero is latest, ties to the least index, and let $j$ be that position. The corresponding summand is
```math
P_i(j-1)(1-x_{ij})
\prod_{u\lt i}(1-P_u(j-1))\prod_{u\gt i}(1-P_u(j)).
\qquad (13)
```
Here $`x_{ij}`$ uses local column numbers. These cases are disjoint and sum to exactly the requested product. Split column $j$ by its first one at row $v$ or by the all-zero event. The latter directly certifies a zero column of the full matrix. In the former $`v\ne i`$. Expand the factor for row $v$ by its first zero $k$. It must have $`k\lt j`$, since $v$ has a one at $j$. The two rows now alternate at $k,j$. In both cases expand the remaining exclusions as signed pairs, deleting conflicts. All products certify genuine violations. The local cost is at most $`at(a+1)t 2^{a-1}`$ units. In particular the sum is zero on blocks with a full row, even when some individual terms are active there.

## Degree after expansion

Charge a test on block $B$ exactly $`|B|`$ cells as an upper bound. The reserved replacements above use at most their combined charge, including (13) which uses cells only in the $a$ reserved tests. For a row root the first stage deletes all blocks, costing $b$, and at most $a-1$ rows at cost $t$ each. Its final scan omits at least one block, so costs at most $b-1$.

For a column root on a block of size $l$, the first stage deletes all rows at cost at most $at$, and other blocks of total length at most $b-l$. Its final scan uses at most $(a-1)l$ cells. Thus both root types fit the common bound
```math
\begin{aligned}
b+at+(a-2)l &\le b+(2a-2)t \le 2b-1+(a-1)t,\\[0pt]
D &\le 2b-1+(a-1)t=D_0+(a-1)(t-1).
\end{aligned}
\qquad (14)
```
The inequality uses $`(a-1)t\le b-1`$. Every unmerged product has this degree bound. Combining equal products cannot increase it.

By (2) on the block array the number of unmerged signed units is at most
```math
U=2a\binom{a+r}{a}\,a(a+1)t^2 4^a .
\qquad (15)
```
The zero block estimate follows by multiplying the cost of (13) by $`2^{a-1}`$, and the same allowance covers the two other outputs. This bounds merged support, mass and largest absolute coefficient as well. A merged coefficient costs $`O(1+\log U)`$ bits and its literal positions with signs cost $`O((a+b)\log(ab))`$ bits by (14). The generation uses polynomial work in $a,b$ per enumerated case within (15), including discarded products. Sorting by literal sets and adding multiplicities uses $U$ times a polynomial in $a,b$ bit operations. No savings from cancellation are assumed.

## Choosing the block length

Take
```math
z=\min(s,b-a),\qquad
t=1+\left\lfloor\frac{z}{a-1}\right\rfloor,\qquad
r=\left\lceil\frac{b}{t}\right\rceil.
```
Then $`(a-1)t\le b-1`$, and (14) costs at most $`D_0+s`$. Since $`t\ge (a-1+z)/(2(a-1))`$ and $R=b/(a+z)$, one has $`r\le 2aR+1`$. Therefore $`\binom{a+r}{a}\le(4eR)^a`$ and (15) proves the upper direction of (11). When $t=1$ one may simply use the positive deletion partition.

For the lower direction use [the real-mass and support estimates (10)](tradeoff.md#real-mass-above-the-cap) at `7b6c095da6b60e4416a387c8f1f4510cdd1bbf3b`. For $`h=a-2\ge1`$ and $`R\gt1`$ these yield
```math
\log_2 C\ \ge\ h\log_2 R - O(a).
```
Two other bounds absorb the loss.

* There are $a+b$ choices of a unique source on nested inputs. For a row use a matrix of zeros except for that full row. For a column use a matrix of ones except for that zero column. No legal term can contribute at two different such inputs. Each input requires at least one term and one unit of mass.
* Freeze the last $b-a$ columns to all ones. On the remaining square the surviving terms still meet exactly the same violation rules. An extra column cannot be zero or belong to an alternating rectangle. Each term is zero or restricts to a single legal product, so no resource increases after merging. The [reviewed square bound (12)](../ge-check-fifteen/review.md) at `4715b6c06a007799cd3e000b13932157c4961b6e` gives $`\log_2 C=\Omega(a)`$ without a degree premise. Its finite threshold can be filled in by the preceding private inputs.

Combining the three bounds gives (11) for $`a\ge3`$, since $`a-2\ge a/3`$ there. For $a=2$ the $`\log b`$ bound suffices. No minimum over signs has been used to justify a nonnegative upper at increased degree.

## Calculations

[blocks.py](blocks.py) expands the products, checks legality and the degree before merging, then measures actual costs. For $a=4,b=16,t=4$ there are 64,241 signed units and 63,199 merged products of total mass 63,199. The actual degree is 40 against the bound 43. At $t=5$ the corresponding numbers are 41,465 units, 39,919 merged products and mass, and degree 45 against 46. These small examples cost more than the 26,165 positive terms at minimum degree.

A larger comparison can be made without generating the list. At $a=24,b=576$ the minimum-degree lower bound $N$ is at least $`2^{132}`$ at degree 1,174, while (15) with $t=24$ is below $`2^{117}`$ at degree at most 1,703. The script checks both comparisons by integer arithmetic. The construction gives a sufficient use of signs above the cap. Whether positive lists can attain all of (11) is a separate question.
