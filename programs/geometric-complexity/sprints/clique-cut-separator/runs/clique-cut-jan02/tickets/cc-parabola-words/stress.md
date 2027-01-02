# A short lift need not supply short polynomial comparisons

Use the [real table](mass.md) and the precise [comparison condition](returns.md#an-alternative-with-a-quantitative-cost). For $`m\ge6`$ and arbitrary $`l\ge1`$ there are a body and whole payment list with
```math
                   a\le 2l+2,\qquad b\le 2\binom m3+2l+3
```
such that every compulsory increase is constant across words at every vertex, including the star. Yet any successful polynomial list has **total degree at least** $`2^{l-1}`$. This conclusion survives arbitrary changes of all the nonnegative column functions that still work with these payments, followed by arbitrary reselection of payments on the changed columns. It concerns the cost of recovering these tests from a given witness. The price itself allows replacing the witness.

## One more vertex

Use mass $M$ and label incidences $`p_i`$ as in [the underlying price](../cc-parabola-defect/heights.md#exact-price). Put $`u=p_1-p_2`$, $`v=p_3-p_4`$. At unit mass the full square $`[-1,1]^2`$ is available. Take independent choices from the pairs $`(1,2),(3,4)`$ with first probabilities $`(1+u)/2,(1+v)/2`$, together with label five. The observed pairs are polynomials of total degree at most two on this square.

Use [the weighted polygon](../cc-parabola-defect/cascade.md#a-cheap-addition-with-exponentially-many-changes) at `11092bb5714a9af66cdc59d9941c3f18783b3b80` with $`w_0=u`$ and
```math
 w_i=2|w_{i-1}|-M,\qquad H=4\sum_{i=1}^l 6^{l-i},
 \qquad g=H^{-1}\sum_{i=1}^l 6^{l-i}|w_{i-1}|.
```
Thus $`0\le g\le M/4`$ on the cone. The lift has $`2l`$ inequalities, with bounds $`|z_i|\le 6^{l-i}+2z_{i+1}`$ and $`z_{l+1}=0`$. Its score is $`(z_1u-M\sum_{i=2}^l z_i)/H`$. By the telescoping formula in that proof, the deficits $`g-r`$ of all its vertex scores $r$ are paid by $`2l`$ products using only $`|w_{i-1}|\pm w_{i-1}`$ as row functions. At unit mass each sign string wins uniquely on an open interval of $u$, with $`2^l`$ distinct affine scores.

Take the hull with the extra point $`q_0`$ scoring $v$, so $`h=\max(g,v)`$. Scale the lift bounds by a weight $`\lambda\in[0,1]`$ on the polygon, replacing $`6^{l-i}`$ by $`\lambda 6^{l-i}`$ and adding $`(1-\lambda)v`$ to the score. At zero weight every $`z_i`$ vanishes. This costs two extra inequalities. The square shows that the extra point and each old vertex still win uniquely somewhere, choosing $`v=1`$ or $`v=-1`$.

## Shared word and star payments

Use three nonnegative row functions
```math
             A=(g-v)_+,\qquad B=(v-M/2)_+,\qquad
             C=(v-g)_+-B .
```
The deficit at $`q_0`$ is $A$ and at every polygon vertex is $`g-r+B+C`$. The $`2l`$ polygon products and the entry with coefficient $C$ are word-independent, used for precisely those parts of the latter deficit and set to zero at $`q_0`$.

Put $`N=\binom m3`$. For each genuine reading choose one representing law $`(\lambda_e)`$ of total mass $M$, shared by all columns. For each triple include two further payments
```math
                  a_e=\lambda_e+A/N,\qquad b_e=\lambda_e+B/N .
```
Write $`M_e(x)`$ for the monochromatic bit, zero at the star, and $`n_x=\sum_e M_e(x)`$. The remaining column values are as follows.

| Vertex | On $A$ | On $B$ | On $`a_e`$ | On $`b_e`$ |
| --- | --- | --- | --- | --- |
| $`q_0`$ | $`1-n_x/N`$ | $`0`$ | $`M_e(x)`$ | $`0`$ |
| Any polygon vertex | $`0`$ | $`1-n_x/N`$ | $`0`$ | $`M_e(x)`$ |

Every value is nonnegative. At $`q_0`$ these products sum to $`U_W(x)+A`$ and at a polygon vertex to $`U_W(x)+B`$. Together they pay the exact whole table, with either winner or both at equality and every strict loser. Zero mass uses zero payments. Both $A$ and $B$ are convex so have no increases even against arbitrary mixtures. No star ever uses $`a_e`$ or $`b_e`$. This proves the claim about all compulsory increases for the displayed columns.

## Why the comparisons must resolve every edge

Keep the payments and allow any other nonnegative columns paying this table. At the star column for $`q_0`$ the value to pay is exactly $A$. Every other payment is positive somewhere on the square with $`v\gt g`$ except possibly the $`a_e`$. This follows for the polygon products by varying $u$ at $`v=1`$, and for $`B,C,b_e`$ at $`v=1`$. Each $`a_e`$ is positive at some genuine price with $`v\gt g`$ as well. If $e$ already has $`v=1`$, take that pure price. Otherwise choose a triple containing label three and omitting four which shares two labels with $e$. Put $`3/4`$ of the mass there and $`1/4`$ on $e$. This gives $`v\ge1/2\gt g`$. The only triangles of the observed pair support are those two triples, so **every** describing law gives the specified masses. Thus all other entries must have zero at this star column, and its coefficient on $A$ must be one. In particular even a subsequent arbitrary reselection of row payments still has to pay **exactly** $A$ on this entry.

Take any ordinary word with $`x_1=x_2\ne x_3=x_4`$. Its loss vanishes on the whole square. If the column at $`(x,q_0)`$ had coefficient at least one on $A$, subtracting one there would pay $`U_W(x)`$ alone by nonnegative columns with the original row payments. Every payment is positive somewhere on the square, including every $`a_e`$ at $`v=-1`$. Thus all coefficients of the difference must be zero. This is impossible since some triple is monochromatic in $x$. The star coefficient on $A$ must strictly exceed that for each of these words.

Every active star for this entry forces $`A=0`$, so two such endpoints cannot have a positive payment in between. Hence the comparison signs have to distinguish **every** point with $`v\gt g`$ from **every** point with $`v\lt g`$. This uses the single star at $`q_0`$ for the first point and the same entry for the second. The chord exception cannot apply, even with endpoints off the square.

Restrict the tests to the square, discard identically zero polynomials there and multiply the rest. At every interior point of the graph $`v=g(u,1)`$ the product must vanish. Otherwise the signs would be locally constant across it. The product is nonzero as a polynomial. On each linear piece, substituting $`v=r(u,1)`$ gives a univariate polynomial zero on an open interval, so $`v-r(u,1)`$ divides the product. The $`2^l`$ factors are distinct. The total degree of the product is at most twice the original degree sum, proving the claim.

With $`l=m`$ this gives exponential comparison cost at cubic width. There is no inference here for an optimally redesigned witness at subcubic width. The lift data above use rational coefficients of $`O(l+\log m)`$ bits, from the displayed powers and incidence forms. The law selection and the product identities are nonuniform real certificates. No uniform production of these certificates is assumed.

[stress.py](stress.py) checks a finite instance with all columns, graph pieces, ties and zero. The unbounded degree and the arbitrary column assertion are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words
python3 -B "$d/stress.py"
```
