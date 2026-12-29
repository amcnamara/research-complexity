# A packing with only names free

Here is a lower family for [the density estimates](count.md) at locality three. It allows **all** $r$ data bits to be name bits and pins every truth entry. We give two options for the background. The first alone answers the linear-dimension question with an explicit count. The second recovers the sharper rate when $r$ is smaller.

## The path and the positions

Take a simple graph $G$ on the $r$ inputs with degree at most 40 and an edge between every two disjoint sets of $r/4$ inputs. Such graphs exist by the [permutation argument](../bit-dense-control/families.md#a-disjoint-family) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e`. For completeness, join each site to its image in 20 independent uniform permutations, dropping loops and repetitions. The chance of missing a particular ordered pair of quarter sets in every permutation is at most $`(3/4)^{5r}\le e^{-20r/16}`$. There are at most $`3^r`$ pairs. Fix any successful graph. It need not be produced by a uniform generator.

Use gates in this order.

1. Two constants, zero then one.
2. For each input $i$, a copy gate with a single varying name $`2+x_i`$, referring to the first or second constant. Put their value registers at **one-based positions two and three**. Only the low position of each printed address varies.
3. One AND of the corresponding copies for each edge, then a binary tree of XORs with output last.

The output is $`H(x)=\bigoplus_{\{i,j\}\in E(G)} x_i x_j`$. For $g$ gates we have $`g\le41r+1`$. Use $q=2g+4$ vertex coordinates for the [promoted path](../bit-optional-statistic/maps.md#making-the-excursion-mandatory) at `6a20926a8440bfc40285a8d1322b3b36aa9b92a5`. Keep the colour first. Put $L=g+3$ progress bits $`u_1,\ldots,u_L`$ and gate registers $`z_1,\ldots,z_g`$ in the remaining positions subject to the two placements above. Write $`u_0=1`$ as a constant. Put $`G_i`$ for gate $i$ on earlier register values, including the variable copy choice. The rules are

```math
\begin{aligned}
S^u_i&=u_{i-1}, & P^u_i&=u_i u_{i+1} \quad(i\lt L),\qquad P^u_L=0,\\[0pt]
S^z_i&=u_{i-1}G_i(z), & P^z_i&=u_{i+1}z_i,\\[0pt]
S^c&=(u_{g+2}\lor\neg u_{g+1}) z_g, &
P^c&=u_{g+2}(\neg u_{g+3})z_g .
\end{aligned}
```

The clock successor rule includes $i=L$. In each copy row print the progress bit first and the changing register name second, with a fixed AND table. The two address possibilities are in range, distinct from the progress bit and differ exactly in one raw print bit even after widening the names. No predecessor list needs the input choice. All other used arguments are distinct within each list. For the XOR tree use distinct gate indices at every merge. Thus all $`2^r`$ assignments are valid, with individual free positions throughout.

For the mutual tail equations $P(S(v))=v$, the last clock bit is zero and every earlier set clock bit requires its predecessor. The clock is therefore a prefix of length $t$ with $`0\le t\lt L`$. The returned gate equations force $`z_i=u_i u_{i-1}G_i(z)`$, so values are correct through gate $`\min(t,g)`$ and zero thereafter. This uses only the fact that **both** possible names are earlier registers. The returned colour is forced to $H$ at $t=g+1$ and zero otherwise. Conversely these words advance by $S$ to the next prefix, adding each gate value when due. The successor colour equals $H$ on reaching prefixes $g+1$ and $L$, and is zero otherwise. The predecessor restores the earlier word. It also fixes zero. Consequently there is just one path with exactly $L$ edges, and every other vertex is isolated. Its sole non-source endpoint has colour $H$.

## Width and errors

The [graph character bound](../bit-dense-control/robust.md#a-matching-order-of-loss-from-a-product) concerns **these same data coordinates**. On any subcubic tree choose a cut with at least $r/3$ sites per side. At least $r/12$ rows of the binary cross adjacency are nonzero. A basis of columns covers them, at most 40 per column, giving binary rank $`s\ge r/480`$. After row and column signs, $`(-1)^H`$ on this cut is a bilinear character matrix with $`2^s`$ orthogonal distinct rows, all equally repeated. Its squared operator norm is $`2^{r-s}`$. A rank $R$ real approximation of the bit within mean square error $1/9$ gives a sign approximation of rank at most $R+1$ by subtracting twice the table from one. Its column space must capture at least $`(5/9)2^r`$ squared norm, so

```math
R+1\ge(5/9)2^{r/480}.
```

This is above the required threshold for large $r$. Either constant would work if one colour had fraction at most $1/9$, so both colours exceed that fraction. Even after any deletion of up to $1/9$ of a face, **every Boolean completion** correct elsewhere still needs the displayed rank. This does not control arbitrary unbounded values on holes.

## Many disjoint copies

**Explicit padding.** Put $n=m-q$. In each of the $2n$ additional rows use arity three, an ordered triple of distinct names among all $m$ positions and an all-zero table. Ignore those coordinates in the original rows. A mutual tail and its head both have zero added coordinates. Thus the projection gives a bijection of mutual edges, preserving the source and every endpoint. Names in these padding rows are immaterial and are still paid for under this syntax. All layouts have the same free positions. Reading the fixed rows recovers the entire choice, giving exactly

```math
M_0=((m)_3)^{2n}
```

pairwise disjoint faces in this packing. For $`r\le m/100`$ one has $`n\ge0.18m-6`$, so $`M_0\ge 2^{(0.18-o(1))N}`$. Since $`A_m=2^{6m\log_2 m+O(m)}`$ and $`N=6m\log_2 m+O(m)`$, even one point per face gives fraction at least $`2^{-O(m\log m)}`$ among promised prints. There are $`2^r M_0`$ members. Hitting every full face of this packing costs exactly $`M_0`$ deletions, and spoiling the bounded-error guarantee on every face requires more than $`2^r M_0/9`$. These charges are in absolute prints.

**Sharper padding.** Alternatively, use the [guarded loop construction](../bit-dense-control/robust.md#a-matching-order-of-loss-from-a-product) with $`h=O(m^{2/3}\log m)`$ guard coordinates as specified in [the denominator proof](../bit-dense-control/density.md#preserving-the-exponent-under-the-full-promise). Of the $`A_{n-h}4^{-(n-h)}`$ backgrounds on $n-h$ coordinates fixing zero in both maps, at least half can be extended to have only a loop at zero as mutual edge. Use one extension per eligible print. Take the product with the path, renaming the background coordinates by the fixed offset $q$. The path retains the first positions, in particular names two and three. Every mutual edge projects to one in each factor, and conversely. Again all added coordinates are zero along every edge. The base print is recoverable. This supplies at least

```math
\tfrac12 A_{n-h}4^{-(n-h)}
\ \ge\ A_m4^{-m}2^{-O((r+h)\log m)}
```

disjoint faces since $`n-h\ge m/10`$ eventually. We need no disjointness **between** the two packing options. Divide this last estimate by the [promised count](count.md) and use $`h\log m=o(m)`$. This gives both lower rates for the hitting fraction and the union, with the colour bounds for the union. In particular they hold even if only name bits may be free.

**One evaluation rule.** On both packings the ordinary Boolean circuit that unrolls $m$ mutual steps from zero, keeping the current word on failure, returns the final colour. It sees all printed positions. A multiplexer per name and a constant-size local table lookup cost $`O(m^2)`$ gates for one map evaluation, including decoding. Word comparison and selection add $O(m)$ per step. The resulting $`O(m^3)`$ family is generated in polynomial time from the printed length, which determines $m$, with any default at other lengths. Here $L\le m$ by construction. There is no need to recognize an expander, test the promise or receive advice. This correctness statement concerns the packings only.
