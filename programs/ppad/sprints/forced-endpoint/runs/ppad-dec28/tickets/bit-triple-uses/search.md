# A full answer still needs the fourth batch

Keep joint use two and the [same exact-three promise and observations](colour.md). Now the output must be **any one** of the three vertices, with no fixed selection rule. Even when all three colours are publicly fixed to blue, linear map-bit cost first becomes possible at **four** hidden batches or **three** with public tables. Below those thresholds the cost is $`\Theta(m\log m)`$, and from them onward $`\Theta(m)`$. This also applies at every larger use bound. Revealing the bit leaves this search lower bound intact.

For an upper bound, use [the affine prefix](../bit-unary-batches/batches.md#upper-bounds-and-what-the-last-list-buys) at `b69c129030a0a7d4738e10e327be5a515ccaa1bb`. The lists are

```math
U=S(0),\quad V=S(U),\quad (T=S(V),P(V)),\quad P(T).
```

If $`P(V)\ne U`$ output $U$. Otherwise $V$ is a head. If $`P(T)\ne V`$ output $V$. Otherwise $U$ and $V$ are distinct internal vertices. By ternary XOR with zero their sum is a nonzero tail, and it cannot be a head since that would put zero among the heads. Thus return $`U\oplus V`$. Public tables supply $U$ for free. For a single list the [coordinate masks](colour.md#the-resulting-decision) suffice.

## Two independent address systems

For each system use sets $C,B,A,Z$ with $`|C|=n`$, $`|B|=Ln`$, $`|A|=Mn`$, $`Z=C\times[H]`$. The parameters $L,M,H$ are large fixed integers. The two systems have their own signs and injections

```math
C\xrightarrow{\gamma}B\xrightarrow{\beta}A\xrightarrow{\alpha} Z.
```

Write $`z_i=(i,\sigma_i)`$ for each group's live label, $`\ell_z`$ for the live indicator, $`\delta(z_i)=i`$ and $`\delta(z)=\bot`$ on dead labels. In the intact state $`h=\delta\alpha\beta\gamma`$ is one cycle through $C$. In the broken state redirect a single $`\gamma(i)`$ to an unused address. Since the injections already send the $n$ used addresses to all $n$ live labels in the intact state, this makes just that arrow dead. Every orbit then reaches $`\bot`$.

Prepend one blue colour coordinate with both outputs zero, read nowhere. The two systems occupy disjoint blocks with the following records. A live row is written with $`z=z_i`$. All choices of input names are fixed at construction. There are no conditional operations on a supplied vertex.

### First block

Number the core cyclically, so $`i+1`$ wraps around. This fixed cyclic order is independent of $h$.

| Position | $S$ | $P$ |
|---|---|---|
| $`c_i`$ | $1$ | $`r_{i+1}`$ |
| $`x_z`$ | constant $`\ell_z`$ | $`v_i`$ live, $`d_z`$ dead |
| $`r_i`$ | $`c_i`$ | $`w_{\gamma(i)}`$ |
| $`v_i`$ | $`c_i`$ | $`w_{\gamma(i)}`$ |
| $`t_a`$ | $`x_{\alpha(a)}`$ | $`y_{\alpha(a)}`$ |
| $`w_b`$ | $`t_{\beta(b)}`$ | $0$ |
| $`y_z`$ | $`r_i`$ live, $`d_z`$ dead | $0$ |
| $`d_z`$ | $0$ | $0$ |

Width is $`(3+3H+M+L)n`$. There are $`(5+2H+2M+L)n`$ names. Each $c$ is read twice. Each $r$ feeds a $c$ and one live $y$, each $v$ one live $x$. A $w$ is read at most twice by the two matched records for one core row. Each $x,y,t$ is read at most once by injectivity. A dead $d$ is read twice, accounting for $`2(H-1)n`$ dummy reads, with all live $d$ positions unused.

Let $U$ indicate the $c$ positions and live $x$. Let $R$ indicate all $r,v$ and the $`t_a`$ with $`\ell_{\alpha(a)}=1`$. Let $W$ indicate the live $y$ and the $`w_b`$ with $`\ell_{\alpha(\beta(b))}=1`$. These three vectors are nonzero with disjoint supports. The source conditions hold and for all bits $e,f$ the successor in this block satisfies

```math
S(eU\oplus fR)=U\oplus eR\oplus fW.
```

Substitution in the tail equations gives $`d=y=w=0`$, $`c_i=c_{i+1}=e`$, $`x_z=\ell_z e`$, $`r_i=v_i=t_{\beta(\gamma(i))}`$ and $`t_a=r_{\delta(\alpha(a))}`$, using $`r_\bot=0`$. These are also sufficient, including at addresses outside the three images. Thus $`r_i=r_{h(i)}`$. Intact, all tails are the four displayed arguments of $S$. Broken, only zero and $U$ remain. In either case $`U\to U\oplus R`$ is present.

### Second block

Use fresh letters $`j_i,k_b,l_a,g_z,d_z`$ and the independent second set of parameters.

| Position | $S$ | $P$ |
|---|---|---|
| $`j_i`$ | $`j_i`$ | $`k_{\gamma(i)}`$ |
| $`k_b`$ | $`k_b`$ | $`l_{\beta(b)}`$ |
| $`l_a`$ | $`l_a`$ | $`g_{\alpha(a)}`$ |
| $`g_z`$ | $`g_z`$ | $`j_i`$ live, $`d_z`$ dead |
| $`d_z`$ | $0$ | $0$ |

The width is $`(1+L+M+2H)n`$. There are $`2(1+L+M+H)n`$ names. Each nondummy position feeds its own copy and at most one predecessor record, by all three injections and one live label per group. There are $`(H-1)n`$ dummy reads.

Every tail has $`d=0`$ and is fixed by both maps. The remaining equalities follow the displayed predecessor names, terminating at zero for a dead label. In particular $`j_i=j_{h(i)}`$ with $`j_\bot=0`$, and these values determine all other coordinates. There are two loops when intact, at zero and at a nonzero vector $J$ obtained by setting every $j$ to one. When broken only the loop at zero remains.

## Exactly three, even after accounting for the other component

Identify the vectors above with their embeddings in the full width $`m=1+(4+5H+2M+2L)n`$. Both ends of an edge must have zero leading colour. Edges in independent blocks must occur **simultaneously**. The second block therefore indexes copies of the first block's entire edge set. The zero source is valid since its first successor is $U$ and the second block stays at zero.

| First block | Second block | Nonzero source | Both sinks |
|---|---|---|---|
| Intact | Broken | $R$ | $`U\oplus W,\ U\oplus R\oplus W`$ |
| Broken | Intact | $J$ | $`U\oplus R,\ U\oplus R\oplus J`$ |

In the first row the internal vertices are $U$ and $`U\oplus R`$. In the second they are $U$ and $`U\oplus J`$. The preceding tail equations exhaust the edges, so no isolated or inconsistent helper creates an extra answer. Every answer is blue. **The two sets of three answers are disjoint** by the supports of $U,R,W,J$. An algorithm that knows the count, the colour and both possible forms still cannot give one common vertex.

## Lower bounds

Start a capped three-list tree on a counting input with **both** systems intact. This input need not be promised. As usual stop at a prefix with no promised continuation, preserving the original algorithm on all promised inputs. For each system the only variable address probes test arbitrary Boolean predicates of one entry of $`\alpha,\beta,\gamma`$. For instance the two $`t_a`$ records may inspect different masks on $`\alpha(a)`$. The first-list masks testing $`\alpha`$ are independent of the signs. All other probes are determined by the signs and supplied bits, including probes setting dummy inputs to one.

The [three-list estimate](hiding.md) gives a counting input with one undetected spare change available in **each** system. Compare changing just the first with changing just the second. Each change preserves all replies on the counting path and hence all lists. Both resulting paths are promised, now on opposite rows of the table. There is no compatible output. This proves the $`\Omega(m\log m)`$ hidden lower bound for at most three batches. Public tables reveal just the first block's live constants in addition to fixed data. An initial list of $`Hn`$ probes learns these, giving the same bound for at most two public lists. This remains valid if both systems' live sets are given before list two in the hidden experiment.

Even with unlimited adaptation an exact tree needs $`\Omega(m)`$ map-bit tests. On any doubly intact counting input, if some $`\gamma`$ row of each block is untouched, one can change either one to a spare. Thus a capped tree must touch every row in one block. The cap may be taken to be its worst promised cost by restricting to extendible histories. Expanding a whole observation of both maps to $`2m`$ tests in its batch gives the corresponding whole costs $`\Theta(\log m)`$ below threshold and $`\Theta(1)`$ from it, using the same upper bounds. Zero padding gives all sufficiently large widths. If only agreement is promised, the [paired colour examples](pair.md#whole-observations-and-printed-bits) already give the printed lower bound for search.

For the stronger printed statement with colour fixed blue, take $`H=L=M=2`$ for this separate example and $n$ a power of two. In each block use the even Hamming weight offsets among $`0,\ldots,2n-1`$ as the image of $`\gamma`$. Take $`\beta`$ bijective and choose $`\alpha`$ bijective so those even offsets lead to live labels forming one core cycle, and odd offsets to distinct dead labels. Give the first block's $`w_b`$ and second block's $`k_b`$ the one-based names $`2n+b`$ and $`4n+b`$ respectively. Fill all other names arbitrarily keeping colour first. The width $`22n+1`$ suffices. Start doubly intact. In the first block flipping a matching low bit of the two names in the $r,v$ predecessor pair makes a break. In the second block just one low bit at the $j$ predecessor suffices. Each block has $`n\log_2(2n)`$ disjoint sets of changed positions. Missing one set in each block again permits both completions. Thus the printed cost is $`\Theta(N)`$ even with unlimited adaptation and public tables, taking the largest fitting power of two and padding as needed.
