# Why the grid does not already give two linear arrangements

SYNTH · Comparison with the [supervisor's grid](../../reports/2026-12-27-094544-grid.md) at `7d7078d5a8d367c260c9db44b08891918620f642`

Put $`p=k^2`$. Use rows $a$ and columns $c$ modulo $k$, increasing row-major order, five interleaved bits then the final array $y$ as in the note. Keep **all** raw positions, ordinary path edges and the selected comparisons. For any fixed positive integer occupancy bound $A$, the minimum sum of absolute edge lengths on an integer line is

| Selected ports | Shear | Minimum length |
|---|---|---|
| $`0,1,2`$ | Change the row by $`2c`$ and $`2c+1`$ | $`\Theta_A(pk)`$ |
| $`0,3,4`$ | Change the column by $`2a`$ and $`2a+1`$ | $`\Theta_A(p\sqrt{k})`$ |

These are arrangement bounds. The upper estimates describe orders. Computing and following an order on a uniform machine requires a separate implementation. In particular the [rotating flags](../tape-reuse-budget/layout.md#rotating-flags-inside-a-group) at `246b67851ecfad4019ede5a162c1198b5893edb8` give paid $`O(pk)`$ traversals per block for either orientation, including the comparison work after the flags are prepared.

## Vertical shear

The order by column and then row gives the first upper bound. Give each slot's six positions a common coordinate, then spread them to consecutive cells if necessary. Each comparison stays within one column. The two ordered scans over the slots use steps of size $k$ within input rows, with $`O(k)`$ transitions of cost $`O(p)`$.

For the lower bound route the ordinary square grid on the $y$ positions. For horizontal neighbors go through their identity ports, using the intervening bundle path. For vertical neighbors $`(r,c),(r+1,c)`$ take $`a=r-2c`$ and use the two adjacent shear ports at $`(a,c)`$. Each raw edge is used only a bounded number of times, since the horizontal bundle intervals have disjoint interiors and the vertical routes use distinct bundles. By the triangle inequality the sum of grid lengths is at most a constant times raw cost.

Any cut with between one third and two thirds of the grid vertices on a side crosses at least $`k/4`$ grid edges. Either there are at least $`k/4`$ mixed rows or there are a full and an empty row, forcing every column to mix. There are $`\Omega(p/A)`$ such unit cuts by bounded occupancy on $y$. Summing gives the claimed lower bound. This applies under any common reordering and with the other positions occupying arbitrary places.

## Horizontal shear

Inside each row $a$ write $`s=2a\bmod k`$. On its $k$ final positions we may charge all cyclic steps by $1$ and by $s$ with bounded congestion. For $`c\to c+s`$ use the identity and first selected shear port at $c$, including the short internal path. For $`c\to c+1`$ use both shear ports at $`c-s`$. This also realizes the wrap. Let $`D_a`$ be the sum of lengths of all the steps by $1$ and $s$. Thus $`\sum_a D_a`$ is at most a constant times raw cost.

Set $`t=\lfloor\sqrt{k}/4\rfloor`$. For at least $`k-4t^2`$ rows all $`t^2`$ displacements

```math
u+vs\pmod k,\qquad 0\le u,v\lt t
```

are distinct. A collision needs $`2va\equiv u\pmod k`$ with $`1\le v\lt t`$ and $`|u|\lt t`$, after taking differences and choosing sign. For fixed $v$ put $`g=\gcd(2v,k)`$. Only multiples of $g$ work, each with $g$ solutions. They exclude at most $`2t+g\le4t`$ rows. Sum over $v$.

In such a row each starting position sees $`t^2`$ distinct endpoints, whose distances from that start sum to $`\Omega(t^4/A)`$ for large $k$. Indeed at most $`A(2r+1)`$ endpoints are within radius $r$. Sum over starts. For fixed $`(u,v)`$ route first $u$ steps by one and then $v$ by $s$. At every step the starts have been permuted, so summing these path costs over starts uses at most $`(u+v)D_a`$. Hence

```math
\Omega(kt^4/A)\le\sum_{u,v\lt t}(u+v)D_a\le t^3 D_a .
```

Summing over the good rows proves the lower bound.

For the matching upper bound take $`R=\lceil\sqrt{k}\rceil`$. Some $`1\le j\le R`$ has $`js`$ within $`k/R`$ of a multiple of $k$, by putting $`0,s,\ldots,Rs`$ modulo $k$ into $R$ intervals. In the row sort the columns by residue $`jc\bmod k`$ with arbitrary tie breaking. Write $`g=\gcd(j,k)\le R`$. Residues occur at multiples of $g$ with exactly $g$ copies each. A step by $`1,s,s+1`$ changes the residue by a fixed signed amount of magnitude at most $`2R`$ modulo $k$. Away from a wrap the rank displacement is at most $`2R+g`$. At most $`2R+g`$ starting columns wrap for any such step, each costing at most $k$. The row cost is therefore $`O(kR)`$. Concatenate the rows and put each slot's six positions together. The between-row moves add $`O(k^2)`$, and the one transition between arrays adds $`O(p)`$. Refining coincident coordinates to a permutation only changes the constant.

Thus even the better of the two separate grid arrangements is superlinear. The [endpoint-cycle example](layout.md) changes this geometric feature while retaining expanding comparisons after bundling.
