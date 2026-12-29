# The price of omitting the low winding bit

**Candidate for [mass and alternative](../../../../../../OBLIGATIONS.md).** Let $`q\ge4`$ be a power of two. At cap $`3q`$ with one supplied right negative, one-third margin and no seam reads, the least total order using **only even winding orders** is

```math
 \boxed{3q+2}.
```

Two extra orders always suffice relative to the $`3q`$ budget in the [odd interaction problem](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/result.md). The lower bound already holds at cap $`3q-1`$. In contrast, if the **actual** population is fixed at $`3q`$, the exact order is only $`2q`$. The latter expansion cannot be used across the capped family.

There is a common argument for all dyadic scales. Write $`q=mh`$ with $`m,h\ge2`$ powers of two. When the winding order is required to be divisible by $h$, but the two other orders are arbitrary, the exact minimum for cap $n$ is

```math
 \boxed{3q+h\qquad\text{for }3q-h+1\le n\le3q.}
```

Thus for $`q\ge8`$ an optimal even-order expansion at the top cap must use some winding order congruent to two modulo four. Requiring multiples of four costs $`3q+4`$. These are costs in the stated coordinates.

## Model

Use the [fixed triangulated square](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#setting) of side $`9L`$, $`8\mid L`$, $`L\ge128n`$, split vertically. Full faces have all three colours, with sign given by their counterclockwise cyclic order. The boundary has total signed winding one. Put

```math
 (A,B,E,F)=(R_+,L_-,L_+,R_-),\quad
 k=A+E,\quad B+F=k-1,\quad D=A-F,\quad W=D-1+4q.
```

Supply one right negative address and sign, hence $`F\ge1`$. After seeing it, choose a single deterministic binary expansion in products

```math
 C_i(B) C_j(F) C_l(W),\qquad C_a(v)=\binom va\bmod 2,\qquad h\mid l .
```

Charge the largest $`i+j+l`$ with nonzero coefficient after cancellation. Minimize this for each supplied address, then take the worst. We also get the same answer for a single expansion on all count triples. Require $`[D\gt0]`$ on **every** compatible placement of **every** population $`k\le n`$ with $`3|2D-1|\ge2k-1`$. All other values are free. No seam reads, extra witnesses, population input, randomness or auxiliary variables are supplied.

## Upper bound

The [construction](construction.md) rounds $`B,F,W`$ down in blocks of size $h$. The induced margin can be one unit weaker than the original margin at the smaller scale. This defeats simply scaling the earlier polynomial, even on one of the lower-bound rows.

On even rounded winding the new formula uses twice the alternating digit function at half the argument. Its negative-input estimate recovers the lost slack. On odd rounded winding it reflects the two counts and winding, applies the same formula and complements the output. Selection costs one order on the quotients, hence $h$ in the raw counts. The formula never uses any discarded winding digit. It costs $`3q+h`$ and works simultaneously with no supply at all. It therefore works after **any** legal supply, including a positive one, at every admissible placement.

## Lower bound with the same supplied address

We use the [eight-row obstruction](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/rounded.md#an-eight-row-obstruction-at-every-scale). Its lower bound is prior. Here [Lower.lean](Lower.lean) checks the extension from its scaled cancellation to the original orders, the raw row constraints, the two answer values and arbitrary finite sums. The table gives $`B,F`$ and two windings with those counts. The last column lists the corresponding answers in order.

| $B$ | $F$ | First $W$ | Second $W$ | Answers |
| --- | --- | --- | --- | --- |
| $0$ | $`3q-h`$ | $`q+h-1`$ | $`3q`$ | $`0,0`$ |
| $`q-h`$ | $q$ | $`3q-1`$ | $`5q-h`$ | $`0,1`$ |
| $q$ | $`q-h`$ | $`3q+h-1`$ | $`5q`$ | $`0,1`$ |
| $`2q-h`$ | $q$ | $`3q-1`$ | $`5q-1`$ | $`0,1`$ |

Recover $`A=F+W-4q+1`$ and $`E=B+4q-W`$. They are nonnegative and $`F\ge1`$. The first and last pairs have population $`3q-h+1`$ with winning excess $`\max(D-1,-D)`$ at least $`q-1`$. The other pairs have population $`2q-h+1`$ with excess at least $`q-h`$. In each case $k$ is at most three times this excess plus two because $`h\ge2`$ and $`q\ge2h`$. This proves the margin.

For the grid realization fix the first slot to a right negative. Use the [independent position construction](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound) to place $`(A,B,E,F-1)`$ other faces. Four disjoint pools of $`2n`$ slots realize arbitrary subsets of each required size. Each selected slot creates precisely the designated face, and the intervening strips add none. Only the supplied address must agree across all rows. The seam is not observed. Hence an expansion selected separately for that one address must pass all eight rows.

For a term of total order below $`3q+h`$ with $`h\mid l`$, both $i$ and $j$ must also be multiples of $h$ to contribute, since $`B,F`$ have zero lower digits. Divide all orders by $h$, giving $`I,J,K`$ with $`I+J+K\le3m`$. By the binary digit criterion the factors now test $`B/h,F/h,\lfloor W/h\rfloor`$. The first winding quotients are $`m,3m-1,3m,3m-1`$, and the second is always larger by $`2m`$.

Within each pair, summing the winding factors kills $`K\lt2m`$ and otherwise gives $`C_{K-2m}`$ at the first quotient. This follows by multiplying the binomial generating series by $`1+X^{2m}`$. The resulting four products have total order at most $m$. If $`I\lt m`$, compare the first pair with the third and the second with the fourth. The first count changes by $m$ and the other two arguments by zero or $`2m`$ in absolute value, leaving the products unchanged. If $`I=m`$ the other two orders vanish, and each comparison contributes one, again zero in total. Thus every allowed column sums to zero. The target has three ones. This proves necessity without any completion assumption.

## A check on the population quantifier

At fixed $`k=3q`$ the exact cost is $`2q`$ even under the divisibility condition. The earlier [fixed-population formula](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/binary.md#why-the-cap-cannot-be-treated-as-the-population) uses $A$, which contains the winding. For this restriction a direct formula in the required coordinates is

```math
 C_{2q}(B)+C_q(B) C_q(W).
```

Indeed the margin forces $`D-1\ge q`$ or $`-D\ge q`$. Thus $`B\lt q`$ forces zero, and $`B\ge2q`$ forces one because $`F\lt q`$. For $`q\le B\lt2q`$ we also have $`q\le F\lt2q`$. Positive answers have $`5q\le W\lt6q`$ and negative answers $`2q\le W\lt3q`$. The $q$ bit distinguishes them. This formula fails already at $`(B,F,W)=(0,1,4q)`$, a promised one at population two with the requisite supply.

For necessity, set $`F=3q-1-B`$ and use the four $`(B,W)`$ pairs

```math
 (0,q),\quad(0,2q),\quad(q,5q),\quad(q,2q).
```

All are feasible with the same supplied address and just the third has answer one. Below total order $`2q`$, either $`l\lt q`$ and the two winding factors at each fixed $B$ agree, or $`i+j\lt q`$ and the two count factors agree across the change in $B$. In the latter case $q$ and $`5q`$ also agree for all orders below $`2q`$. Thus every such column cancels even without a restriction on $l$. The capped problem requires a common extension across populations, which is precisely what this cheaper comparison omits.

## Scope

The upper expansion lifts to a polynomial on labelled indicators by [coefficient extraction](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#the-polynomial). The reverse passage through the [integral count projection](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#extracting-counts-without-averaging) preserves total order but does not impose the required divisibility. The lower bound here concerns the specified expansion. It does not yield a larger bound for unrestricted labelled polynomials, coefficient mass or physical gate reuse. Literal agreement that all full faces occupy the same half would already reveal the answer from one supplied face.

For $`p=\lceil\log_2(9L+1)\rceil`$ the parent realization uses $`O((n+p)p)`$ bounded fan-in gates and $`O((n+p)p\log(n+p+1))`$ bits of printed wiring, plus $`O(p)`$ supply bits. At $`L=\Theta(n^2)`$ reading the whole seam takes polynomial time. At $`L=4\cdot2^a`$ with $`n=\Theta(a)`$ it can be exponentially long even with $`O(a^2)`$ gates. In either regime a decision procedure can inspect the printed gates, an operation absent here. This proof makes no unrestricted complexity claim. [Checks and prior work](evidence.md) record the verification boundaries.
