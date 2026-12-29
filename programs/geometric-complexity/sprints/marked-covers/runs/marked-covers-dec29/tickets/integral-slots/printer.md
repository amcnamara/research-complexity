# The reflected printer changes the supplied homology at every parameter

Use the [same supplied input](slot.md#a-fixed-supplied-tuple-and-literal-size) at $n=1$, including its $33$ letters, four cap colors and first upper port down. Use exactly [the reflected rows](../one-filling/filling.py) at `f43b7c758c35b268fc197567d34049784a906350`. There is no width stabilization. For every **positive even** parameter $T$ one of the following happens on this single input.

* If $`30\nmid T`$, the supplied tuple fails a bottom cap.
* If $`T=30t`$, the tuple still gives the matched connected five-sheeted cover. Its integral first homology is finite and its order is strictly increasing from the input order $37632$ at $t=0$. It grows as $`\Theta(N^{264})`$ in the literal output crossing count $`N=58020t+13`$ for $`t\ge1`$.

In particular no choice of admissible parameter, even one made after seeing this input, gives the requested integral strengthening of this printer. The example concerns the prescribed matching. It does not exclude changing the construction. We use $t=0$ only for evaluating a polynomial on the original word.

## The actual words

Index the prefix by the original letters with parallel empty slots in the even and odd rows of each pair. A prefix slot with original signed exponent $`e\in\{0,1,-1\}`$ gets $4T+e$. The corresponding empty slot in the reversed wing gets $`(2e-4)T`$. The fifteen middle rows have exponents $-2T$ except the eighth with $-4T$. There are $514$ slots, including $231$ on each wing. The original exponent sum is $13$. Counting gives $1934T+13$ crossings for positive even $T$.

Increasing $T$ by $30$ changes every exponent by a multiple of $60$. At all cuts, an involution tuple here propagates in $A_5$ of exponent $30$, so even without assuming closure the labels and downward path permutations are unchanged by [the framed identity](../framed-period/period.md#the-two-physical-strands). Checking the literal outputs at the even residues $2$ through $28$ gives first failed bottom pair number two at $16,28$ and number one elsewhere. At $T=30t$ the same identity compares with the original word, including the preferred surgery. The nontrivial cover uses the unchanged $28$-bit tuple. The writhe is $`w=9+13380t`$ by adding each slot exponent times the product of its strand signs. The signs are independent of $t$ by parity.

## Why one minor gives the full integral group order

Write $A,B,C,E$ for the successive five-row blocks of lifted bottom products and $F$ for the five lifted rows of the filling $`f=m\lambda^{15}`$. Here $m$ denotes the first meridian word with sheet permutation $M=21435$, $\lambda=m^{-w}U$ and $U$ is the raw path. Use the sixteen columns of [the tree contraction](slot.md#replay-and-limits). The lifts start at sheets one through five. We keep exactly the one-based rows

```math
1,\ldots,11,\ 14,\ 15,\ 21,\ 23,\ 25.
```

There are two identities of integral chains.

1. $`A_i+B_i+C_i+E_i=0`$ since the product of all arcs is unchanged from the top and every pair closes on sheets.
2. Define $`D_i=A_{M(i)}+B_i+C_{p(i)}+E_{q(i)}`$ for $`p=14352`$, $`q=43521`$. Then $`F_{M(i)}-F_i=D_i`$.

For the second identity, denote the lifted edge vector of a word $g$ from sheet $i$ by $[g]_i$ and its endpoint by $g(i)$ in traversal order. Work in the free edge group of **chains**, before imposing the relators. Along each oriented strand with transport $s$ the ordinary meridian words at its ends satisfy $`x_{\rm in}s=sx_{\rm out}`$. Therefore $`[mU]_i-[Um]_i`$ telescopes to the errors at the caps. The top errors vanish identically. At a bottom pair let $x$ be the geometric downward label and $y$ the geometric label on the strand used upward. The error at the sheet $h$ reached by the preceding path is $`[x]_h-[y^{-1}]_h=[xy]_h`$. For the left strand down this is the bottom product at $h$. For the right strand down it equals $`[yx]_{x(h)}`$ by cycling the closed path. This explains the start shifts in $D$. For reproducibility, the top strand names at bottom in order are $`2,3,7,1,4,6,5,8`$. Tracing the incoming prefixes, followed by the extra $x$ just when the down strand is on the right, gives

| Bottom pair | Index of the down strand at bottom | Five shifted starts |
|---|---:|---|
| 1 | 2 | $21435$ |
| 2 | 4 | $12345$ |
| 3 | 6 | $14352$ |
| 4 | 8 | $43521$ |

The starts are independent of $t$. Thus $`[mU]_i-[Um]_i=D_i`$. Both $m$ and $\lambda$ act by $M$, and $w$ is odd. Commuting $m$ past the first $m$ of $f$ and then the fifteen copies of $\lambda$ gives

```math
F_{M(i)}-F_i=[mf]_i-[fm]_i
=\sum_{j=0}^{14} D_{M^{1+j-w}(i)}=8D_i+7D_{M(i)}.
```

Adding the identity with $i$ replaced by $M(i)$ gives $`15(D_i+D_{M(i)})=0`$. These are vectors of integers. Hence $`D_i+D_{M(i)}=0`$ and the second identity follows, including $D_5=0$. No division in the filled homology group is involved.

Eliminate $E$ with the first identity. Then $D_5=0$ solves for $C_2$ with coefficient one, and $D_1+D_2=0$ solves for $C_3$ with coefficient minus one. Finally recover $F_2,F_4$ from $F_1,F_3$ and $D_1,D_3$. This proves that the retained rows span the whole relation lattice. Let $g(t)$ be the signed determinant in the listed order and the original column order. Whenever nonzero, its absolute value is exactly the order sought.

## A short exclusion independent of the degree calculation

The entries, hence $g$, are integer polynomials in $t$. To see this, evaluate paths as endpoint permutations and integral edge vectors. For fixed permutations, concatenating and inverting paths are linear operations on their edge vectors. In a slot, separate the original exponent from the extra $`2d=60ct`$ half-twists. The entering labels $x,y$ and their product $h=xy$ have permutations of orders dividing $30$. Thus the extra full twists conjugate by $`h^d`$ and add transports $`x^{-d}h^d,y^{-d}h^d`$ on the two strands. For each of the three powers the edge vector is $t$ times a fixed integral linear function of the entering vectors, since the power at $t=1$ returns to its starting sheet. This also works for negative powers. Deal with the fixed original letter after these full twists. The writhe correction has the same property by parity. This proves polynomiality with integer coefficients by induction.

The input determinant is $`g(0)=-37632`$. Here are the exact small residues from [the replay](reflected.py).

```text
t           0   1   2   3   4   5   6   7   8   9  10  11
g mod 121 120 117  37  72  69  81 104  79 103   9  40 109
g mod 11   10   7   4   6   3   4   5   2   4   9   7  10
```

Every residue modulo $11$ gives nonzero determinant. None of the ten nonzero arguments gives either sign of $g(0)$ modulo $11$. At a multiple of $11$ only the original sign is possible. Yet $`(g(t)-g(0))/t`$ is an integer polynomial with constant coefficient congruent to $`(109-120)/11=-1`$ modulo $11$, by evaluating at $t=11$. It cannot vanish at any multiple of $11$. This excludes equality of orders for every nonzero $t$.

## An a priori degree bound

We bound the determinant degree before looking at its differences. For each input column, propagate scalar cochain values on all five lifts of each current arc. In a slot the effect on the **arcs** alone has matrix $`L+tR`$. The part proportional to $t$ comes from conjugation by $h^d$, followed by the fixed letter. In particular it factors through the vector $z$ of five evaluations of $`h^{30c}`$, constant on the cycles of the permutation of $h$. Before applying the fixed letter the two additional arc vectors are $`z\circ x-z`$ and $`z\circ y-z`$ using the endpoint permutations. Thus the rank of $R$ is at most

```math
\#\{\text{cycles of }xy\}-\#\{\text{orbits of }\langle x,y\rangle\}.
```

Indeed vectors constant on the joint orbits are killed. The two entering permutations are double transpositions. For product one they coincide, giving bound two. For order two they generate a Klein four with a shared fixed point, giving bound one. For order three the orbits are the triple and the remaining pair, since either involution inverts the three-cycle and must swap the other two sheets as well. This gives bound one. For order five the bound is zero. All product orders can be counted on the unexpanded word, visiting even the empty slots.

| Product order | Slots | Rank bound per slot |
|---:|---:|---:|
| 1 | 276 | 2 |
| 2 | 8 | 1 |
| 3 | 40 | 1 |
| 5 | 190 | 0 |

For clarity, summing these ranks controls a determinant despite repeated multiplication of matrices. Factor each $`R=VW`$ over the rationals with inner dimension at most its bound. Introduce that many auxiliary variables $u$ in the slot, impose $`u=tWv`$ for the incoming vector $v$, and propagate $`Lv+Vu`$. All arc values are then **constant linear forms** in the original variables and the earlier auxiliary variables, with no explicit parameter. The auxiliary block is unit lower triangular, so eliminating the auxiliaries changes no determinant when the rows and columns are appended in matching order.

The cap rows use no explicit $t$ in this system. The three selected filling rows are at most affine in $t$ with the auxiliaries kept. Indeed each slot's raw path increment is affine in $t$ on its incoming arcs, including the terms from the individual strand powers. It contributes additively with fixed permutations to the total path and never feeds back into the arc computation. The writhe correction uses only the initial meridian, and taking the fifteenth power sums through known sheets. Thus at most

```math
2\cdot276+8+40+3=603
```

rows of the enlarged matrix involve $t$, all affinely. This proves $`\deg g\le603`$.

## Exact growth and coverage

Evaluate $g$ at $0$ through $603$ by integral lifted words and fraction-free elimination, then take consecutive differences by subtraction. The reproducible result is

```math
\Delta^j g(0)\lt0\quad(0\le j\le264),\qquad
\Delta^j g(0)=0\quad(265\le j\le603).
```

Hence $`-g(t)=\sum_{j=0}^{264}(-\Delta^j g(0))\binom{t}{j}`$ is positive and strictly increasing on nonnegative integers. Its degree is exactly $264$. At parameters $30$ and $60$ the orders have $583$ and $662$ decimal digits, respectively. The linear crossing count gives the claimed asymptotic. This is a property of the fixed example, with no optimality claim for other inputs or printers.

From the root with Python 3.12 or later, run

```sh
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/integral-slots"
rev=f43b7c758c35b268fc197567d34049784a906350
git diff --exit-code "$rev" -- "$t/one-filling/filling.py" "$t/planted-orbit/transport.py" "$t/planted-orbit/trace_check.py"
PYTHONPATH="$t/one-filling:$t/planted-orbit" python3 -B "$d/reflected.py" --literal --degree
```

Omit both flags for the short check. The executable calls [the pinned emitter](../one-filling/filling.py) for the failed cap tests. The literal option also walks all $58033$ and $116053$ crossings individually at the two smallest closing parameters, comparing all $400$ entries each with the block formula in [walk.py](walk.py). The degree option verifies every stated difference and checks the row identities at every sample. These finite calculations use Python integers. The proof of uniformity and interpretation of the presentation are mathematical arguments pending independent review. The [annulus formalization](Annulus.lean) concerns the separate local insertion.
