# The grid with no supplied address

[Query model and conversion](levels.md) · [Retained locations](locations.md) · [Integer estimates](Budget.lean) · [Dilation](Stretch.lean)

## Statement

Let $`G_{j,b}`$ consist of the **total languages** having deterministic polynomial-time many-one reductions into the two promised sides below, for a fixed permitted function $D$. Put

```math
 p(n)=\lceil\log_2(n+2)\rceil,\qquad d=b-1,\qquad
 k=\lfloor3j/2\rfloor,\qquad s(n)=p(n)^d.
```

Use $`E_a`$ from [the model](levels.md#model). It gives one bit from **any** nonzero endpoint of a source-valid graph, then at most $a$ parallel existential questions. The batch may depend on that bit. Correctness is required for every obtainable bit. The budget covers graph width and gates as well as the size of each predicate. This gives the following characterization.

| Parameter | Exact description of the reducing languages |
| --- | --- |
| Odd $j$ | $`E_k(\mathrm{poly})`$ |
| Even $j$ | Polynomial-time choice before the graph bit between $`E_{k-1}(\mathrm{poly})`$ and $`E_k(s)`$ |

The choice is between whole computations. This statement is a deduction using the specified earlier geometric constructions. The graph can have opposite first bits. In particular the first response is not required to solve a common-bit promise. The [levels formulation](levels.md#equivalent-description-by-levels) replaces the graph response by a graph at level zero and two existential predicates per positive level, with agreement required at the highest occupied level alone.

## Promise and exact charge

Use the [printed model](https://github.com/amcnamara/research-complexity/blob/647df3ac8a34005e500664ea26e5eb8d426bd8c3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) and the [sixth review's vote](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md#model-and-length). The exterior is two except for the ordered pair of labels zero and one at $`(W-1,0),(W,0)`$ in a rectangle of $`2W\times W`$ unit cells. Here $`W=tS`$ with $`t\ge2`$ and $S$ a positive multiple of 36. Use the southwest to northeast diagonal. A full triangle is positive for cyclic $012$ in counterclockwise order and negative otherwise. Its vote is the physical right-half bit XOR its negative-sign bit. Each box of $`S\times S`$ cells has charge equal to its signed sum. Nonzero charges agree in sign within each half. Each occupied box has some charged box in its half within Chebyshev box distance $`0\le R\lt t`$.

Write $T$ for the number of full faces, $e$ for minority size, and $`d_R`$ for the signed sum on the right. The sum of counterclockwise $01$ minus $10$ edge counts cancels in the interior and equals one on the exterior. So $T$ is odd. The right sum uses only the seam, with $`|d_R|\le W`$. The number of one votes minus zero votes is $`2d_R-1`$. The desired bit is $`[d_R\gt0]`$. Require, for fixed integers $`j\ge1`$ and $`b\ge3`$,

```math
 \frac{2e}{T}\le2^{-(N-D(N))/(6j)},\qquad D(N)=\Theta(p(N)^b).
 \qquad (1)
```

As in the supplied case, $D$ is a nonnegative integer function computable in time polynomial in $N$. At sufficiently large $N$ the right side is at most one half, so $`T\le2|2d_R-1|\le6W`$.

With binary lengths $`\ell(0)=1`$, $`i=\ell(2W)+\ell(W)`$ and $g$ gates, put

```math
\begin{aligned}
 w&=\lceil\log_2(i+g+2)\rceil,\qquad H=2(\ell(S)+\ell(t)+\ell(R))+3,\\[0pt]
 N&=H+i+2+g(5+2w)+2w\ \ge\ 4\log_2 W+g(5+2w).
\end{aligned}
```

Charge the three length-prefixed numbers, the two unary counts and terminators, four truth bits and two ordered earlier indices per binary gate, and two output indices. There are two constant wires. The high output selects label two and otherwise the low output gives the label. The exterior overrides prevail. The [old length](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/grid.md#promise-supply-and-print) was $`N+i+1`$ on the same circuit. All exponents here are evaluated at the **shorter** $N$. Since $`H=O(i)`$, one has $`w=\Theta(p(N))`$.

## From the grid to a batch with one initial bit

Use the [projected cover](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/projection.md) on the original physical grid. With $`h_0\le2g+2`$ used raw bits, it has at most $`M=2^u`$ classes for $`u=h_0+10+2p(N)`$. The bound still holds since the two raw widths are at most $N$. Each class consists of distinct real full triangles all voting identically. The union may have overlaps between classes. The deleted products remove equally many of each vote. For any fixed positive threshold exponent $a$, testing whether some class of a given vote has size at least $`2^a`$ admits an existential predicate with $`O(g+1)`$ binary gates. This uses the [linear selector construction](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/projection.md#testing-a-threshold-without-long-binary-weights) and preprocessing of the full print. No claim about exponent zero is needed.

Set

```math
 B=\left\lfloor\frac{N-D(N)}{6j}\right\rfloor-u,\qquad q=2^B .
```

As $`g=O(N/p(N))`$, one has $`B=N/(6j)-o(N)`$. Eventually $`B\gt0`$ and $`q^{k+1}\gt6W`$ since $`(k+1)/(6j)\gt1/4`$. For odd $j$ use $K=k$ positive levels in polynomial size. For even $j$ use $`K=k-1`$ in polynomial size if $`q^k\gt6W`$, otherwise use $K=k$ with the small budget. All tests are integer comparisons on numbers with $`O_j(N)`$ bits.

To check the small budget let $`a=\lfloor\log_2 W\rfloor`$. A failed test gives $`kB\le a+3`$. By $`4k=6j`$ in this case,

```math
\begin{aligned}
 4a+g(5+2w)&\le N\le D(N)+6j(B+u+1),\\[0pt]
 g(5+2w)&\le D(N)+6j(u+1)+12.
\end{aligned}
```

Moving $`12jg`$ to the left leaves a coefficient of order $`p(N)`$ for sufficiently large $N$. Hence $`g=O(p(N)^{b-1})`$. This charges precisely the large wire indices in the grid print.

Use the [compact graph](locations.md#shorten-both-axes-for-the-converse) of width plus gate count $`O(g+1)`$ at level zero. Every graph response gives a real vote. At level $`i=1,\ldots,K`$ allow each bit having a class of size at least $`q^i`$. In both modes all objects fit. The graph may represent very few faces and is used only at zero.

If an allowed vote at level $i$ is wrong then $`e\ge q^i`$, also for $i=0$. By (1), $`T\ge2Mq e`$. After deletion there are at least $`T-2e\ge Mq e`$ distinct correct faces in the covered union, because there were only $e$ wrong faces available to cancel them. Thus some correct class has size at least $`qe\ge q^{i+1}`$. This uses the union bound, permitting overlap. A wrong last level is impossible since $`q^{K+1}\gt6W\ge T`$. Hence the highest occupied level has exactly the required bit.

This proves the upper direction by [suffix decoding](levels.md#equivalent-description-by-levels) as described in the levels argument. On the finitely many smaller lengths use a bounded table. Failed syntax or numerical guards outside that range can give a fixed graph and answer. The graph-free parallel translations give total extensions with the claimed query bounds even though the peak promise can fail off domain. For total languages composed with a reduction all images are promised. Polynomial output length preserves the logarithmic exponent, and every preprocessing step is polynomial in the original length.

## From levels to the grid

Fix the chosen budget with $K$ positive levels. The [level conversion](levels.md#equivalent-description-by-levels) gives a valid-source graph on $m$ bits with endpoint labels and two existential predicates per level. Denote their levels of possible votes by $`A_0,\ldots,A_K`$. Let $F$ be the combined number of binary gates including graph and labels. Choose a common witness width $`\nu\ge m+9`$ large enough for the predicate inputs after pruning. Ignore additional bits. This preserves existence and counts every padded word in the placement. Both $F$ and $`\nu`$ are polynomial in the original length $n$ in ordinary mode and $`O(s(n))`$ in small mode.

Choose an integer $`L\ge2\nu+1`$. Put

```math
 h=KL+2,\qquad c=\ell(4K+1),\qquad \rho=h+c,\qquad
 W=72\cdot2^\rho,\qquad S=W/2,\quad t=2,\quad R=0 .
```

These cases always have $`K\ge1`$. Count bands of height $`2^h`$ from zero. Respect the true exterior, leaving all otherwise unspecified vertices at two.

### A magnified graph in band zero

Use the [existing labelled placement](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#place-a-labelled-graph-on-constant-boxes) on the graph even when the endpoint labels are mixed. Its small rectangle has half-width $`w_0=36(2\cdot2^m+2)`$. Each endpoint gives exactly one full triangle with its label as vote and there are no others. Only this incidence and gate guarantee is needed at this stage. The smaller rectangle need not be a promised decision input.

Let $`P=2^{h-\nu}\ge2`$, so $`2w_0\lt2^\nu`$. Inside band zero use the small rectangle's actual label, including its boundary rule, at

```math
 x'=w_0+\left\lfloor(x-W)/P\right\rfloor,\qquad
 y'=\left\lfloor y/P\right\rfloor.
```

Use two outside its range. This copies each small vertex to a rectangular block. For a small cell $`(a,b')`$ the unique physical cell where **both** coordinates advance over those two edges is

```math
 \bigl(W+(a-w_0+1)P-1,\ (b'+1)P-1\bigr).
```

It has the same four labels with the same diagonal and physical half. A cell advancing only one coordinate or neither has at most two labels. Blank padding at the outer sides and top contributes nothing, since the small boundary there is two. The exception to the block rule is the true bottom row. At height one the two small inlet labels occupy exactly $`[W-P,W)`$ and $`[W,W+P)`$. The cell crossing the change on row zero is binary. To its left a cell sees only zero and two, to its right only one and two. Thus the overridden bottom row adds no full face. The old bottom cells that can be full are copied at height $`P-1\ge1`$. This proves exact multiplicity one even at the inlet.

There are at most $`2^m`$ base faces. The construction reads the high coordinate bits after dropping $`h-\nu`$ low bits. Since $W$ is divisible by $P$, the horizontal quotient uses ordinary subtraction of the constant $`W/P`$ **after** the shift. Width is $`\nu+c+O(1)`$. Thus bounds, offsets and the small exterior rule cost $`O_K(\nu+1)`$ gates. The old placement costs $`O(F+m)`$. This avoids testing an exponentially long string of unused low digits.

### Positive levels in separate bands

Adapt the [sixth review's stripes](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md#lower-bound-by-changing-the-spacing-of-repeated-stripes). For $`a=1,\dots,K`$ and $`z\in\{0,1\}`$ use band $`4a-2+2z`$. Its two potential votes have separate bands even if both are possible at one level. Restrict to columns

```math
 64\cdot2^\rho\le x\lt80\cdot2^\rho.
```

Take the high $`\nu`$ bits of the within-band height as the word for predicate $`(a,z)`$. Leave rejecting rows blank. For accepting rows take the two-bit phase beginning at position $`h-aL-2`$ from the low end, with positions starting at zero. Output $`z,1-z,2,2`$ in phases zero through three. These taps lie below the word bits. Every active row lies below $S$. Unused bands and the trailing blank phases isolate distinct runs.

Each accepted word gives $`2^{aL-\nu}`$ changes from phase zero to phase one. At each change the left edge has one full word $`(2,z,1-z)`$ and the right one $`(z,2,1-z)`$ in counterclockwise order. Both vote $z$. The stripe interior is binary at the change, and the other transitions use at most one nonblank label. This accounts for all faces without replacing a literal label by a decoded one. The only possibly occupied boxes have indices $`(1,0),(2,0)`$ starting from zero. This holds also for band zero since its footprint extends less than $S$ in each direction from the bottom inlet.

### Earlier levels can be entirely wrong

If only level zero occurs, every base vote agrees. All full faces in each half then have the same sign and each occupied box is charged. The error is zero.

Otherwise let $a$ be the highest occupied level. All of it votes $v$. Its size is at least $`2\cdot2^{aL-\nu}`$. Level $i$ below it, for $`i\ge1`$, contributes at most $`4\cdot2^{iL}`$ faces including both choices of vote. Write $`H_0=2^\nu`$, $`B_0=2^L`$. Up to and including level $i$ the count is at most $`H_0 B_0^i`$, by induction from $`2^m\le H_0`$ and $`H_0/B_0+4\le H_0`$. Hence

```math
 C_{\lt a}\le 2^{\nu+(a-1)L},\qquad
 C_a\ge 2\cdot2^{L-2\nu}\cdot2^{\nu+(a-1)L},\qquad
 \frac{2e}{T}\le 2^{-(L-2\nu)}.
```

Here $`C_{\lt a}`$ counts all preceding votes, including every graph endpoint. Since it is nonzero and $`2^{L-2\nu}\ge2`$, the absolute vote difference exceeds one. Thus neither half charge $`d_R,1-d_R`$ can vanish. There is only one possible occupied box in each half, proving both the charge and radius-zero promises. The correct sign threshold follows from the vote difference.

### Choosing a polynomial length

High bits suffice for all band and column masks. Witness and phase taps are direct named wires. The combined gate count is $`g=O_K(F+\nu+1)`$ with a constant independent of $L$. Counting those wire names in full gives

```math
 i=2\rho+15,\qquad H=2\rho+21,\qquad
 N=4KL+46+4c+g(5+2w)+2w .
 \qquad (2)
```

It suffices to ensure $`N-D(N)\le6j(L-2\nu)`$.

* In ordinary mode $`4K\lt6j`$. A sufficiently large polynomial $L$ in $`F+\nu+2`$ pays for $`12j\nu`$ and the $`O_K((F+\nu+1)\log(L+F+\nu+2))`$ overhead from the strict linear surplus. In particular the polynomial can have fixed degree and coefficient.
* In small mode $`4K=6j`$. Take $`L=2^{A p(n)}`$ with a single sufficiently large integer $A$. For all larger choices of $A$ the gate count and $`\nu`$ are dominated by $L$, and $`w\le A p(n)+O_K(1)`$. The required excess $`N-4KL+12j\nu`$ is at most $`C(A+1)p(n)^b`$ with $C$ independent of further increases of $A$. But $`D(N)\ge c_0 A^b p(n)^b`$ for a positive constant $`c_0`$ once $N$ is large enough. Choose $A$ once for this inequality, the initial lengths and $`L\ge2\nu+1`$. The resulting $L$ is polynomial in $`n+2`$.

Only the binary dimensions, header and circuit are printed. This proves the lower direction. The factoring of the graph bit before the batch uses no ability to construct a location on the input grid.

## Checks and limits

[Stretch.lean](Stretch.lean) verifies the two-coordinate image rule, preservation of the half, both signs and absence of extra full faces in the pure block dilation. [Budget.lean](Budget.lean) checks (2), the address increment, the fallback inequality after integer bounds, the prefix estimate and the dilution arithmetic. Both use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The inlet override, imported layout and cover, circuit costs, uniform padding and class translations remain hand arguments.

[placement.py](placement.py) checks 364 dilations with 2,860 full faces among 1,904,000 physical cells, including 276 mixed examples. For 16 additional combined boards it enumerates the candidate change cells and checks 92,788 literal faces, 1,560 minority votes, occupied charges and the dilution bound. The small base arrays in those tests exercise the inlet and vote accounting independently of any graph routing. An initial test assumed the central box columns were zero and one. The correct columns are one and two for four boxes across. [charges.py](charges.py) checks 768 ordinary and 384 small padding samples for $`D(N)=p(N)^b`$ with illustrative gate budgets and one exponent per parameter family. The largest sampled $A$ is 256. Of 2,736 upper arithmetic samples, 1,377 use the ordinary branch, 808 the small branch and 551 fail the eventual guards at finite lengths. This is separate from the asymptotic proof. Replay with the [pinned setup](locations.md#scope-and-checks).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote
python3 -B -Werror "$d/placement.py"
python3 -B -Werror "$d/charges.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Stretch.lean" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Budget.lean")
```
