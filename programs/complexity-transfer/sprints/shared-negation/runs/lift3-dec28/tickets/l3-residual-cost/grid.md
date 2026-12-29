# What forces the logarithmic factor in prefix replay?

**Scope.** This is a limit on a method of recovering two records. It does not bound the requested decision. The [interval method](interval.md) sees an initial segment of a producer word and the whole unary rank at each round. The following obstruction permits arbitrary queries of that kind, with no charge for arithmetic, interval search or lookup complexity.

## The ordered array

Let $`M=2^n`$ and $H=n+c$ with a fixed integer $`c\ge0`$, and put $`C=2^c`$. Suppose a code $`T(p,r)\in[0,2^H)`$ on the integer square $`0\le p,r\lt M`$ increases **strictly** in each coordinate. Require that its first $j$ bits depend only on $r$ and the first $`a_j`$ high bits of $p$, with $`0\le a_1\le\cdots\le a_H\le n`$. Earlier query answers can be used freely. A schedule with nondecreasing lengths bounds the prefix lengths of the whole code by induction. Then

```math
 \sum_{j=1}^H 2^{j-a_j}\ \le\ 2C(C+1). \qquad (1)
```

Fix any $p$. For a step from $r$ to $r+1$ let $t$ be the first position where the codes differ. Put $`l_j=2^{n-a_j}`$. Every first coordinate in the aligned block of $`l_t`$ integers containing $p$ has the same first $t$ code bits at $r$, and likewise at $r+1$. The two prefixes differ in increasing order. Thus the **least** code across the block at $r+1$ exceeds the **greatest** there at $r$. From the current column to the right end in the first row and from the left end to the current column in the second row there are $`l_t-1`$ additional strict steps altogether. Hence

```math
 T(p,r+1)-T(p,r)\ge l_t .
```

Let $`A_j`$ count these vertical steps with $`t\le j`$. A prefix of length $j$ can hold at most $`2^{H-j}`$ of the $M$ distinct codes on this column. Thus $`A_j\ge 2^j/C-1`$ and $`A_H=M-1`$. Set $`l_{H+1}=0`$. By summing differences,

```math
 \begin{aligned}
 CM&\gt\sum_{r=0}^{M-2}l_{t(r)}
 =\sum_{j=1}^{H}(l_j-l_{j+1})A_j\\[0pt]
 &\ge -l_1+\frac{1}{2C}\sum_{j=1}^H 2^j l_j .
 \end{aligned}
```

Since $`l_1\le M`$, division proves (1). In particular by the arithmetic-geometric mean inequality the average $`a_j-j`$ is at least $`\log_2 H-\log_2(2C(C+1))`$.

## From bits read to copies

Take the code to be the inputs of the new NOT gates in topological order. Before question $j$ suppose the layout keeps the first $`b_j`$ old producer bits and their complements permanently, then always **reruns** the successive stages through digit $`a_j`$ on fresh tentative substitutes, copying the layers after digits $`b_j+1,\ldots,a_j-1`$ when present. For now assume the code at fixed $r$ along adjacent $p$ is nondecreasing, with a comparable pair of raw words available at each such step. Assume also that it depends only on the two coordinates. On a step that increases the $`b_j`$-bit prefix of $p$, one of its complements must fall. If all $j-1$ previous new NOT inputs agree, the circuit built so far is monotone along that step after fixing their outputs. Hence the previous code prefix must strictly increase at least $`2^{b_j}-1`$ times and $`b_j\le j-1`$.

The total number of freshly traversed layers, including repetitions, is at least

```math
 \sum_j\max(0,a_j-b_j-1)\ \ge\space
 H\big(\log_2 H-\log_2(2C(C+1))\big).
```

Thus identical large, immediately used layers after each of the first $n-1$ digits cost an average factor $`\Omega(\log n)`$ in **this layout**. This matches the order of [the upper estimate](price.md) on the balanced square. Another accounting can avoid the premise that each such layer needs a fresh copy. Even computing a complementary pair of cofactors once suffices if all those gates use only the immediate preceding substitute besides raw inputs. The proof also assumes a nondecreasing traversal schedule. Using the maximum prefix so far in (1) would not charge an isolated long traversal again.

## Realize the test with the actual weight rank

In [the port model](interval.md) let $`m=1+\lfloor P/w\rfloor`$ as before and choose $`n=\lfloor\log_2 m\rfloor-2`$. For large orders $`w\ge2`$. Force every zero star present, using $v=P/16$ ports. Choose $M-1$ other ports to encode $p$ by their count. The remaining ports are filler. Set $`R=2M+r`$. At each cell use exactly $`Rw-v-p`$ filler ports. This lies between zero and $`P-v-(M-1)`$, since $`mw/4\le 2Mw`$, $`mw\gt P`$, $`M=o(P)`$ and $`3M\le m-1`$. To realize one horizontal edge, add one of the count ports without changing filler. The weight goes from $Rw$ to $Rw+1$ with unchanged rank. For a vertical edge add $w$ filler ports. A different representative of a cell may be used for each edge. Requiring **one** chain for a whole row would fail at width $w$. It is essential here that the code is a function only of $p,r$ on these representatives.

On each such edge the NOT input code is nondecreasing, since the first differing NOT input is monotone with all previous NOT outputs fixed. If either one-hot flags for both coordinates or just the complementary digits of both integers are to be returned, some requested bit falls at each step. This forces strict increase as in (1). Asking for just the positive digits of each integer still forces strict increase between every two consecutive even indices, via the intervening odd index. Restrict to even $p,r$ and drop the constant low bit. This changes $n,c$ by one and preserves the obstruction. A single artificial output that accepts exactly the even-even cells also forces this on the even subgrid, via a drop to the intervening cell on each axis.

For a residual of $`k\le k_0+O(1)`$ one can even place the producer experiment on unused inputs of its circuit. Compute the conjunction $J$ of all zero stars and its complement at one NOT. Use $`\max(n,k)`$ further NOTs, each with a producer selected by these two rails. At $J=0$ use the original producer with earlier outputs substituted, padding zeros. At $J=1$ use the next digit of $p$ and then zero padding. A positive threshold table and prefix flags implement the digit by testing the midpoint of the current interval, as in [the source selector](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost). The switch and selector cost $`O(P^2)`$ extra gates. Any desired padding between cuts costs its full gate count and needs that much slack. The entire expensive block can feed all later producers via redundant masked wires. This intervention is conditional on the original residual and the stated room. The array inequality itself needs neither.

**First failed implication for the decision.** At $J=1$ the all-zero addresses form a coherent assignment and the zero response at each vertex succeeds already in its singleton. Therefore $`F_-=1`$ and the completed decision is one everywhere on this array, even preserving the full formula $`F_-\lor(F_+\land G)`$. All such inputs are outside $Z$. The extra experiment can simply be deleted, restoring the supplied $G$ on the remaining promise. The code need neither distinguish adjacent cells nor be a function of the array coordinates. The one-bit artificial test is not among the required answers. No lower bound here prevents joint computation at linear cost by a different method.

[grid.py](grid.py) uses [replay.py](replay.py). Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/grid.py`. It tests the gap and (1) on all 196 strictly increasing two-by-two arrays with three-bit labels, 87,380 cells of the interval search through eight digits, and 262,144 filler and rank counts on four finite parameter choices. The general obstruction is a hand proof.
