# Lists forced by a short affine interface

**SYNTH · locality and raw pin costs.** The supervisor proposed packing small sets with more positions than direct readers. The packing works with arbitrary nonlinear processing in the prefix. The large list is at the specific label of the zero table. Affinity of the carried signals lets differences from collisions at unrelated inputs be used simultaneously there. Choosing **which** disjoint sets to use supplies a factor of order $n$ in the logarithm.

## Model and transition

Let $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$, $`L=N/B`$ and $`H=s\log s`$. Logs are binary. Let $Y$ be exactly the tables computed on one address by at most $s$ paid binary AND or OR, unary NOT and constant gates. Inputs, wires, fan-out and output choice are free. Write $`\Lambda=\log |Y|\le H+O(s)`$ by the [reachable gate encoding](https://github.com/amcnamara/research-complexity/blob/17cd902514466798689f3623a3d6b2ea475cf952/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md#smaller-oracle-interface). At most $`s+1`$ pins of a rooted tree of reachable gates need arbitrary indices and the other description costs $`O(s)`$ bits.

An acyclic outer network decides membership on every table by $`O(L)`$ arbitrary one-bit gates. The initial stage has $q$ gates. Its entire interface $f$ to the suffix consists of some initial answers and at most $`\tau=o(N)`$ distinct optional raw taps. Include all taps in $f$ even if free. All these signals are affine in the table bits, with arbitrary offsets. Write $`\rho\le q+\tau`$ for the rank of their linear parts. The suffix may use the signals arbitrarily and take fresh raw inputs. Count raw pin occurrences with repeats in both stages as $`W_1,W_2`$, and put $`W=W_1+W_2`$. Exempting the $`\tau`$ named taps only weakens a lower bound. Every other raw input to the suffix is charged. Total pins including internal wires and tags are at least $W$.

Write $`b_0=\log|\{y\in Y:f(y)=f(0)\}|`$ and $b$ for the largest such logarithm over labels. For every fixed $`\delta>0`$ we have

```math
\begin{aligned}
 W\le (4-\delta)N &\ \Longrightarrow\quad
 b\ge b_0\ge (8/3-o(1))n\log^2 n,\\[0pt]
 W\le (3-\delta)N &\ \Longrightarrow\quad
 b\ge b_0\ge (1/2-o(1))H .
\end{aligned}
\qquad (1)
```

These are estimates from below, with no claimed optimal constants in list length. They apply regardless of nesting, including the requested $`O(n/\log n)`$ bound. No physical output has to specify the list. The proof uses no assumptions on the internal cost of the outer gate tables. It applies to the one-language convention in particular. The positive ball used here is specific to the inner family. A log-size upper bound alone would allow even a singleton catalog.

### A paid ball of near-maximal radius

For $`\ell=\log s`$, set $`u=\lfloor\ell-6\log\ell\rfloor`$, $`R=2^{\lceil3\log\ell\rceil}`$ and

```math
 t=\left\lfloor s(\ell-12\log\ell)/n\right\rfloor
   =(2-o(1))n\log n .
 \qquad (2)
```

At large lengths **every** table of weight at most $t$ is positive. Here is the whole-address specialization of [MERGE's multi-output table and sparse lookup](https://github.com/amcnamara/research-complexity/blob/bc6afb998f59ca8a81d06f37b6a48d0ecd13f519/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/profiles.md#a-multi-output-table). The extra factor over the [earlier chunk bound](https://github.com/amcnamara/research-complexity/blob/9561db577c33ede7dcb5e2eb922c16ba67c7a0c2/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md#accepted-family) comes from sharing the offset tests across row groups and across output bits.

Take any nonempty support of size at most $t$. A binary linear map on the address into $`a=\lceil 2\log t\rceil+1`$ bits is injective on this support for some choice of its entries. A random map loses each pair with probability $`2^{-a}`$. Form its bits in $`O(na)`$ gates using four gates per binary XOR. Compare to each listed image and OR suitable flags to get the binary number of the corresponding row, with arbitrary default when unmatched. This costs $`O(t\ell)`$ including a presence bit.

Store the original $n$-bit addresses in those rows, padding to a multiple $M$ of $R$ with $`t\le M\lt t+R`$. Build equality indicators for the high part of a row number and the $R$ possible offsets. In batches of at most $u$ offset indicators form every subset OR by adding a single literal to a previous subset, with a common empty zero. For each high part and each output bit, OR one subset from each batch, mask by the high indicator and combine the high parts. The costs are bounded by

```math
 O((M/R+R)\ell)+\lceil R/u\rceil 2^u+1
 +n(M/R)(\lceil R/u\rceil+1)
 \ \le\ tn/u+O(s/\ell).
```

Here $`nR`$, $`nM/R`$, the setup and the final whole-address equality test all fit in the remainder. Require presence and equality, so even an unlisted address with a listed image fails. The slack $`s-tn/u=\Omega(s\log\ell/\ell)`$ pays for the remainder. The empty support costs one constant. Conversely $`\log\binom Nt\ge t(n-\log t)`$ and the catalog bound preclude a larger leading radius.

## Charging the suffix and counting low reader degrees

Let $P$ be the set of fresh positions read in the suffix. A table agreeing with zero on $P$ and giving $`f(0)`$ passes, since zero passes. These equations leave dimension at least $`N-\rho-|P|`$. Hence

```math
 W_2\ge |P|\ge N-\rho-\Lambda .
 \qquad (3)
```

This is the [zero-kernel control](https://github.com/amcnamara/research-complexity/blob/8ce6c4ba17f354a1765d58a43d0ce5bd2867c557/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/sharp.md#a-suffix-with-arbitrary-logic). It uses no identifying property of $f$. A pin used in each of the two stages is paid in each.

For an untapped position $i$, let $`D_i`$ be the set of initial gates reading it directly. Write $`m_j`$ for the number of such positions with $`|D_i|\le j`$. Since every other untapped position costs at least $`j+1`$ raw pins,

```math
 (j+1)m_j\ge(j+2)N-W-(j+1)\tau-\rho-\Lambda .
 \qquad (4)
```

In particular the two hypotheses in (1) give $`m_2=\Omega(N)`$ and $`m_1=\Omega(N)`$ respectively. The separate estimate $`W_1\ge(j+1)(N-\tau-m_j)`$ is available without the suffix argument.

## From separate excesses to one list

Call an untapped set $S$ overfull if $`\left|\bigcup_{i\in S}D_i\right|\lt |S|`$. On the cube supported on $S$, record the answers of those direct readers, once per physical gate. The transcript takes fewer than $`2^{|S|}`$ values. Two distinct cube points give the same transcript. In topological order every remaining gate has fixed raw inputs outside $S$ and equal earlier answers. Thus all initial answers coincide at that pair. So do all taps. By affinity their nonzero difference $`v_S`$ has $`f(v_S)=f(0)`$ and is supported on $S$.

If $p$ overfull sets are pairwise disjoint and each has at most $k$ positions, then for every $`r\le p`$ with $`rk\le t`$,

```math
 2^{b_0}\ge\sum_{i=0}^{r}\binom pi .
 \qquad (5)
```

Indeed take the XOR of the chosen nonzero differences on any at most $r$ sets. The disjoint supports make all these tables distinct. They have weight at most $`rk`$ and the affine output is always $`f(0)`$. The individual pairs need not have the same label, base table or answers at shared gates. Only the sets of raw coordinates are disjoint. The collision and summation argument for (5) works even if an affine map agrees with $f$ only on the ball, provided $`k\le t`$. The reduction (3) separately needs control outside the ball.

**Two-reader sets.** Add two dummy vertices to the $q$ gate names. Represent each of the $`m_2`$ positions by an edge on the resulting $`v=q+2`$ vertices, padding missing readers with distinct dummies. Parallel edges are distinct positions. Any set of more edges than incident vertices gives an overfull set even after removing the dummies from the count.

For every integer $`d\ge2`$, the number of edges in a remaining graph with no such set of size at most $`k=3d`$ is at most

```math
 U(v,d)=v\left(2+(2v)^{1/d}\right).
 \qquad (6)
```

This is [Bujtás and Tuza, Corollary 6](https://arxiv.org/pdf/1309.6506#page=11) with excess parameter zero, including the multigraph convention. When $`v\lt k`$, any $`v+1`$ edges suffice. A direct argument also gives (6). If there are more than $`U(v,d)`$ edges, remove vertices of current degree at most $`2+(2v)^{1/d}`$ until all degrees exceed this threshold. A nonempty core survives by charging deletions. From any core vertex more than $`2v`$ walks of length $d$ are possible without immediately reversing an edge, so three reach the same endpoint. Their union is connected and has more edges than vertices. Indeed a tree allows only a simple path. In a unicyclic multigraph a walk using the cycle has fixed approach and exit paths and at most two directions, each determining the number of traversals at this length. A walk avoiding the cycle would be strictly shorter. This is [Zhang v1, Lemma 4.3](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=9) and includes a cycle of two parallel edges.

Remove only the selected edges each time. At termination we have $p$ disjoint sets of positions and

```math
 3dp\ge m_2-U(v,d).
 \qquad (7)
```

This uses the **density** $`m_2/v`$, of order at least $B$ in the fixed-deficit case. Merely bounding the minimum degree by four would lose a factor of order $`\log n`$ in (1).

### Evaluating the tradeoff

More generally assume $`m_2=\Omega(N/n^a)`$ for a fixed $`0\le a\lt4`$. Take $`d=\lceil(n+1)/((4-a)\log n)\rceil`$. Then $`v=O(N/B)`$, $`(2v)^{1/d}\le n^{4-a}`$, and $`U(v,d)=o(m_2)`$. Thus $`\log p=n-O(\log n)`$. With $`r=\lfloor t/(3d)\rfloor`$ we get

```math
 b_0\ge r\log(p/r)\ge
 \left(\frac{2(4-a)}3-o(1)\right)n\log^2 n .
 \qquad (8)
```

This uses $`\binom pr\ge(p/r)^r`$. Taking $`a=0`$ gives the first implication of (1). In particular one constant fraction saved from the leading four forces the same order of list bits regardless of how small that fraction is.

A finer consequence describes vanishing savings. On any subsequence where $`D=m_2 B/N\to\infty`$, choose $`d=\lceil(n+1)/(\log D-\sqrt{\log D})\rceil`$. Then $`U(v,d)=o(m_2)`$ again and $`\log(p/r)=n-O(\log n)`$. Consequently

```math
 b_0\ge(2/3-o(1))n\log n\log D.
 \qquad (9)
```

For $`b=O(n\log n)`$ this forces $`m_2=O(L)`$ and $`W\ge4N-O(L+\tau)`$. For $`b=o(n\log^2 n)`$ it forces $`m_2\le L n^{o(1)}`$ and $`W\ge4N-O(\tau+L n^{o(1)})`$. These forms expose the effect of the free taps on smaller savings.

**One-reader sets.** Assign each of the $`m_1`$ positions to its unique direct reader or to one common dummy. Pair positions within each class. We get at least $`(m_1-q-1)/2`$ disjoint overfull pairs. If $`m_1=\Omega(N)`$, apply (5) with $`k=2`$ and $`r=\lfloor t/2\rfloor`$ to obtain

```math
 b_0\ge (1-o(1))n^2\log n=(1/2-o(1))H.
```

This gives the second implication in (1). In fact whenever $`b\le (1/2-\epsilon)H`$ for fixed $`0\lt\epsilon\lt1/2`$, the same computation forces $`m_1\le q+1+2^{(1-2\epsilon+o(1))n}=O(L)`$ and $`W\ge3N-O(L+\tau)`$.

**Scope.** Hence a list of $`o(H)`$ bits rules out every fixed saving below $`3N`$. A list of $`o(n\log^2 n)`$ bits rules out every fixed saving below $`4N`$. The [single-name construction](https://github.com/amcnamara/research-complexity/blob/ec67df9554aec0a443ba4244e83cde6ae84cb0be/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/transfer.md) spends $`(4+o(1))N`$ pins with no list ambiguity. At the other end an empty interface can leave $`\log|Y|=(1+o(1))H`$ bits. The lower bounds concern the interface and decision, with no demand to output projection lists. They give no ordinary circuit lower bound and no necessity of an affine interface.
