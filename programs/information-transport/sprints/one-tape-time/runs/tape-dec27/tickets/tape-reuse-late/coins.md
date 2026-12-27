# The same late choice with fresh coins

This is a robustness check of [the deterministic charge](late.md) at `b514bc1393897cb28685d9488fc7f12f7439fcee`. Keep the same input, exact target bit and last unary selector. Here only, allow errors and a fresh independent random bit per step. Unused draws are discarded. The bits are inaccessible once used except through the ordinary state and work tape. There is no clock or random access to an indexed string of coins. Assume almost sure halting and charge from the blank start. A one-way head on an inexhaustible independent bit stream can also pause under this convention. Keep the current bit in finite control until that head advances, then refresh it, with the work head stationary if a separate step is needed.

Fix any $`k`$ distinct shifts **before** sampling the uniform data, and draw one of them uniformly and independently. Let $`M`$ be the number of work-head moves through halt. For any fixed $`\eta\in(0,1]`$, for all sufficiently large $`m`$, success probability at least $`(1+\eta)/2`$ implies

```math
\Pr[M\gt b_\eta m k]\ge\eta/2
```

for a positive constant depending only on the machine and $`\eta`$. Both probabilities include the fresh coins. For example, at success $`2/3`$ on uniform data and all $`m`$ shifts, at least $`1/6`$ of the joint mass incurs quadratic movement. There is no claim here of a simultaneous rank bound outside an exponentially small data set in the presence of error. The [exact proof](late.md#where-determinism-enters) gives that stronger quantifier for deciders.

## Fixing choices at the right places

One coin sequence fixed in chronological order can invalidate the product step. For instance, consider $`m=2`$, data $`(x,0),(y,0)`$ and shift zero, starting after the header. Use a tile crossing right when advancing past $`x`$ and no other crossing or mark. Arrange the crossing after one step for $`x=0`$ and two for $`x=1`$, dropping $`x`$ from the state and making identical work writes. The visible symbol after the event is zero. Save the first draw on the next visit and output whether it equals $`y`$.

On a fixed sequence starting `001` the saved draw equals $`x`$. The record with output one selects the diagonal on this slice. Neither mixed pair returns one. This toy process demonstrates a failure of a proposed coupling, without any accuracy requirement.

For any **one fixed spatial offset** in (4), use an independent infinite sequence per visit number in chronological order. Within a visit take fresh bits in order. Start a new sequence after every recorded event, even a mark without a crossing. This is an analysis of the law of a run. No visit number, random address or reset operation is supplied to the machine. The next unused draw is independent of the history, since its distinct address is determined before it is read. Consequently each individual input has its original law.

Now fix this array and reuse it across inputs. For fixed $`m`$, almost surely all the finitely many inputs under discussion halt. For fixed data the prefix path is identical for all shifts. For fixed shift, each **full record class** is exactly a product on the data labels. The [pasting argument](late.md#small-records-through-the-answer) replays the chosen visit with the same draws even if earlier visits change duration. No new event appears within a copied visit. The data cursor and old tile determine the advance counter at entry from the previous visits in the record. Each event, post-event symbol, updated marked tile and the final answer are reproduced. The assembled input therefore has that very record, since choices at each visit are fixed. Conversely every class member lies in the product of its projections.

Use every class satisfying the crossing budget for this offset, without imposing a further cutoff on total moves or elapsed steps. Such a cutoff need not survive pasting. In the toy process the first draw of the second visit is now fixed independently of $`x`$ and each answer gives a product.

## Signed mass of a record

Write $`F`$ for the number of separated matched pairs. Color the labels independently left or right with equal probabilities. Each separated pair crosses the colors with probability $`1/2`$. Fix a coloring with at least $`t\ge F/2`$ crossing pairs, writing $`t`$ for their actual count. The product is a rectangle in this division. The target parity is the sum modulo two of a left function, a right function, and a dot product of two $`t`$-bit vectors containing the crossing endpoints in matching order.

For a constant answer on this rectangle, its absolute contribution to the correlation (success probability minus failure probability over **all** data) is at most $`2^{-t/2}`$. Indeed average over the other coordinates on each side. The indicator of that side times the sign of its own parity term gives a vector of weights in $`[-1,1]`$. Up to a constant sign the contribution is

```math
2^{-2t}a^\top H b,\qquad H_{uv}=(-1)^{u\cdot v}.
```

Distinct rows are orthogonal by pairing column indices differing at a coordinate where the rows differ. Thus $`HH^\top=2^t I`$. Cauchy–Schwarz with $`\|a\|_2,\|b\|_2\le2^{t/2}`$ gives the stated bound. This is the usual inner-product discrepancy calculation. Compare [Krause, Savický and Wegener, Lemma 5 and Corollary 1](https://eccc.weizmann.ac.il/report/1999/011/download/#page=8) for the related approximation argument.

## From correlation to physical moves

Shrink $`\alpha,\beta`$ and increase $`H`$ in [the record count](late.md#one-exceptional-set-for-every-shift-and-offset) so that $`U_h\le2^{m/16}`$ uniformly for $`H\le h\le m`$. Here $`H`$ denotes the lower capacity cutoff, independent of the preceding matrix. Use $`w=\lfloor\alpha h\rfloor`$ and $`c=\lfloor\beta m\rfloor`$ as before. Let $`C_u`$ be the number of crossings at offset $`u`$.

1. For each fixed array, offset and shift, the records with $`C_u\le c`$ and $`F\ge m/2`$ contribute at most $`U_h 2^{-m/8}\le2^{-m/16}`$ in absolute total correlation. Their classes are disjoint.
2. For each fixed array, offset and data pair, at most $`2h`$ of the selected shifts have $`F\lt m/2`$. Indeed their common preparation gives at most $`mh`$ intact pairs summed over all shifts. This step would fail for a shift chosen by a successful guess before the data.
3. All remaining outcomes have $`C_u\gt c`$. Bound their contribution by their probability.

Average over arrays, data and shifts. The law of $`C_u`$ agrees with that of the original random machine on every input. For each offset we therefore have

```math
\eta\le 2^{-m/16}+2h/k+\Pr[C_u\gt c].
```

We can now average the right side over offsets using the original run distribution. Different arrays used for proving the marginal inequalities need no joint coupling across offsets. On one actual run $`\sum_u C_u=M`$, hence for every $`z\gt0`$,

```math
\frac1w\sum_u\Pr[C_u\gt c]
\le \mathbb E\min(1,M/(wc))
\le\Pr[M\gt z]+z/(wc).
```

Take $`h=\lfloor\eta k/8\rfloor`$ when this is at least $`H`$. Then $`2h/k\le\eta/4`$ and $`wc\ge\alpha\beta\eta m k/64`$. Set $`z=\alpha\beta\eta^2 mk/512`$. For sufficiently large $`m`$ the exponential term is at most $`\eta/8`$, giving the claim.

For $`k\lt8H/\eta`$ a linear bound suffices. Use independent coin sequences before and after the advance past $`x`$. Fix them and the shift. Group the prefixes spending at most $`\lfloor\lambda m\rfloor`$ moves up to this cut by their configurations, as in the [linear argument](late.md#one-exceptional-set-for-every-shift-and-offset). In each group the output depends only on $`y`$. Apply the same signed bound with $`t=m`$, using the group indicator as the row weight and the output sign as the column weight. There are at most $`q(2\lfloor\lambda m\rfloor+1)g^{2\lfloor\lambda m\rfloor+1}`$ groups. For fixed small enough $`\lambda\gt0`$ their total correlation is exponentially small. The complementary mass is at most $`\Pr[M\gt\lambda m]`$. Average over the choices and shifts, and take $`b_\eta`$ to be the smaller of $`\lambda\eta/(8H)`$ and $`\alpha\beta\eta^2/512`$.

## Checks

Run `python3 -B coins.py` here. It demonstrates the unequal-duration counterexample and checks agreement of the per-input laws in that example. It verifies the coloring average on all position partitions through $`m=4`$ and all shifts. For $`t\le3`$ it tests all row masks taking values in $`\{-1,0,1\}`$ with the best signed column mask. The general proof is by hand. This argument applies neither to an existential selection of lucky random strings nor to an uncharged input-dependent preparation.
