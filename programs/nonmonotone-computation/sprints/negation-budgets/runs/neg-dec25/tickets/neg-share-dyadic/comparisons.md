# The source guarantee matters

The [05:35:58 budget report](../../reports/2026-12-26-053558-budgets.md) at `39a749fa557adc6a4dbce8d6ce664a6619f52f52` allows arbitrary finite laws. The [earlier SHARE result](../neg-share-eliminate/budgets.md) at `b324db8a895f2e73ae287de5ba46b7959a931809` treats same-model price comparisons and an exact source against a positive trial. Here the cap on the number of fair bits may matter at the equality cases. The constants below concern **one removed NOT** and fixed target NOT budget $`k\ge0`$.

## Adjacent budgets for increasing functions

Let $s$ be the supplied gate cap. A number $r$ in the table means a lower bound $`s^{r-o(1)}`$ for arbitrarily large instances with $`n=s^{o(1)}`$ bits. It asserts **no optimality**. “Linear” means an upper bound $`O_k(s+1)`$ for every function. The lower bounds use the same [sparse matching premise](price.md#a-family-of-increasing-outputs). Each trial law has pointwise success at least $`2/3`$ with both size and NOT counts bounded on every draw. When listed, $h$ is a **fixed** cap on the number of fair bits, applied wherever a trial occurs in the row.

| Source with $`k+1`$ NOTs | Target with $k$ NOTs | Choice of law | $`k=0`$ | $`k=1`$ | $`k\ge2`$ |
|---|---|---|---|---|---|
| Exact | Exact | Deterministic | 2 | 2 | 2 |
| Exact | Trial | Arbitrary finite | 2 | Linear | Linear |
| Exact | Trial | $`0\le h\le3`$ | 2 | 2 | 2 |
| Exact | Trial | $`h\ge4`$ | 2 | 2 | Linear |
| Trial | Trial | Arbitrary finite | 4 | 3 | 3 |
| Trial | Trial | $`h=0,1`$ | 2 | 2 | 2 |
| Trial | Trial | $`h\ge2`$ | 3 | 3 | 3 |

In particular a **deterministic** two-NOT source can cost nearly a square with any fixed number of fair bits in the one-NOT receiver. The cubic lower exponent at one target NOT is for a different source class. At zero target NOTs, even two-thirds success of the source yields a fourth-power obstruction in the arbitrary-law case. The fixed-bit argument there gives a cubic obstruction. The table does not claim that a fourth-power obstruction with fixed fair bits is impossible.

### Derivation

Write $`b=2^k-1`$. For a format of NOT capacity parameter $c$ (equal to $`2b+1`$ at the source, $b$ at the target), the available score width is

```math
d(c)=
\begin{cases}
c & \text{exact},\\[0pt]
3c & \text{arbitrary trial law},\\[0pt]
\lfloor\lambda c\rfloor & \text{fair-bit cap},\quad
\lambda=H/(H-2\lfloor H/3\rfloor),\quad H=2^h .
\end{cases}
```

Take $A$ to be the source width and $`B-1`$ the target width. For exact or fixed-bit formats, [the finite count](capacity.md) gives linear size conversions to and from these widths. For arbitrary laws, the [report's rounding proof](../../reports/2026-12-26-053558-budgets.md#from-trials-to-ordered-scores) gives the forward direction at cost $`\mathrm{poly}_k(n)(s+1)`$ and three equal rows suffice in reverse. Thus an exact source with $`A\lt B`$ converts linearly in all cases above.

When $`A\ge B`$, put $`r=1+\lfloor A/B\rfloor`$. Use the report's subdivision into $r$ children. The same geometric mean as in [the binary proof](price.md#a-family-of-increasing-outputs), now at $`m=r^j-1`$, gives a parent of positive size at least $`K^{r-o(1)}`$ with $`m=K^{o(1)}`$ and positive cuts of cost $`O_r(K)`$ at width $`r-1`$. The rank is the ordered child index clamped at the ends. Odd cuts are the children. OR together $B$ independent copies with the sum of the ranks. The odd-cut formula in the binary proof works verbatim with $B$ summands, since the odd cuts of any block count its rank plus its bit. Total width $`B(r-1)\le A`$ suffices, giving source cap $`s=\Theta_k(K)`$ for these fixed widths.

Any receiver gives a score of width below $B$. Starting with all blocks zero, vary one block at a time, leaving prior blocks at no inputs. If the current rank is $l$, the odd cut at $`2l+1`$ accepts every yes point since rank cannot decrease. If a no point passes, fix it and spend a unit of rank. This cannot happen $B$ times. Thus a receiver cut recovers the hard parent positively. Its cost bound gives the displayed exponent, absorbing the polynomial in $m$. As in (4), padding after fixing the widths gives lower exponent $`ar`$ at infinitely many lengths $N$ with source size at most $`N^a`$ for each fixed $`a\gt1`$.

For equal fixed-bit trial formats with $`h\ge2`$, $`2\le\lambda\lt3`$. Let $`z=\lfloor\lambda b\rfloor`$. Then $`A=\lfloor\lambda(2b+1)\rfloor\ge2z+2=2B`$. For $`b=0`$, $`A=2`$. Otherwise $`A\lt2z+5\le3z+3=3B`$ since $`z\ge2`$. This gives exponent three. At $`\lambda=3`$ and $`b=0`$ one has $`A=3`$, giving four. With an exact source $`A=2b+1`$, so when conversion fails the lower exponent by this count is two. For $`h=0,1`$ every admitted row must be correct. The fixed-bit table uses no small-margin sampling. For **growing** bit allowances in the main two-to-one comparison, use the explicit dependence in (4), (8) and (10).

## A second test at the universal error bound

The denominator also enters [Fathi, Theorem 47](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=33), which gives the optimum universal worst-case error for arbitrary mixtures. Here is the corresponding exact **fair-bit** test. This statement concerns **all functions** on $`n\ge1`$ bits supplied by ordinary circuits, with polynomial overhead in their size and $n$. It requires no hardness premise.

Let $`m=\lfloor(n+1)/2\rfloor`$, $`b=2^k-1`$, $`H=2^h`$ and $`0\le 2e\lt H`$. Universal simulation with at most $e$ errors per input among $H$ rows, at most $k$ NOTs per row, is possible exactly when

```math
m(H-2e)\le Hb. \qquad (11)
```

Even parity forces $m$ falls along a chain, proving necessity by (1). To see sufficiency when $`h\ge1`$, group the $H$ rows into $`H/2`$ pairs. Within each pair give one row default zero and the other default one. For layer pair index $`0\le i\lt m`$, retain $`w/2`$ pairs of rows where $`w=H-2e`$. Use consecutive intervals $`[iw/2,(i+1)w/2)`$ modulo $`H/2`$ as the indices of retained pairs. Each row retains at most $`\lceil mw/H\rceil\le b`$ layer pairs.

Write $`n+1=2m+\delta`$. In a row with default $c$ use layer pairs $`(2i+\delta c,2i+1+\delta c)`$. On skipped pairs output $c$. Compute the real answer on retained layers and on the single leftover layer if any. At every layer at most $e$ rows of either given default skip it. Only the default opposite the answer can err.

For clarity, the per-row circuit uses Fathi's layer argument. Start a counter at $`(1-\delta)c`$. A skipped pair holds it fixed and has the desired parity. Every other layer uses the counter or the counter plus one according to the answer parity and advances the counter by one at the end of the layer. Thus compared with the next layer the score can never decrease. It ends at most $`(1-\delta)c+\delta+2b\le 2b+1`$. A threshold can depend on the input within at most one advancing layer. On that layer compute the ordinary function positively by replacing each missing literal with a weight threshold on the other inputs and simulating both signs of each gate. Clip to zero below and one above. Bisection recovers the answer using at most $k$ NOTs. There are only $`O(n)`$ relevant score values, so truncate unused ranks before bisection. For $`H=1`$ the criterion forces $`b\ge m`$ and the same procedure with all layers advancing from zero suffices.

Equation (11) implements the exact finite row count by balancing which pairs are retained. Simply rounding a uniform start among $m$ possible rotations can lose the equality case. For instance $`m=6`$, $`k=2`$, $`H=4`$, $`e=1`$ meets (11) exactly and needs just two fair bits. The simulation is external and does not charge for decoding a random index inside one Boolean circuit.
