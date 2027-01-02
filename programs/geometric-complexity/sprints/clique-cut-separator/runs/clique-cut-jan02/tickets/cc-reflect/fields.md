# Which part of a full payment needs to see the two fields?

**REFLECT · slack · candidate.** Arbitrary nonlinear dependence on different names for the same input can be removed from the nonnegative remainder at linear additive cost. Alternatively, one may insist on the least possible signed rank sum and keep only a fixed list of local products outside a factorization on decoded arrays. These are full-grid statements. They hold for every real redesign and use no bound on an optimal shift.

Use the [registered promise](../../../../MODEL.md#the-registered-test) with $`w=dJ`$ bits per unsigned field, $`N=2dw`$. Write $Z$ for the decoded row array and $T$ for the decoded column array. Keep all encodings of zero. Let $`H_0`$ be Hamming distance for the single unsigned representation of each **nonnegative** array, restricted to the required and forbidden lists. Write $`\sigma_0`$ for its least nonnegative rank after subtracting a positive constant. This table is a literal restriction of $H$, using zero negative fields.

## Two normal forms

Fix any exact nonnegative factorization of $`H_0-e`$ of width $a$, $`e\gt0`$. Then on all original strings simultaneously we have the following choices.

| Signed mismatch rank sum | Nonnegative remainder width | Additional property |
|---|---|---|
| At most $`12N`$ | At most $a$ | Every remainder factor depends on decoded arrays alone. Each directed signed rank is at most eight. |
| Exactly $`2N`$ | At most $`a+4N+1`$ | One fixed positive multiple of every raw disagreement. Except for the $a$ products on decoded arrays, the remainder uses local transitions and a column constant. Each factor is affine on every fixed decoding fiber, on both sides. |

Both widths include all products, however small. Each conclusion is within $`O(N)`$ of the minimum combined price $`\lambda`$ since $`\sigma_0\le\sigma\le\lambda+2N`$ by the [checked simultaneous decrease](https://github.com/amcnamara/research-complexity/blob/3ae94155c3936688a54d10b43900d888ae42519d/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-shrink/review.md). Every directed bit slot is compulsory. For each bit value use equal row fields at zero decoding and flip that bit alone. This gives either a negative entry or a positive isolated edge, forbidden by choosing one endpoint for the cut. The only available slot must pay at least one. Thus the second signed rank sum is minimal, independent of all remainder choices.

The second construction proves, with $`\mathbf1`$ suppressed,

```math
 \mathrm{rank}_+(H_0-e)\le \mathrm{rank}_+(H-e),\qquad
 \mathrm{rank}_+(H-e/w)\le \mathrm{rank}_+(H_0-e)+4N+1 .
```

The first inequality uses the extended convention of infinite rank for a negative entry. In fact $`e\le1`$ is necessary on either table. Take a unit clique and remove one edge. The test selecting its two endpoints had zero loss and the removed edge has strictly positive unnormalized coefficient $`1-2/r`$. This also verifies that the canonical forbidden list is nonempty. The shift can be arbitrarily small.

## Routing a signed change through the actual bits

For nonnegative $T$ the desired total is $`H_0(Z,T)/e`$, with remainder $`(H_0(Z,T)-e)/e`$. For any $T$ with a negative coordinate the desired total is one, with zero remainder. This extends the $a$ products by zero in those columns. We construct the signed terms with just this total.

Within each coordinate scan the positive digit first and then the negative digit at each place, from least significant to most. On a field pair $x$ let $`U_j(x)`$ be bit $j$ of its difference modulo $`2^w`$ and $`c_w(x)`$ the final borrow, one precisely at negative differences. The initial borrow is zero. At a digit with raw bits $`p,q`$ and incoming borrow $c$, set $`U=(p-q-c)\bmod 2`$ and $`c'=[p-q-c\lt0]`$.

For nonnegative columns the canonical distance in a coordinate is the sum of the following expression and its transpose,

```math
 \sum_{j=0}^{w-1} U_j(x)\big(U_j(x)-U_j(y)\big).                     \qquad (4)
```

Use row-dependent weights $`U_j(x)/e`$ on the outputs of the scan. Start with the row field and replace its bits by the column field in scan order. Charge each bit the weighted reading before its replacement minus that after. The sum telescopes to (4) divided by $e$. Terms with matching bits vanish. On a fixed directed mismatch, the bit before and after is fixed. The already replaced prefix affects the difference only through its current state. Earlier outputs cancel. The suffix and all weights are on the row side. The prefix state is just the incoming borrow before the positive bit and that borrow plus the stored positive bit before the negative bit. Grouping by this state gives at most two or four signed products on the rectangle. Multiply the column factors by the indicator of a wholly nonnegative decoded column.

For the transpose start from the column, with weights on the column side, and replace by row bits. This time use the row prefix state. In a column with some negative entry, choose its first negative coordinate and use weight one on **only the final borrow** there, all other weights zero. The resulting difference is $`1-0=1`$. These weights still depend only on the column and use exactly the same state indicators. Thus the two passes together require at most four ranks per directed positive-field slot and eight per directed negative-field slot. Counting both orientations gives $`12N`$. No mixed prefix has to satisfy the promise. Only arithmetic readings are taken there.

## Minimal signed cost and a sharp scale for subtracting the canonical distance

Write $`d_j`$ for the number of mismatches in the two input bits at place $j$, $`C_j`$ for the incoming borrow mismatch, and $`u_j`$ for the output mismatch. The following two payments are nonnegative on every pair of local transitions.

```math
 P_j=w d_j+(w-j)C_j-u_j-(w-j-1)C_{j+1},
 \qquad Q_j=d_j+C_j-C_{j+1}.
```

If neither input nor state differs, both outputs agree. Otherwise the available weight covers one output mismatch and one outgoing borrow mismatch at their indicated weights. Initially $`C_0=0`$. For a nonnegative column use $`P_j/w`$ everywhere. The sum is $`H-H_0/w`$. Add the canonical products of $`(H_0-e)/w`$ to get $`H-e/w`$.

For other columns use $`Q_j`$ on the first negative coordinate and $`d_j`$ elsewhere. The sum is $`H-1`$. Add one nonnegative column constant $`1-e/w`$. For each place these column-dependent choices give one nonnegative function of a row transition and a column transition, allowing also the column choice. Splitting by the eight possible row triples gives at most $`8dw=4N`$ products. Divide the resulting factorization of $`H-e/w`$ by $`e/w`$ to obtain the remainder of the second normal form.

**Why the fiber statement holds.** On a fixed decoding fiber, the output digit is fixed and the incoming borrow is affine in raw bits. Indeed $`2^j c_j`$ is the decoded low residue minus the difference of the two low unsigned prefixes. For a fixed triple $t$, its indicator at a transition $v$ is zero for the wrong output parity. At equal parity it is $`1-H_3(t,v)/2`$ since two distinct triples of the same parity differ twice. This is affine on that fiber. The column products are linear combinations of these indicators once the decoded array is held fixed. Coefficients may vary from fiber to fiber. A single common affine rule over the whole grid is a stronger requirement.

**Sharpness of this subtraction.** Put weight $`2^{w-1}`$ on a clique. Decrease an internal edge by one through the low bit of its negative field. The endpoint test above proves strict violation. On this actual pair $`H=1`$ and $`H_0=w`$ since the changed canonical value goes from a single high bit to all lower ones. Hence $`H-\gamma H_0`$ on nonnegative columns can be nonnegative only at $`\gamma\le1/w`$. No claim that every other transfer must lose this factor.

## Consequences for arbitrary representations

The [reflected distance](../../../../MODEL.md#pay-for-one-common-decrease) uses precisely the same strings. Adding $`D'-H`$ to the second construction pays $`D'-e/w`$ at width $`a+8N+1`$. In the reverse direction, from width $b$ for $`D'-\eta`$ add $`L^2H-D'`$ with $`L=2^{N+1}`$ and divide by $`L^2`$. Restrict to the single unsigned lists. This gives width at most $`b+4N`$ for $`H_0-\eta/L^2`$. Neither transfer assumes that an optimal factorization arose by folding. The extra reflected terms have no affineness guarantee on fibers.

Taking optima, testing superpolynomial width on the single unsigned lists suffices and is necessary for superpolynomial width on the full grid. This preserves the free gap. The [whole-grid reduction](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) still applies, including the common winner, all mixtures, ties and strict losses. These normal forms make no comparison at a fixed margin other than the displayed inequalities. They do not establish a new rate for the minimum.

Only the extra products are explicit. Their indices and entries use polynomial work per string in $N$ and the bit length of a supplied rational shift, by direct scans and integer sums. The signed weights are integers of magnitude at most $w$ before scaling, apart from the binary guard. The nonnegative transition factors use integer weights of order $w$ before division. The reflected terms add $`O(N)`$ bits. No generation or precision bound is inferred for the supplied real factors. The ordinary binary subtraction and telescoping arguments are elementary. The issue here is the cost and dependence of both sides of the **same** exact payment.

## Replay

[fields.py](fields.py) checks all 37,292 ordered nonnegative-row comparisons for one through four bits, including negative columns. It checks both local weights, affine interpolation on each output parity, the two signed telescopes, the prefix state reduction and constancy across repeated decodings. [Fields.lean](Fields.lean) checks both local inequalities and the triple identity. Its other two lemmas check an increment and its iteration on odd points for the separate profile test. With Lean 4.19.0 and trust zero the indicator uses no axioms and the other three declarations use only `propext`, `Classical.choice` and `Quot.sound`. Rank accounting, the general routing and sharpness example are hand arguments. Priority and independent verification remain open.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect
python3 -B "$d/fields.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Fields.lean")
```
