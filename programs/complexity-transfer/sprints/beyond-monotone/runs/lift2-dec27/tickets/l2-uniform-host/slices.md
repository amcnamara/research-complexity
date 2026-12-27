# What the earlier simultaneous slices alone buy

The [December 25 construction](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/slices.md#simultaneously-available-expanders) suffices for the first target without the later exact-order packing. Use its zig-zag graph **before** its powering, cloning or matching reduction. The only inputs from that construction are the labelled spectral estimate and the available slice sizes. Use the same [external lifting statements, degree split, tuple conversion and extraction](proof.md) as for the full result.

## Check the actual edges

Fix $`r\ge1`$ and write $`\eta=2^{-r}`$. At level $p$ the graph has $`4^p`$ points, already counting all move labels. The [digit choice](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/slices.md#choosing-the-coordinates) gives $`W(p)=\Theta_r(p^{1-\eta})`$. For every integer $`0\le f\lt W(p)`$ there is a partition into $`4^f`$ slices of size $`4^{p-f}`$ by freezing at most $r$ coordinates. The slice walk is symmetric with 64 labelled moves. Its nonconstant spectral radius is bounded by $`1-\gamma`$, where $`\gamma=2^{-r}/(48\cdot576)`$ from the two gap estimates there.

Take the [two ambient middle options](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/slices.md#one-ambient-edge-list) for **one** step. Each of the eight first and eight last label moves is a permutation. In the middle allow either the full simultaneous move with inverse label or the identity on the data with inverse label. Take the simple undirected union of the resulting 128 permutations, dropping loops. Degree is at most 256 for all $`p,r`$. Every labelled transition of the selected slice has its endpoints in this list because its permission flag picks precisely one of those two options at the intermediate label. The choice can vary from point to point.

For a subset of size $s$ at most half a slice of size $t$, let $P$ be its normalized slice walk and $z$ the subset indicator. The outgoing labelled count is

```math
64\langle z,(I-P)z\rangle\ \ge\ 64\gamma s(1-s/t)\ \ge\ 32\gamma s.
```

Here subtract the constant part of $z$ and use the spectral bound on the remainder. A simple crossing edge accounts for at most 64 of these directed moves from the inside. Thus the ambient **induced** graph on this slice has edge expansion at least $`\gamma/2`$. All choices of $f$ use the same physical graph. In particular a separate degree payment per frozen subset would overcount the edges.

## Fit every budget before choosing it

Use the [stock count](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/budgets.md#stock-of-copies). Fix $`R=2^r`$ and a sufficiently large $`p_0\ge4r\,2^R`$ so $`W(p)\ge(p/p_0)^{1-\eta}`$ and $`W(p)\le p`$ for $`p\ge p_0`$. Enlarge $`p_0`$ so that (4) of [the proof](proof.md) gives a positive linear bound at $`t\ge4^{p_0}`$ for expansion $`\gamma/2`$. Starting from $`p=M`$, while $`p\ge p_0`$ include $`4^{M-p}`$ disjoint copies at level $p$, then decrease $p$ by $`W(p)`$. A step costs $`4^M`$ points and decreases $`p^\eta`$ by at least $`\eta p^{\eta-1}W(p)\ge1/(R p_0)`$. Hence at most $`A_M=R p_0\lceil M^\eta\rceil`$ steps pay for every integer exponent $`p_0\le h\le M`$. For each such $h$ one step gives $`4^{M-h}`$ disjoint expanding sets of order $`4^h`$.

Use the vertex budget $`n=\lfloor v/(10A)\rfloor`$ of [the completion](proof.md#complete-to-the-prescribed-order-and-fix-the-charge) with $`\Delta=256`$. Choose $M$ maximal with $`A_M4^M\le n`$, and pad the skeleton to $n$ with isolated vertices. Then $`n\lt4A_{M+1}4^M`$ and $`M\le\log_4 n`$, so $`4^M=\Omega_r(v/(\log_2 v)^\eta)`$. Apply the degree split and trees **once** to this skeleton, then use [the all-even-order cubic core](https://github.com/amcnamara/research-complexity/blob/56fc7972baa12e614ca1c629bef1fa59db01b72d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/regular.md) for completion. This proof allows a disconnected skeleton. The core supplies expansion and carries the one fixed charge.

For $`Q=2^k`$ with $`4^M/Q\ge4^{p_0}`$ take $`h=\lfloor\log_4(4^M/Q)\rfloor`$. This gives at least $Q$ pieces of order at least $`4^M/(4Q)`$, including the top scale $`h=M`$ for zero NOTs. Below that threshold port sensitivity suffices. Thus on this one family, simultaneously in $k$,

```math
\log_2(2C_k+1)=\Omega_r\left(\log_2 v+\frac{v}{2^k(\log_2 v)^\eta}\right).
```

Choosing $`2^{-r}\le\epsilon`$ proves the first target for each fixed $`\epsilon\gt0`$. The volume loss occurs when concatenating the separate groups of levels. The constants also deteriorate as $r$ increases. This argument cannot set $`\eta=0`$ by letting $r$ grow. The [full proof](proof.md) instead uses an earlier graph theorem with constant fractional coverage for every required scale on the same $n$ vertices. Neither argument transfers a lower bound for matching.
