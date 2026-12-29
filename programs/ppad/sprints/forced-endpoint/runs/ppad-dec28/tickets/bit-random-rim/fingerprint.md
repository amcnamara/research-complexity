# When a random equality test saves two bits

Consider the same full address, constant-width scan and radius-nine rim as in [the product construction](products.md). One order is fixed before drawing any coins. The transition tables may share randomness independent of the candidate. Here we charge random preparation separately from live state. [The shared-choice bound](sharing.md) also treats the convention in which the seed must be kept in the live state.

If the inverse of the change is affine over the binary field with bounded row size, **fourteen bits suffice**. This includes all whole-cube bijections of forward or inverse row size at most two with the required two-way bounds. Indeed every output of a bijection is balanced under uniform input. On two input bits a balanced truth table has two ones, hence is affine. The one-input case is immediate. An affine bijection has affine inverse, and fixing zero removes its translation.

The class of linear involutions with two-input rows already requires fourteen. The 22 diagonal rows are [the 26 rows](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/Cover.lean) except for numbers $`2,5,10,13`$. The twelve remaining pairs among the first sixteen rows together with rows 22 and 23 are pairwise disjoint. [One graph and a two-input change](products.md#physical-word) realize every missed diagonal row as the independence test, so [the width bound](index.md) applies even when the layout is chosen for the graph and the change.

## One placement and the real address

Take these bit numbers, using the same selection for both selectors.

```math
\{9,12,33,37,39,63,70,74,80,104,106,111,131,137\}.
```

Use the [residue and range filter](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md#interior-comparisons) with $`N=2^{m-1}`$. Handle $`N=1`$ by a constant table. In the other dimensions require the following for one of the four offsets and selectors $`(a,b,o)`$.

```math
\begin{aligned}
X&=48N+16i+a,\qquad Y=1+16j+b,\qquad i\equiv j\pmod4,\\[0pt]
48N&\le X\lt80N,\qquad 0\le Y\lt40N.
\end{aligned}
```

Using the type, check whether the selected bits occur on a yes word in the finite window table. [The mask check](fingerprint.py) verifies the following facts using the pinned full-word enumeration.

* For each type the mask separates all diagonal yes and no patterns.
* At type $T$ it also separates all opposite off-diagonal patterns of either order.
* At $`Y\lt9`$, for **every** type and every yes word there is a selected zero at a site forced to have both bits one by the outside rule.

Thus the table settles $T$ exactly, including $`b=15`$ where the vertical offset produces a carry. For $`B,R,L`$ additionally require $`Y\lt32N`$, using the high bits. In these three cases the table is conclusive if $`i=j`$, and if $`i\ne j`$ the triangle cannot be full. It remains to enforce equality for these cases. All the type, selector and range decisions take at most the low six and top four bits of each axis and the selector. For inverse row bound $b'$ the union of the inverse supports for these and the fourteen measurements has size at most $`35b'`$. Retain these physical positions when encountered during the one scan, even before the type is known.

With the additional range test, $`0\le i,j\lt2N`$. The low $`m-1`$ bits of $i$ are the corresponding bits of $`\lfloor X/16\rfloor`$, since $`3N`$ is a multiple of $N$. Its high bit is the literal horizontal half bit. The low $m$ bits of $`\lfloor Y/16\rfloor`$ give all of $j$ since $`1+b\lt16`$. Hence $`v=i\oplus j`$ is the value of a **fixed linear projection** of the raw address on these three types. Use these same positions without testing the type in advance and ignore the result at $T$.

## Preparing and applying the two tests

Draw two independent uniform $m$-bit rows. For each row $r$ the bit $`r\cdot v`$ is affine in the physical word since the inverse is affine. For any fixed nonzero $v$, toggling one coefficient where $v$ has a one pairs the outcomes. Thus both tests vanish with probability $`1/4`$ and at $`v=0`$ they always vanish. Require both to vanish when equality is needed. True full triangles are accepted surely and each negative candidate has false-positive probability at most $`1/4`$. The guarantee concerns each legal candidate separately. There is no requirement to draw one table that is correct for all candidates at once.

Compose the two rows with the named inverse rows by adding their coefficients modulo two, including the constant term if needed. Each physical slot now carries two predetermined coefficients, even when an original input occurs in arbitrarily many forward outputs. Charge the $`2m`$ public random bits, the $`O(m)`$ bits for the prepared coefficients and the work to produce them. With fixed locality, the named rows and the order require $`O(m\log(m+1))`$ printed bits. Composition takes $`O(m)`$ indexed additions and polynomial bit time. Every step needs just the two prepared updates and its deterministic instructions. Reading the complete order and transition tape costs $`O(m\log(m+1))`$ description bits. Each of the $`d=2(m+6)+1+14`$ candidate positions is probed once. A fixed selection table repeated in the word adds its full length. The live state uses at most $`35b'+O(1)`$ bits including the two parity accumulators. Lookup, sign and final verdict are computed from that state. There is no candidate-dependent storage outside the state.

A further sufficient case allows the inverse to be affine once a fixed constant number $c$ of physical bits are specified. Prepare the tests for each of their $`2^c`$ settings with the same random rows. Run the accumulators in parallel and store the $c$ bits during the scan to select the correct pair at the end. This multiplies preparation and accumulator costs by at most $`2^c`$ and preserves one common order. For instance, unrestricted fan-out from one control into nonlinear terms need not be expensive.

## The earlier exact tests

There is a related failure of a direct randomized lower-bound argument. On the [earlier consistency restrictions](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/realize.md#data-and-change-of-coordinates) the condition was $`z=\delta x`$ with $`(\delta x)_{uv}=x_u\oplus x_v`$. Two random rows of $`z\oplus\delta x`$ can be expanded into physical parity tests by the same calculation. This handles those restricted comparisons, including their fixed complements, with one order and one-sided error. It does not classify all legal words in those graphs. The [new restriction](products.md) is a product test on a full cube of truthful words. Its induced queries give the same experiment for every random table.

[Fingerprint.lean](Fingerprint.lean) checks the balanced truth-table condition and the two-test count under the toggle bijection. [fingerprint.py](fingerprint.py) verifies the placement, including the two orders of separated windows at $T$, and compiles test rows on real address fields under a change with a single high-use control.
