# A full cubic example and a transformation of putative faster schemes

Use the [sparse replacement obstruction](obstruction.md) with $`D=u^2`$. The point of the construction is to put a large independent set of auxiliary directions behind **each** frequent address. Removing the same small space at every query cannot expose all the signals. The construction is existential and uses exact reals. No change to the unrestricted upper or lower rates is claimed.

## Splitting frequent addresses within the budget

Suppose there are $P$ positions on every list. At each position one alternative is chosen, giving $h$ scalar signals on different column blocks. Write $`s=Ph`$ and let $B$ count alternatives summed across positions. Assume

```math
             s=o(u^2),\qquad h B\le u^3/4 .
```

At each position split the queries choosing a given alternative, in lexicographic order, into consecutive sets of size at most $`\lceil K^u/A\rceil`$, with $`K=u^4`$ and $`A=\lfloor u^3/(4s)\rfloor`$. Make each part its own copy of that signal block. Use the largest allowed part size before the last part. Across all alternatives at one position the number of copies is at most the original number of alternatives plus $A$, by summing the ceiling bounds. This deterministic lookup observes only $a$.

Choose the masks in [equation (1)](obstruction.md) independently in the sense of algebraic independence for all copies. The stored count, common access and maximum block frequency satisfy

```math
        2h(B+PA)\le u^3,\qquad 2s,\qquad\space
        \pi\le 1/A+K^{-u}=O(s/u^3)=o(1/u).                       \qquad (9)
```

Thus $`D\pi=O(s/u)=o(u)`$. Empty positions can use zero signals, which become dense after masking. Every combination used to undo masking is paid through the $`2s`$ distinct indices, including the auxiliary readings. Apply the original exact decoder to the restored signals. Padding and output mixing commute with this argument.

## Many columns can share one signed address

[CONSTRUCT's nonlinear composition](https://github.com/amcnamara/research-complexity/blob/84a8bc0ff1f7e18ee6de67e9da1d918967d9bace/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md) at `84a8bc0ff1f7e18ee6de67e9da1d918967d9bace` uses the [one-stage construction](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) of CONSTRUCT with the parallel digit observation of [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md), [the supervisor's fixed counts](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md), and [Keewoo Lee, v2, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) for fixed counts, binary extraction and pruning. The final tables extend [RECURSE's sign control](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) after (19), read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`.

For the example use the same composition with just the **first two parameter choices** changed. This increases the number of whole column blocks sharing an address. In the notation of that proof a stage maps signed integers of magnitude less than $`2^t`$ to signed addresses of magnitude less than $`2^{t'}`$. Across stages the numbers of input rows, columns and terms multiply. We check the changes here.

Take $`t_0=\lceil 4\log_2 u\rceil`$. At each of the first two stages, with current input length $t$, use

```math
 d=\min\{d'\ge1:\binom{2d'}{d'}\ge2t\},\quad\space
 m=\lceil 81d/10\rceil,\quad M=m+2d,\quad t'=22d.
```

Use the same $`R=2^m-(2M+2)`$, $`J=\binom M{2d}2^m`$, $`N=\sum_{i=m}^{M}\binom Mi4^i`$. Both input lengths tend to infinity. Since $`4^d/(2d+1)\le\binom{2d}d\le 4^d`$, one has $`d=(1/2+o(1))\log_2 t`$. In particular the following checks hold for all sufficiently large lengths.

1. In (5) of the composition proof each allowed column still has $`2^m`$ row choices and at least $`2t`$ digit choices by definition of $d$. The restricted tensor identity and omission of terms depend only on the specified counts. The same binary spanning argument has failure probability at most $`J(2^{R-2^m}+2^{-t})\le 1/4+2^{2M-t}\lt1`$. This uses $`J\le3^M`$ and $`M=O(\log t)`$. The fixed measurement and decoder factors can therefore be chosen before receiving a query.
2. The signed output address has magnitude at most $`tR2^M`$. Its logarithm to base two is at most $`\log_2 t+m+M\le (20.2+o(1))d\lt22d`$. All signs and digits are retained. The successive summands of $N$ have ratio at most $`8d/(m+1)\le80/81`$. The leading term is $`2^m J`$, so $`N/(RJ)=O(1)`$ since $`R/2^m\to1`$.
3. The column factor satisfies

```math
 \log_2 J\le m+2d\log_2(eM/(2d))\space
  \le (4.05+\log_2(5.05 e)+o(1))\log_2 t\space
  \lt 7.9\log_2 t .
```

After these two stages start the unmodified halving procedure with $`t_2=O(\log\log t_0)`$. Its column product is at most $`2^{t_2/8}`$, and its term-to-entry ratio stays bounded by summability of the log losses in (6) there. Consequently the total products satisfy

```math
  (\log_2 u)^4\le J_*\le(\log_2 u)^8,\qquad\space
  R_*\le J_*,\qquad N_*=O(R_*J_*).                                \qquad (10)
```

The lower estimate follows from the first $`2^m`$ factor alone since $`d\ge(\log_2(2t_0))/2`$. The second stage and the tail contribute only $`t_0^{o(1)}`$ to the column product.

To check the simultaneous use, the fixed measurement factors $`D_l`$, decoder factors $`v_l`$ and composed addresses $`h_l`$ satisfy

```math
       \sum_l h_l(x) D_l(i,j)v_l(e)=x_i\mathbf1_{j=e} .
```

For a pair of stages, insert the first addresses across the remaining row index as the entire input of the second stage. Sum over the second path index first. This restores the signed first address times the second column equality. The first sum then restores the input times both column equalities. This uses no linearity of address selection. In particular no list choice depends on the output or on the stored values.

With final length $`t_f\lt2^{16}`$ put $`g=\lfloor(\log_2 u)/(t_f+1)\rfloor=\Theta(\log u)`$. At a row tile of height $`gR_*`$ and a path $l$, choose one vector of $g$ signed final addresses from the corresponding query slices. At each of the $`h=\lceil u/J_*\rceil`$ column blocks the signal is the sum of the $g$ local measurements with those address coefficients. Zero pad partial tiles. The equation above multiplied by the local matrix entries and summed over slices proves simultaneous decoding on that column block. Sum over row tiles and truncate to obtain all $`W^\top a`$.

Use the row tile and path together as the position. There are at most $`(2^{t_f+1}-1)^g\le u`$ alternatives per position, **shared simultaneously by all** $h$ column blocks. Hence

```math
 P=\left\lceil\frac{u}{gR_*}\right\rceil N_*,\space
 \qquad s=Ph=O(u^2/\log u),\qquad hB\le us\le u^3/4
```

eventually. Equations (9) and (10) now give legal dense dictionaries at every sufficiently large integer size. For smaller sizes the coordinates suffice. For the prescribed lists $`k=\lfloor h/4\rfloor`$ permits at least $`\lfloor u/(4\log_2^8 u)\rfloor`$ original readings per new reading. With no extra corrections, $`r=8k=O(u/\log^4 u)`$ in (2) gives the bound

```math
             \mathbb E O_a\ge\mathbb E d_a-\dim\ker T/u\space
                         -O(u/\log u).                            \qquad (11)
```

This is a statement about **all** sparse replacements on these lists. Choosing a different orthogonal basis separately on each cluster, computing differences on overlapping supports and repeating substitutions are allowed if the final expansion stays within $k$ originals per new reading. For example $b$ rounds of pair differences have supports of size at most $`2^b`$. The lower bound holds even if the coefficients produce more variants than a polynomial-width dictionary could store.

## Keeping a hypothetical saving

The nonlinear construction is only needed for the concrete example above. Suppose an arbitrary dictionary with at most $`v^3`$ readings serves every size-$v$ query with worst cost $`t(v)=o(v^2)`$. Choose integers $`w\to\infty`$ with $`w\le v`$, and set $`u=wv`$. Partition the matrix into $w$ row blocks and $w$ column blocks of width $v$. Split each query entry into two base-$`v^4`$ digits, possible since $`u^4\le v^8`$. In every row block choose the original lists for the two digit vectors, using the same respective choices in every column block. Recombine by the place values and sum row blocks. There are $`2w^2 t(v)`$ signal slots with zero padding.

Here use a position for each pair of row block and digit **and each original label**, activating the corresponding signal block only when that label is selected. There are at most $`2w v^3`$ such blocks before splitting, each of size $`h=w`$. The list uses at most $`2w t(v)`$ blocks. To apply (9) with inactive positions split only the queries actually activating each block. Summing the ceiling bounds now adds at most $`2w t(v) A`$ copies, by the sum of activation probabilities. Thus with $`s=2w^2t(v)`$ one still has $`hB\le 2w^2v^3\le u^3/4`$ eventually, and the same storage and frequency estimates. The common list costs at most $`4w^2t(v)`$. The obstruction again holds with $`k=\lfloor w/4\rfloor`$.

For $`t(v)=o(v^2/\log v)`$ even $`w=v`$ preserves the saving. For $`t(v)=o(v^{3/2})`$ choose $w$ sufficiently slowly that $`\sqrt w\,t(v)/v^{3/2}\to0`$, for instance $`w=\lfloor\min(v,v^{3/2}/t(v))\rfloor`$. Thus any putative counterexample on an unbounded sequence produces another one at the same threshold resisting all bounded-support substitutions of its displayed lists. This implication is conditional. It does not assert the existence of a scheme at either little-oh rate.

## Exact escape and scope

Within each masked block one can instead spend $`h+1`$ original indices to define **each** restored signal. The basis of $h$ auxiliaries is shared across all signals, so there is no additional reading cost on the old lists. Storing just the unmasked signals as new readings uses at most half the masked width and half its displayed access. This removes the entire added obstruction. It need not make the resulting signals nearly orthogonal. No result here excludes an arbitrary redesign starting from the unmasked dictionary or from a different choice of lists.

The [independent review](https://github.com/amcnamara/research-complexity/blob/599a7aa90d2d174f714a2add102191ac778323e7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-query/review.md) of the one-stage $`O(u^2\log\log u/\log u)`$ bound and the [formal checks](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/evidence.md) of the seven-product family, fixed-count tensor coefficients, pruning and coefficient mass are separate. They do not verify the two tuned stages here, iteration of addresses, masks or the asymptotic obstruction. These are author arguments using the identities at the cited revisions.
