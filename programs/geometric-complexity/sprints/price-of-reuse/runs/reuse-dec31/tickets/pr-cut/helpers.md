# Two later payload steps suffice at each stage

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author result.** For **any** source quota $L$, a small cut confines large families of switches to a set of physical rows of size at most the cut value divided by the recipient cap $B$. The price is at most $`2t(B+1)`$ additional source exceptions, small compared with $`I=tm`$ when $`B=o(m)`$. The confinement holds for the full raw diagonal payments on the selected families, before splitting. There is no bound here on sharing *inside* this set.

## Statement and cost

Use the model, path, nested multipliers and lists of [the first calculation, Sections 1–4](cut.md) at `844ebd73eb356ae8a7cbff358c1feb0fdb336bdf`. In particular $`T=2^{d/512}`$, $`r_0=\lfloor d/512\rfloor`$, $`k=\lceil T\rceil`$, and $`N_i=\{\ell:W_{i\ell}\ge T\}`$ uses the best individual disjoint sum of payments clipped at the actual demand. The graph is fixed before selection. Its large edges admit simultaneous realization up to the loss in (4) there. Take a minimizing cut with source subset $X$, recipient set $`H=\{\ell:d_X(\ell)\ge B\}`$, and value

```math
 \Phi=L(I-|X|)+B|H|+E,\qquad E=\sum_{i\in X}|N_i\setminus H|.
```

The estimate (11) there loses up to $`E/(r_0+1)`$ sources in addition to two per stage. As pointed out in the supervisor comparison, when $`L=\Theta(d^2)`$ this need not be small even for $`\Phi=o(IL)`$. Instead enlarge $H$. For each real $`w\ge0`$, there exists $`H'\supseteq H`$ with

```math
 |H'|\le |H|+2tw,\qquad
 \#\{\text{covered sources}\}\ge
 |X|-|\{i\in X:|N_i\setminus H|\gt w\}|-2t .                        \qquad (12)
```

For a covered source $i$ there is **one** later source $j$ in its stage with $`N_j\subseteq H'`$. For every $`U\subseteq[a]`$ of size at most $`r_0`$, $i$ has disjoint bundles with total demand greater than $`T^2`$. A bundle offers $k$ distinct earlier masks hitting a single retained end, with that same leaf and column, in the order of $i$. Only one switch may be taken and the entire interval hull is reserved. All their raw payment vectors vanish off $`N_j\setminus U`$. The bundle choices may depend on $U$.

Taking $`w=E/(2tB)`$, including $`w=0`$ if $`E=0`$, gives

```math
 B|H'|\le B|H|+E=\Phi-L(I-|X|),\qquad
 \#\{\text{covered sources}\}\ge |X|-2t(B+1).                       \qquad (13)
```

Thus for $`\Phi=o(IL)`$ and $`B=o(m)`$, the conclusion covers $`(1-o(1))I`$ sources. This includes the sprint range $`B=o(n/\log^3 n)`$. If $B$ is larger, use the actual loss in (12), for example $`w=E/(\epsilon I)`$ for $`\epsilon\gt0`$ loses at most $`\epsilon I+2t`$ from $X$ at extra cost $`2tE/(\epsilon I)`$ in the number of recipients. The stronger possible range from quadratic quotas extends past $m$. Equation (13) alone gives no useful fraction there.

## Why two suffice

In each stage write $`i\to j`$ if $i$ is earlier in **payload time** than $j$ and satisfies the stated bundle conclusion with $`N_j`$, for every $U$. No restriction on the size of either neighborhood is made. Every three sources in the stage contain an arrow.

Indeed assume a triple without arrows. For each ordered pair in increasing time fix a failing set $`U_{ij}`$ and put $`Z_{ij}(v)`$ equal to the best total of the indicated bundles on the prefix through $v$ of source $i$. It is at most $`T^2`$. Start with the common marked cells of this triple, of disjoint mass at least $`1/T`$. Use all three mask orders from the first calculation. For each order $j$ use its prefix maximum sum $`D_j`$ for recipients outside $`N_j`$, at most $`aT`$. Color masks by

* $`\lfloor4bD_j\rfloor`$ for each of the three sources,
* $`\lfloor4bZ_{ij}\rfloor`$ and the support of the earlier source's paying-price negative multiplier on $`U_{ij}`$ for each of the three pairs.

There are at most $`(1+4baT)^3(1+4bT^2)^3 2^{3r_0}\le\mathrm{poly}(n)2^{12d/512}`$ colors. Within a color a hit preceding an end in both orders $i,j$ has later-substep payments below $`1/(4b)`$ outside $`N_j`$. By the amplification (7) at the same mask and column, the earlier substep has exact zeros there. The earlier support color gives zeros on $`U_{ij}`$ by optimality at the end. Hence $k$ such earlier masks at one end would increase $`Z_{ij}`$ by at least $`1/(2b)`$ from the earliest of those starts in order $i$. This violates the bin. A mark therefore has fewer than $`3k`$ hitting predecessors agreeing in two orders. The three-order bound (6) gives mass at most $`\mathrm{poly}(n)2^{(13/512-1/24)d}\lt1/T`$ over all colors, a contradiction.

Retain the sources of $X$ with $`|N_i\setminus H|\le w`$. In a nonempty stage let $j$ be their latest source. It covers all predecessors pointing to it. Among the remaining predecessors, **every** earlier one points to every later one. Otherwise that pair together with $j$ has no arrow. Their latest source, if any, covers all the others. Include the neighborhoods of the at most two chosen sources per stage in $`H'`$ and omit those sources from the guarantee. This proves (12). The choice for (13) spends at most $E$ in recipient capacity and discards at most $`2tB`$ high-excess sources.

## What survives scaled padding

Use [DESIGN's averaged columns and readout](../pr-design/pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814` as an author input. The [independent review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` covers only the historical register statements. In particular it makes no claim about (12) or the readout.

For an original exact pair $`R=Q+C_n`$ take $`\lambda=n^9`$, $`Q^*=Q+\lambda R`$ and $`R^*=(1+\lambda)R`$. A product and an output scaling cost $`a+2b\le2n^3`$. Any redesigned pair of that width may instead be used. Apply the preceding argument to the actual widths $`a_*,b_*`$. Only polynomial bounds on widths were used. Fix the averages on matched words of weight at most two in data, all other free bits zero, before choosing the price scales. The successive faces are unchanged by further amplifying the earlier prices. Specifically the average is over preimages above $`(1+\lambda)q_V^0+\lambda c_V(X)`$ with $`|X|\le2`$ and matched registers at the same leaf $V$. A zero of a negative term at the average forces a zero on every component. The original loss $`(1+\lambda)d^Q_{w_e}(q_V^0)`$ is still in the table.

Here is one consequence **within a covered source**. Take $`U=\varnothing`$. Each bundle has at least $`2^{d/512}`$ distinct start masks. They shatter at least $`p=\lfloor d/65536\rfloor`$ coordinates for large $d$, since $`\sum_{l\lt p}\binom dl\le (ed/p)^p\lt 2^{d/512}`$ by the subset bound used by DESIGN. Take $`s'=\binom p2`$ starts on distinct pair flips relative to the common end on those coordinates. The readout applies verbatim to this smaller set. Indeed each second difference cancels the old constant and gives the diagonal with absolute values at least $`\lambda`$. The map entries have absolute value at most $`N_0=1+d+\binom d2`$, so erasing any entries smaller than one perturbs the square image in row sum by at most $`s'a_*N_0\lt\lambda`$. This proves rank $`s'`$ on the alternatives even after that erasure.

Every offered column is exactly supported in $`N_j\subseteq H'`$. Moreover at most $`2a_* b_* T`$ of the disjoint bundles can have **any** raw entry at least one outside $`N_i`$. For each such position choose one offending alternative per bundle. Its clipped payment is at least $`1/(2b_*)`$ and its individual disjoint sum is below $T$. Sum over positions. This last removal is the supervisor's truncation observation. There remain more than $`T^2-2a_*b_*T`$ bundles because demand per bundle is at most one. In each, zeroing all entries below one gives rank $`s'`$ supported on $`N_i\cap N_j`$. Thus each arrow forces a quadratic intersection. The original raw vectors on these bundles still have exact zeros off $`H'`$. We do not infer exact zeros off the intersection.

If desired, choose independent alternatives from the first $`s'`$ remaining bundles greedily. In each subsequent batch of $`s'`$ bundles one can choose a distinct recipient per bundle inside the intersection and pay the entire corresponding demand on it. Each bundle offers at least $`s'`$ such rows by truncated rank. The argument of DESIGN then gives exponentially large amounts at $`s'`$ recipients for this source. All choices coexist across sources at the same prices and fixed lifts. This statement charges neither the ranks nor the intersection sizes additively. If every source uses the same set, they can all be large on that set without forcing one extra physical row. The [decision](../../../../SPRINT.md) stays open.

**Verification.** [Helpers.lean](Helpers.lean) proves the ordered triple covering step over arbitrary finite subsets of natural numbers and the budget inequality. At Lean 4.19.0 with trust zero, both declarations report only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](helpers.py) checks 5,789 six-vertex relations satisfying the triple condition and 12,288 budget cases. The rest is a hand proof. The primary comparisons, search coverage and interval allocation are in [the first calculation](cut.md). No independent review or priority determination.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/helpers.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Helpers.lean")
node graph/github_math.cjs "$d/helpers.md"
```
