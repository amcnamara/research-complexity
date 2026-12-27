# An obstruction that allows a new map in every cell

## Input and price

Let $f$ be any increasing bit on $n$ inputs with a circuit of cost $s$ containing at most one NOT. Write $`f=A\lor(B\land\neg G)`$ with $`A\le B`$ the two frozen positive branches. A dummy guard is harmless for a positive source. Pay for binary AND and OR and every unary NOT once, with free constants, wires, fan-out and depth. All choices are nonuniform. Use $`S_0`$ for minimum positive size over all redesigns.

Expand each input by an $`r\times r`$ array. Every entry is a majority on its own $M$ fresh raw bits, $M$ odd. Read an array by OR of the row ANDs. Denote the decoder by $D$, the expanded function by $`F=f\circ D`$ and the new raw length by $`l=nr^2 M`$. This is still a one-NOT source. Produce each array answer once, sharing it at all uses. The full source costs at most

```math
s_* =s+O(l\log^2(2M)).
\qquad (3)
```

For instance use a bitonic sorting network padded to a power of two for each majority, each comparator one OR and one AND. Taking one output gives the required threshold. The row and column computation costs at most $`nr^2`$ gates. After a projection to original variables the branches $`A\circ D,B\circ D`$ can also be supplied directly as $A,B$ at total price at most $2s$ when $D$ becomes the identity.

Use as live sets $Y,Z$ the true and false inputs of $F$ on which $`A(D)=0,\ B(D)=1`$. Choose $a$ positive row masks $`R_i`$ and $b$ positive column masks $`C_j`$ on raw inputs, joint price $v$, $`a,b\ge1`$. Every live true point passes some row and every live false point fails some column. A cell $ij$ uses the two live sets restricted to $`R_i=1,C_j=0`$. A single cell may take constant masks one and zero.

In **each** cell independently allow a new positive encoder $P$ to $N$ labels and a new increasing bit $g$ on the independent label cube, with positive circuits for $`g\lor K,g\land K`$ and $`K=[|y|\ge p]`$ for any split. Require $`g(P(x))=F(x)`$ only on the cell's two sets. Everywhere else on the independent cube the two clip identities and monotonicity of $g$ are still required. Write $`N_{ij},u_{ij}`$ for the length and joint circuit price including encoder, clips and threshold. One may take the price of the entire shared DAG as each $`u_{ij}`$ if needed. The bound below even allows the encoder free, since for the proof only its specifications on the two sets are needed.

For each label $k$ of this cell form the pair

```math
Y_k=\{y\in Y:R_i(y)=1,\ C_j(y)=0,\ P_k(y)=1\},\quad
Z_k=\{z\in Z:R_i(z)=1,\ C_j(z)=0,\ P_k(z)=0\}.
\qquad (4)
```

Require at least **one** of the two [witness widths](pivots.md#which-witnesses-suffice) for (4) to be at most $`M/32`$. The choice of side may differ for each label and cell. The witnesses can depend on the individual word. No short description of the whole witness family is required. This includes a port with either short zero certificates or short one certificates on the full cube, and permits arbitrarily large certificates away from the live task.

## Finite estimate

Let $`L=\sum_{ij} N_{ij}`$. Suppose $`8^h\ge4L`$ for some positive integer $h$ and $`r\ge16h`$. Then

```math
S_0(f)\ \le\ 2s+16\left(ab(1+v)+\sum_{ij}(N_{ij}+u_{ij})\right).
\qquad (5)
```

**Where off-image agreement enters.** For each label let $`Q_k`$ be the semantic separator of (4) from [the witness argument](pivots.md#which-witnesses-suffice). Then on a true cell point $`P(y)\le Q(y)`$ and on a false cell point $`Q(z)\le P(z)`$. Hence $`g(Q)`$ has the required answers by monotonicity on the **whole** independent cube. The new words may never have been encoded. It would not suffice for the selected output to be increasing only on the old image. In particular all the signals

```math
J_{ij}=C_j\lor(R_i\land g(Q))
```

are increasing. Directly on every input,

```math
F=A(D)\lor\left(B(D)\land\bigvee_i\bigwedge_j J_{ij}\right).
\qquad (6)
```

On a live true input one row passes, and each column there either passes or gives a true cell value. On a live false input choose one failing column. In that column each row either fails or gives a false cell value.

**One restriction for all cells.** Apply [the simultaneous estimate (2)](pivots.md#simultaneous-cost) to all $L$ semantic separators. Each majority becomes the independent entry variable of its array. Let $`c_{ij}`$ be the new positive price of all the restricted separators in cell $ij$. Then $`\sum c_{ij}\le5L`$ and all their zero and one certificate sizes are at most $h$. The masks restrict for free and the output on the arrays is still the OR-of-AND substitution in $f$. At this point each signal has two positive branches on the arrays costing at most $`v+u_{ij}+c_{ij}+2`$ gates apiece. The threshold for selecting them reads the new $Q$. The low branch uses the lower clip and the high branch uses the upper clip. These evaluations use both identities off the original image.

**Outer arrays.** For clarity we detail the small-tree estimate used here from [the earlier array comparison (21)–(22)](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/ports.md#choosing-a-split-after-seeing-all-the-random-choices). Choose independently one row and one column per array. For the original input $x$, the lower representation $`\ell(x)`$ fills the chosen row with its bit and the rest with zeros. The upper representation $`u(x)`$ fills the chosen column with its bit and the rest with ones. The two maps are ordered and both decode to $x$.

Consider one cell signal. On a face fixing some original bits, fix their whole arrays at the lower representation of those bits. On the remaining arrays compare the score $`|Q|`$ at the lower representation of all ones to its score at the upper representation of all zeros. If the former is no larger than the latter, either the lower trial is always below the threshold, or the upper trial is always at least the threshold. Use the appropriate positive branch on that trial. For every input on the face the trial lies between the full lower and upper representations, including the fixed arrays. Thus its value lies between those two values of the signal.

Otherwise query one unfixed original bit and continue on both faces. For the minimum possible worst depth $H$ of this procedure after seeing the choices, the tail satisfies

```math
\Pr[H\ge d]\le(4h/r)^d\le 4^{-d}.
\qquad (7)
```

Indeed at a subproblem discard constant labels, adjusting the threshold, and choose certificates at all zeros and all ones of the remaining arrays for each nonconstant label. A one at the lower extreme needs a chosen row to hit a zero certificate. A zero at the upper extreme needs a chosen column to hit a one certificate. If the first score is larger then the number of hits counted with multiplicity exceeds the number of nonconstant labels. There are at most $2h$ candidate incidences per label, each with hit probability $1/r$. If $`H\ge d+1`$, every such hit has at least one child of depth at least $d$ on querying its array. Exposing the row and column just there leaves all other choices independent, and that child has the same certificate bounds after fixing its block. By induction from depth zero, the expected number of hits with a deep child per nonconstant label is at most $`(2h/r)\cdot2(4h/r)^d`$. This proves (7). With no nonconstant labels no split is needed.

At a query to $`x_i`$ merge the two child circuits by $`Z_0\lor(x_i\land Z_1)`$. At one the zero child cannot spoil the upper bound, by monotonicity of the upper representation and signal. At zero it gives its own bounds. Thus the merged circuit stays between the two signal values. This is [the positive merge](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/proof.md#4-positive-recombination-and-sharing).

For each signal $`\mathbb E2^H\le3/2`$ by (7), so its expected gate cost is at most $`(3/2)(v+u_{ij}+c_{ij}+4)`$ including merges. Use the **same** row and column choices for all cells, with different trees and trials allowed. The positive outer operations in (6), using the original $A,B$, place the final answer between the two evaluations of $F$, which coincide. The remaining cost is at most $`2s+ab+2`$. Some common choice meets the sum of the expectations, which gives (5). This argument pays for each constructed copy, even if the offered circuit shared all its gates. No randomness remains in the answer.

**One cell.** Here a tree on the outer arrays is unnecessary. The expected lower extreme score minus upper extreme score is nonpositive, by the same two certificate estimates for each nonconstant label. Choose one realization with ordered scores and use the corresponding single branch. This already proves the essential bound for a completely redesigned individual map satisfying (4).
