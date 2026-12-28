# A narrow interval for evaluating signed polynomials

Keep the [power sums and step invariant](motion.md). This strengthens the square-root estimate. Temporary paths now give two nonnegative sums bracketing the number of intervening cells. They will allow **each factor of a polynomial** to be bounded in a narrow interval, without a positive functional on all squares.

## Digit totals of a segment

Retain an individual pivot on one stack, the head and the common row reference. Keep the full vertical strips of the head and pivot, with the first column and endpoint references as usual. Use the direction of [the full comparison](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons), indexing the strip upwards, from zero to $L$. The tested row is at one end. Use the open horizontal segment between pivot and head. Write $S$ for the formal count of intervening cells, with the same convention for ordered powers as in [the first endpoint test](endpoint.md).

For every height $i$ the total $`Z_i`$ of the digits on the corresponding open segment is measured in the following sense. It is a number determined by the retained readings, equal to the conditional expectation of the sum under **every** further allowed observation.

* One endpoint height is selected by [the strip identity](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#a-cut-and-a-cyclic-residue). At that height the total is the difference of keys in the tested row, subtracting the length of the left endpoint. Indeed these lengths are precisely the selected digits, and sum by telescoping. Each summand can include the vertical image of that one intervening cell through the strip.
* Reindex in either direction. Tested vertical neighbours preserve horizontal order and the endpoints. Inverses give the same segment in reverse transport. To test this for an entire strip one may keep the two endpoint paths and the path of one arbitrary cell, testing each individual step by the [full one-step comparison](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#the-order-is-preserved-in-time) with its additional strips. Each such comparison uses only a bounded number of additional strips.
* Use the digit equation on the open segment. Let $`u_i,w_i`$ be its left and right **excluded** endpoints, and $A,B$ the left and right carries. With the common multiplier pair in that row,
```math
 p_i Z_i-q_i Z_{i+1}=A(w_i)-B(u_i),
 \qquad (p_i,q_i)\in\{(2,1),(1,3)\}.
```
All internal joins cancel by the inverse horizontal step. If the segment is empty the two displayed carries agree. All quantities on the right are observed and their difference has modulus at most three. Thus compute every remaining total from the selected one, also if division is needed. This is the [earlier endpoint calculation](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/phase.md#two-integers-from-short-observations) on the interval instead of the whole row. Integrality of an inferred total is unnecessary.

Define the numbers
```math
 J=\tfrac16\max_i Z_i,\qquad U=\min_i Z_i .
```
Both $`S-J`$ and $`U-S`$ have nonnegative representations under every affordable refinement. The first counts the same cells with weights $`1-D_{\max}(x)/6`$ using digits at a maximizing height. The second uses $`D_{\min}(x)-1`$ at a minimizing height. The choices of heights are fixed by the endpoint readings. In both expressions one uses the intervening cells at the tested row and transports each individually. Their sum has conditional mass $`U-J`$, and
```math
 0\le U/6\le J\le \mathcal L[S]\le U .
 \qquad (5)
```

## Multiplication rule

For positive numbers $`z_1,\ldots,z_m`$, the evaluation through degree $m$ at this pivot obeys
```math
 \left|\mathcal L\left[\prod_{t=1}^m (1-S/z_t)\right]\right|
 \ \le\space
 \prod_{t=1}^m\max\{|1-J/z_t|,\ |1-U/z_t|\}.
 \qquad (6)
```

Indeed if $`U\gt J`$, replace each factor by its affine interpolation at $J$ and $U$, with weights $`(U-S)/(U-J)`$ and $`(S-J)/(U-J)`$. Each weight can be replaced by its nonnegative representation in a product. To see this, expand all other factors in that term, retain their actual choices, apply the one-factor identity conditionally and sum. Terms with a zero probability contribute zero. One may also have already replaced some factors. The agreement holds in the presence of all these readings. Thus the expanded product uses nonnegative weights of total mass one, as can be seen by summing the two possibilities at each step. Every endpoint product obeys (6). When $`J=U`$, each conditional first moment equals $U$, so factor-by-factor substitution gives the ordinary value at $U$.

The powers here are exactly the ordered choices **with replacement** in [the endpoint test](endpoint.md#separation). The extra information for (6) involves a vertical path and comparisons for each chosen cell. These are temporary readings in a single row calculation. The argument does not fix these observations during the induction over time.

## Relative precision for a long segment

Fix any rational $`0\lt\eta\lt1`$. There are effective integers $`L_\eta,A_\eta`$, depending only on $`\eta`$, such that
```math
 L\ge L_\eta,\quad U\ge A_\eta
 \quad\Longrightarrow\quad
 J\ge(1-\eta)U .
 \qquad (7)
```

For an explicit choice put $`\tau=\eta/16`$. Take $`L_\eta`$ so that on the circle of circumference $`\log6`$ the points $`i\log2`$, $`0\le i\le L_\eta`$, have all gaps less than $`\tau/4`$. One may find such a segment by searching for $`a\ge1,b\ge0`$ with $`0\lt|a\log2-b\log6|\lt \tau/4`$, and including enough positive multiples of $a$ for their steps to go once around the circle. Indeed the logarithm ratio is irrational by prime factorization. Subdivide the circle into intervals shorter than the tolerance and subtract two points in the same interval. Consecutive multiples of the resulting small positive or negative step have gaps at most its magnitude once they cover the circumference. Strict upper and positive lower bounds on a step can be found by rational log enclosures, searching by dovetailing, so this prescription is effective.

Take $`A_\eta\ge 12(L_\eta+1)/\tau`$. For positive $U$ all the measured $`Z_i`$ lie in $`[U,6U]`$ by (5). The carry equation implies
```math
 \log(Z_{i+1}/U)=\log(Z_i/U)+\log 2+e_i\pmod{\log 6},
 \qquad |e_i|\le 3/U .
```
Both arguments of the logarithms in the comparison of $`p_i Z_i`$ and $`q_i Z_{i+1}`$ are at least $U$. In the initial $`L_\eta`$ steps the accumulated error is at most $`\tau/4`$. The translated exact orbit comes within $`\tau/4`$ of $`\log 6-2\tau`$. The corresponding observed point therefore lies strictly inside the interval, above $`\log6-3\tau`$ without wrapping. For this $i$,
```math
 Z_i/6\ge e^{-3\tau}U\ge(1-3\tau)U .
```
This proves (7). The same argument works when the observed row is at the upper end because we use the entire segment in increasing height. No measurement of the absolute times inside this strip is needed.

The conclusion concerns **a relative bracket** on a formal count. It gives neither a fixed column identity nor an exact numeric rank. In particular it does not circumvent the ambiguity on genuine graphs in [WIDTH's marker example](https://github.com/amcnamara/research-complexity/blob/d4d13b516761a1211d4b06ac9dddf5598f203da1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-hidden/marker.md).
