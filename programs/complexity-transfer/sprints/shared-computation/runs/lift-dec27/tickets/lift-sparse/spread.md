# What a truncated row law buys

This is a second route for **arbitrary** correlated rows. The [finite sampling theorem](transfer.md) does not require this hypothesis. Use its exact rectangle model. Width $w$ is the minimum maximum number of coordinates fixed at any node of a binary subcube DAG for the original Boolean clause search. It includes source and sinks, and the source is the whole cube.

**Claim.** Put any probability law on the allowed rows. Call it $R$-spread through order $k$ if every pattern on $j$ distinct coordinates, $`1\le j\le k`$, has probability at most $`R^{-j}`$. The law is only a proof device. There is an absolute $C$ such that for all positive integers $t,d$,

```math
w\ge t,\qquad k\ge\min(2t,n),\qquad R\ge C(t+d)2^{d/t}
\quad\Longrightarrow\quad D_A(F)\gt 2^d . \qquad (1)
```

This combines [GADGET's per-vertex deletion at 48b9a1b](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md) with [SYNTH's row-dependent requests at 412e90d](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/range.md). The modifications are the cap on the maximizing pattern, a law on the fibers, and requesting only the next memory or a single literal. For comparison, GADGET covers arbitrary total relations on full products. Here clause search lets the logarithm in the range test depend on $t$ instead of $n$.

## Two estimates on the full table cube

All column densities use the uniform ambient law $`\nu`$ on the $nm$ independent bits. No conditioning on the surviving table distribution is used in either external result.

**Tiny cells.** Put $u=t+d$. By [Lovett, Wu and Zhang, arXiv:1909.10658v2, Lemma 2.7](https://arxiv.org/pdf/1909.10658v2#page=8), a decision list of width at most $t$ has at most $`2^{Lu}`$ distinguished indices, including its default, capturing the first hit except on mass $`2^{-2u}`$, for an absolute $L$. Indeed at actual positive width $`a\le t`$ their bound uses $`(2+2u/a)^{O(a)}`$ indices. Constant lists are immediate. Take $`\eta=2^{-(L+2)u}`$. For an arbitrary common set $V$ of columns, list all cylinders $P$ fixing at most $t$ cells for which $`\nu(V\cap P)\le\eta`$, followed by a default. Their intersections with $V$ have union of density at most

```math
2^{Lu}\eta+2^{-2u}=2^{1-2u}. \qquad (2)
```

Indeed a table in the union has a first nondefault hit in the list. If distinguished, it pays at most $`\eta`$ at that index. Otherwise charge it to the ambient error. For nested surrounding sets the same reasoning works in decreasing order by inclusion, since the first hit has the larger surrounding set. Rectangles need just one $V$ per vertex.

**Local range.** Let $`K\ge1`$ be the constant in [de Rezende and Vinyals, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7), enlarged for binary logarithms. Put

```math
r=8K\log_2(4(t+1)/\eta).
```

Suppose a row law is $`(r/2)`$-spread through order $t$ outside a fixed set $J$ and $`\nu(B)\gt\eta/4`$. For each supported row $x$ prescribe one set $`D_x`$ of at most $t$ coordinates outside $J$. Some such $x$ realizes **all** bit patterns on $`D_x`$ as the table varies in $B$.

Otherwise choose for each row a missing pattern, giving a signed table cylinder disjoint from $B$. Changing all demands to ones can only decrease the size of their union. Fix the other cells while changing one cell. Either both values already work via a cylinder ignoring the cell, or the viable demands collapse to at most one value.

For the all-one demands each row has a set of at most $t$ cells. Replace the positive row weights by rational positive probabilities at most twice the originals, possible by finiteness. Under this law any specified $j$ cells belong to the demand set with probability at most $`(r/4)^{-j}`$ for $`1\le j\le t`$, since incompatible demands have probability zero and compatible ones force their addresses. Larger sets have probability zero. Realize the probabilities by a uniform list of $M$ copies in total. Replicate every entry $`\lceil r/4\rceil`$ times and add one fresh private element per replica. All sets are now distinct. A private element together with $j$ compatible real cells occurs with probability at most $`1/(M\lceil r/4\rceil)\le(r/4)^{-j-1}`$ whenever it occurs at all, since the real demands alone occur with probability at least $`1/M`$. Two private elements never co-occur.

Thus the family is $`(r/4)`$-spread at all orders with set size at most $t+1$. Lemma 13 with inclusion probability one half and error $`\eta/4`$ applies. Dropping the private demands only increases the hit probability. The original union has density at least $`1-\eta/4`$, contradicting disjointness from $B$.

## Use the spread hypothesis only twice per pattern

Choose $C$ so that $`R\ge2r`$ and $`\delta=(r/R)^t\le 2^{-d-2}`$, possible since $`r=O(t+d)`$. Suppose there are at most $`2^d`$ vertices. Ignore rows of probability zero. Process children before parents with global live row and column sets, initially full. At each vertex intersect the rectangle with the live product, getting $`U\times V`$.

* While the residual part of $U$ has ambient row mass greater than $`\delta`$, maximize $`|I|`$ **subject to** $`|I|\le 2t`$ and an address pattern of conditional probability at least $`r^{-|I|}`$ in that residue. The empty pattern qualifies. Extract its whole fiber as one group and repeat. The fiber has ambient mass greater than $`\delta r^{-|I|}`$ and at most $`R^{-|I|}`$. Hence $`|I|\lt t`$. Conditioned on the group, the row law is $r$-spread through order $t$ off $I$. A violating pattern on $`j\le t`$ more coordinates would extend the chosen one to a larger eligible pattern within the cap. Delete only the final residue globally.
* Delete globally the union in (2) for this $V$. Keep each group with its fixed addresses on $I$ and the original $V$ from **before** these deletions. Any pair in this vertex still live afterwards belongs to a group and its decoded pattern on $I$ selects a cell in $V$ of ambient density greater than $`\eta`$.

Total deletions cost at most $`1/4`$ on each side, using $`2^{d+1-2u}\le1/4`$. At the root use the final live product with empty memory. Its row law conditioned on survival is $r$-spread through order $t$.

A state at a vertex uses a rectangle of rows and tables live immediately before that vertex. It remembers values on $`|J|\lt t`$ letters whose addresses and decoded values are constant there. Its row law is $r$-spread through order $t$ outside $J$, and its table density is greater than $`\eta`$. The associated source cube fixes just the remembered bits.

At a sink, a word in this cube violating the answer would make some literal of the named clause true. If the variable is fixed this already contradicts validity. If free, request that singleton on every row and apply local range. The true literal is witnessed in the rectangle, again impossible.

At a branch, one child contains a subrectangle retaining at least half of each side in the current laws. If the first child misses more than half of either side, cross that missed part with the entire other side and use the second child. Otherwise take the first child's intersections. These pairs were live **after** the selected child. The retained row law loses at most a factor two on every nonempty pattern. For each retained row let $`I(x)`$ be its assigned child set. Request $`I(x)\setminus J`$ using local range. Fix the successful row $x$ and write $`I=I(x)`$. Forget $`J\setminus I`$ and query $`I\setminus J`$. Every branch has a witnessing retained table for this same row. Enter its child group crossed with the whole cell in the child's saved $V$ for that branch. This state satisfies the invariant with memory $I$, since even one live witness prevents deletion of the cell as tiny.

These transitions cover the entire old cube. Enlargement before a split can be absorbed into that split, and single-child steps can be bypassed. Only source width matters, so its derivation can be duplicated. All deletion costs were paid per physical communication vertex. The resulting source width at most $t-1$ contradicts $`w\ge t`$.

## Price of this argument

For $`R=\Theta(m)`$ and $`k=\Theta(m/\log_2 m)`$, choose $`t=\lfloor k/2\rfloor`$ at linear width in the assigned regime. Taking $`d=\lfloor(t/2)\log_2\log_2 m\rfloor`$ makes the required right side in (1) $`O(m\log\log m/\sqrt{\log m})=o(m)`$. Thus the exponent guaranteed for **every** such law is at least of order $`m\log\log m/\log m`$.

To certify $`d=\Omega(m)`$ via (1) with $`R\le m`$ would require $`t=\Omega(m)`$, hence order $`\Omega(m)`$. A supported pattern on $k$ letters has at least one row atom, so the maximum atom is at most $`R^{-k}`$ when $`k\le n`$. That order at $`R=\Theta(m)`$ forces $`2^{\Omega(m\log m)}`$ rows. This is a cost of this sufficient condition. The simultaneous transfer avoids it.

## A longer request before conditioning

A separate test distinguishes the initial range requirement from cleaning at each vertex. Even for a general law, **one** request per row can be much longer than the spread order. The following uses the idea of reducing a set to a remainder inside a random union, as in [Rao, Coding for Sunflowers, `4](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/Rao_2020_sunflower.pdf#page=4). The short proof records the truncation parameters explicitly.

Let $`1\le k\le h`$. Suppose the original law is $R$-spread through order $k$ on eligible coordinates. Give each row a request on at most $h$ of these coordinates. If $`0\lt\epsilon\le1/2`$ and $`R\ge 12K\log_2((k+1)/\epsilon)`$, then some row realizes its entire requested cube on any table set of density greater than

```math
2\cdot 4^h\binom{h}{k}R^{-k}+\epsilon . \qquad (3)
```

As in the local range proof, it suffices to bound the chance that fair independent bits miss all the all-one demands. Write $S$ for the random set of requested cells. Draw an independent subset $W$ of the cell universe with probability $1/4$ per cell, then put $`Q=W\cup S`$. For each possible $Q$ select one supported demand $`T(Q)\subseteq Q`$ deterministically, using only $Q$. Its remainder $`T(Q)\setminus W`$ lies in $S$.

For fixed $S$ the mass of any $Q$ under this experiment is at most $`4^{|S|}\Pr[W=Q]`$ because it forces just the cells of $S$ into the first draw. A remainder of size at least $k$ implies $`|T(Q)\cap S|\ge k`$. Sum first over the original law of $S$ for each fixed $Q$, bounding that last event by $`\binom hk R^{-k}`$ by truncated spread. The joint probability of a large remainder is therefore at most $`4^h\binom hk R^{-k}`$.

Except for at most twice this probability over $W$, at least half the original weight has remainders of size below $k$. Condition on those rows at such a fixed $W$. Their remainders have spread $R/2$ through all orders since they are subsets of the original demands and are now short. The rational replication and private tags above give a distinct family with spread $R/4$. Apply Lemma 13 to an independent second draw with inclusion probability $1/3$ and error $`\epsilon`$. Hitting a remainder completes a demand. The union of the two independent draws includes each cell independently with probability one half. This proves (3).

For $`R=\Theta(m)`$, $`k\sim\alpha m/\log_2m`$, take $`h=\lfloor c_1m\rfloor`$ and $`\epsilon=2^{-c_2m}`$ for sufficiently small fixed positive constants. Since $`\binom hk\le2^h`$ and $`k\log_2 R\sim\alpha m`$, (3) is exponentially small in $m$. Thus a long request is possible on the original law. [The cluster test](result.md#where-conditioning-fails) loses even the singleton version after restricting to a side of density $`2^{-o(m)}`$. This additional observation is unnecessary for (1) or the finite transfer.
