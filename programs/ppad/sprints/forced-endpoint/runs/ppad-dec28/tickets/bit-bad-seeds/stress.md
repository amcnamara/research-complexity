# Concentrated errors and truncating counts

[Conditional bound](replay.md) · [Deletion comparison](deletion.md) · [Checks](check_events.py)

## The same seed can spoil every missing row

Take all red graphs $J$ of the [exchange](deletion.md#one-ordered-choice-gives-two-promised-graphs). On this subpromise the desired bit is always one. Use $`M\ge3`$ equally likely seeds. On $M-1$ seeds print the single edge $`00\to10`$ with every other port self. On the remaining seed print a graph of width $`m'\ge2`$. The forward proposal sets the last bit to one and the backward proposal resets it to zero, both copying all other bits. Every vertex is an endpoint, the source equations hold, and both colours occur among the $`2^{m'}-1`$ nonzero answers.

For **each** missing row, success has probability $1-1/M$ and the expected count of nonzero answers is

```math
1+\frac{2^{m'}-2}{M}.
```

All the failure events coincide. One may take $m'=k$ on the graphs of width $k$ and $M$ a power of two between $k$ and $2k$. Multiplicity can thus overwhelm even a vanishing failure probability with polynomial printing cost and locality two. For a two-colour example on [the wiring cube](cube.md), read all $d$ varying bits and on the ordinary seeds print the single edge to $01$ or $10$ according to their parity. The exceptional seed remains the same. This second map pays for the observations. Neither example beats the lower bound.

## The cost of capping an answer count

One might replace the sum of the individual red acceptance indicators by its minimum with one, or divide each indicator by the total number of accepted names. Both operations can destroy a representation by short transcripts. This already occurs for polynomial printed graphs of locality two.

Use $`x\in\{0,1\}^d`$ as the free suffix bits of the wiring cube. In the target, give a vertex $4d+2$ bits in the order $`c,v,y,g,b,t`$, with colour $c$, four arrays of length $d$, and a final bit $t$. Put $`y_0=0`$. The backward proposal copies everything except for resetting $t$ to zero. The forward proposal sets

```math
\begin{aligned}
c'&=y_d,& t'&=1,& v'_i&=x_i\land v_i,\\[0pt]
y'_i&=y_{i-1}\lor v_i,& g'_i&=y_{i-1}\land v_i,& b'_i&=g_i\land\neg b_i.
\end{aligned}
```

The printer chooses between zero and copy for each $`v'_i`$. The parameter $`x_i`$ is fixed in that table. In a mutual tail, $t=0$, the $y$ bits are prefix ORs, and $`b_i=g_i\land\neg b_i`$ forces $`g_i=b_i=0`$. Thus either $v=0$ or $`v=e_i`$ for a single index with $`x_i=1`$. In either case the rest is forced and the head differs only at $t$. Conversely all such edges are mutual. There is one blue edge out of zero, one detached red edge for each selected index and no other edges. In particular the graph is source-valid.

To test a specified nonzero endpoint, first check the shape of its label without reading $x$. At most one bit of $x$ remains to be inspected. This is a **direct membership test**. Evaluating the full forward proposal on an unrestricted vertex can require $d$ probes, since $v$ may be all ones. The example is a test of a counting step, with no claim of a cheap reduction.

Writing $`|x|`$ for Hamming weight, we have $`2|x|`$ red names and one blue name. Capping the red count at one gives $`\bigvee_i x_i`$. Capping the total at one instead gives the constant one, losing the colour information. Giving the blue name its share of unit total weight gives $`1/(1+2|x|)`$.

Any function depending on fewer than $d$ fixed bits has zero alternating sum over the cube by cancellation in an omitted bit. The same is true of any finite linear combination of transcript indicators of width less than $d$, since each fixes fewer than $d$ positions. The alternating sum of the OR is $-1$. The alternating sum of the blue share is also nonzero, since termwise integration and then integration by parts give

```math
\sum_{j=0}^d\frac{(-1)^j\binom dj}{1+2j}
=\int_0^1(1-z^2)^d\,dz
=\frac{2^d d!}{1\cdot3\cdots(2d+1)}.
```

Consequently neither of these two nonconstant quantities can be expanded exactly as such a sum, even with signed coefficients. This explains the use of events of one chosen control name in the deletion proof. It leaves open other ways of estimating truncated counts.

## How much can one centre force?

Restrict the input suffixes to $0$ and its $d$ unit flips, with $d$ even. One of three equiprobable seeds always prints the single red edge. The other two read the first and second half respectively, printing the red edge if they see a one and the single blue edge otherwise. The centre and each flip have two successful seeds. All targets are the constant-size two-bit graphs described above. Thus exact three-point randomness gives $p=d/2$ and $q=e=0$ on this subpromise. This attains the one-third error bound using only one centre and its neighbours. The construction fails on some words with two ones.

## Finite checks

[check_events.py](check_events.py) checks the reset graph through width nine and the three-seed example through $d=32$ at powers of two. For the cap example it checks the mutual tails over all 4,329,600 pairs of parameters and labels for $`1\le d\le4`$ and the integral formula by exact rational arithmetic through $d=32$. These are checks of the examples. The general conclusions above use the equations.
