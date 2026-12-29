# Two records change, three answers on each side

This is the lower bound for [the exact-three colour test](colour.md). Use the injective tables and the two-batch experiment of [bit-bounded-unary](../bit-bounded-unary/batches.md) at `731db365827c149f2fdf31544c79d83bf3826cdd`. Its earlier vertex layout compared two **unique** answers. Adding a fixed second component to both would leave a common answer across opposite colours. Instead a single change of address now affects two predecessor records. It breaks one cycle of dependencies and simultaneously removes one coordinate from a different tail.

## Wires

Let $`C=\{1,\ldots,n\}`$, $`Z=C\times[H]`$ and $`|B|=k`$. In each group one label $`z_i=(i,\sigma_i)`$ is live. Let $`\ell_z`$ be the live indicator, $`\delta(z_i)=i`$ and $`\delta(z)=\bot`$ on dead labels. Take injections $`\gamma:C\to B`$, $`\beta:B\to Z`$. The dependency map is $`h=\delta\beta\gamma`$. Put $`x_{z_0}=c`$ for the first step of a chain. There is no extra coordinate at index zero.

Use $`m=2+4Hn+2k+n`$ bits. The colour is $c$. Each row below specifies one output record of each map. In the live rows $`z=z_i`$. Every conditional choice is made when writing the record.

| Position | $S$ | $P$ |
|---|---|---|
| $c$ | $`\neg q`$ | $q$ |
| $q$ | $c$ | $`t_{z_1}`$ |
| $`x_z`$ | constant $`\ell_z`$ | $`y_z`$ |
| $`y_z`$ live | $`x_{z_{i-1}}`$ | $`w_{\gamma(i)}`$ |
| $`y_z`$ dead | $`d_z`$ | $`d_z`$ |
| $`t_z`$ | $`y_z`$ | $0$ |
| $`d_z`$ | $0$ | $0$ |
| $`p_i`$ | $1$ | $`a_{\gamma(i)}`$ |
| $`a_b`$ | $`x_{\beta(b)}`$ | $`t_{\beta(b)}`$ |
| $`w_b`$ | $`a_b`$ | $0$ |

Across both maps there are $`4+4Hn+3k+n`$ nonpadding names. The upper bound of two holds per coordinate as follows.

* $c$ feeds $q$ and the first live $y$ in $S$. The two colour records read $q$.
* An $x$ feeds at most one chain step and one $a$ record. A $t$ feeds at most one $a$ record and the anchor at $q$. These counts use injectivity of $`\beta`$.
* A $y$ feeds the corresponding $x$ and $t$. A dead $d$ is read twice, once in each map, for $`2(H-1)n`$ named dummy dependencies. Supplying one there affects both outputs. Live $d$ positions are unused.
* An $a$ feeds the corresponding $w$ and at most one $p$. A $w$ feeds at most one live $y$, by injectivity of $`\gamma`$. No $p$ is read.

The arities are fixed. Only the successor tables at $x$ vary. The chain and the anchor may disclose the signs early, and the proof below permits that.

## Edges on the whole cube

Write $`U=S(0)`$, supported on $c$, the live $x$ positions and all $p$ positions. Then $`P(0)=P(U)=0`$. Define $Y$ supported on $q$, the live $y$ positions and the $`a_b`$ with $`\ell_{\beta(b)}=1`$. We have $`S(U)=U\oplus Y`$. Write $`W=S(Y)`$, supported on the live $x$, all $p$, the live $t$ and the $`w_b`$ with $`\ell_{\beta(b)}=1`$. In particular $W$ is blue, with nonempty $t$ support.

A tail satisfies exactly the following equations, by substitution into $`P(S(v))=v`$.

```math
\begin{aligned}
t_z=d_z=w_b&=0,\qquad c=c,\qquad x_z=\ell_z c,\\[0pt]
p_i&=x_{\beta(\gamma(i))},\qquad q=y_{z_1},\qquad a_b=y_{\beta(b)},\\[0pt]
y_z&=0\ \text{on dead labels},\qquad y_{z_i}=a_{\gamma(i)}.
\end{aligned}
```

In the first line, $`x_z=\ell_z c`$ follows successively along the live chain from $c$, with every dead $d$ forced to zero. All other equations remain sufficient as well. Thus the live $y$ bits are constant along $h$ with zero value at $`\bot`$.

* **Intact.** Let $h$ be one cycle through all $n$ positions. The live $y$ bits have one free common value, independent of $c$, and every $`p_i=c`$. The four tails are $`0,U,Y,U\oplus Y`$. The complete nonisolated graph is
```math
0\longrightarrow U\longrightarrow U\oplus Y\longrightarrow W\oplus Y,
\qquad Y\longrightarrow W .
```
The additional source $Y$ and both sinks are blue. The nonzero $t$ block of $W$ and the $c,q$ bits separate the vertices.
* **Break at row $i$.** Redirect $`\gamma(i)`$ to an address outside $`\gamma(C)`$. Its target under $`\beta`$ must be dead, since the used addresses already exhaust the live labels. Every live $y$ now vanishes. All $p$ positions but $`p_i`$ equal $c$, while $`p_i=0`$. Write $`R=U\oplus e_{p_i}`$. The tails are zero and $R$. The only edges are
```math
0\longrightarrow U,\qquad R\longrightarrow U\oplus Y .
```
The latter successor follows because $S$ ignores the $p$ block. The three nonzero vertices are distinct and red.

All heads are successors of tails. These lists exclude stray sources, sinks and loops. The same whole successor map and the same proposed second step work on the two sides. Without the change at $`p_i`$, the surviving nonzero tail on the broken side would still be $U$, leaving only **one** answer.

## Two batches

Apply [the projected counting argument](../bit-bounded-unary/batches.md) at `731db365827c149f2fdf31544c79d83bf3826cdd` with $`k=Ln`$, $`H=64L^2`$ and sufficiently large fixed $L$. Its conclusion supplies a single-cycle injection pair with a row whose tests of $`\gamma(i)`$ all admit a spare address, for any capped deterministic two-list tree with

```math
Q=\left\lfloor n\log_2(n)/(16H)\right\rfloor
```

tests. Here are the precise observation hypotheses needed to reuse it.

1. The first list is independent of the signs. Every test of $`\beta(b)`$ on it is a predetermined Boolean mask on $Z$. Here the two possible masks come from the supplied $x$ or $t$ block. The first-list partition by **all** such tests is independent of the signs.
2. Fix signs after this list so that each part of size at least $`\sqrt n`$ has live density at most $`2/H`$, as in that proof. Give these signs for free before choosing list two. All observations except the two types of address tests are now fixed by the probes. This includes even the $q$ anchor, the entire chain and the responses when private zeros are set to one.
3. The second list depends only on those signs, $`\gamma`$ and the first replies on $`\beta`$. Each test of $`\gamma(i)`$ uses an arbitrary mask from the $a$ or $w$ block. They define one joint cell per row, regardless of which predecessor output was tested. Each mask is charged. The proof only uses the available predicates, so a repeated table parameter is allowed.

There is a timing issue with a direct simulation. A $`\beta`$ mask can be supplied at the earlier successor address row. Simulating an unconditional first-list $`p_i`$ test before knowing the signs would require knowing which earlier predecessor row is live. **No such simulation is needed.** The prior counting proof fixes the signs after defining the first $`\beta`$ partitions, then uses arbitrary $`\gamma`$ row predicates. It applies at that level, with the present first $`p_i`$ predicates already specified. For counting, cap the tree on all histories by stopping at any prefix without a promised continuation and allowing empty lists. The final inputs have the new exact-three promise.

The address change preserves every reply in both lists, including both uses of the changed parameter. This proves the hidden lower bound. One extra initial list of $`Hn`$ probes of the $x$ constants simulates free public tables, so a public single list must cost more than $`Q-Hn`$ for some promised input. With any number of batches each of the $n$ disjoint pairs of predecessor records must be touched on an intact input with a spare, or the corresponding change would preserve the transcript. Padding the output maps with zeroes and ignoring the new coordinates forces both ends of each edge to have zero padding. Thus all these lower bounds apply at every sufficiently large width.

## Whole observations and printed bits

One whole observation returns both maps at one supplied vertex. Expanding it to $`2m`$ bit tests in the same batch gives $`\Omega(\log m)`$ whole observations below the respective thresholds and $`\Omega(1)`$ above. The same [fixed masks and three observations](colour.md#the-resulting-decision) give matching upper bounds. Reading one full map at a time changes the costs by at most two within the same number of batches.

For printed access use [the one-based format](../bit-partition/partition.md#partition-and-costs) at `6579feed7ae7e5db0e347673b9cee6129c5e1043`. With one arity bit, one name slot and two truth-table slots per unary record the length is $`N=2m(3+\lceil\log_2(m+1)\rceil)`$. Take $n$ a power of two, $`H=2`$, $`k=2n`$, $`m=13n+2`$. Give the $`a_b,w_b`$ coordinates the respective names $`2n+b,4n+b`$ for offsets $`0\le b\lt 2n`$. The other names fill the remaining positions, with colour first. Map the core bijectively to even Hamming weight offsets, then send these under $`\beta`$ to the live labels so as to make one cycle. Send odd offsets to distinct dead labels.

For each row and each low bit among the $`\log_2(2n)`$ offset bits, flip **that bit in both** predecessor names $`a_{\gamma(i)}`$ and $`w_{\gamma(i)}`$. This is precisely a legal spare change and no other printed bit changes. The $`n\log_2(2n)`$ pairs of positions are disjoint. An exact reader must hit each pair on the intact input even with public tables and unrestricted adaptation. Taking the largest such $n$ fitting the width and padding as above gives $`\Omega(N)`$. Reading the whole input in one list attains it. The same lower bound applies to full search, since any answer on these inputs has the required colour.
