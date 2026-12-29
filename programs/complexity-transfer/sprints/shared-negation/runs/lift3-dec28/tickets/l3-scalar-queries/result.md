# Sharing future coordinates in a positive span circuit

**WINDOW · circuit · candidate.** Let $A$ be any fixed binary matrix with $n$ ordinary columns and $O(n)$ rows, with a fixed target $v$. Fix one weight interval $`[a,a+g)`$ with $`0\le a\le n`$, $`16\le g\le\log_2 n`$ integral. For all sufficiently large $n$ a single deterministic nonuniform circuit on the positive mask inputs decides
```math
                  [v\in\mathrm{span}(A_X)]
                  \quad\text{for every }a\le|X|\lt a+g
```
in at most
```math
                  n^{7/2}2^{g+O(\sqrt{\log_2 n})}
```
binary AND and OR gates. This includes all amplification. Enabled nullity is unrestricted. The circuit receives no rank, valid-state flags, right side, basis or random bits at use time. Both signs are exact.

For $`P=16v`$ on the [fixed Lift2 family](receiver.md), with $v$ now the graph order, the candidate implies
```math
             K_a(P)\le\ell-L+O_a(1)
                 \quad\text{for every fixed }a\gt 7/2,
       \qquad \ell=\log_2 P,\quad L=\log_2\ell ,
```
where $a$ now denotes the cap exponent. This is one decision on both full closures, on **every** sufficiently large order. Equality up to constants uses the original induced packing, Index lifting at $`2^{32784}`$ and connected rational Tseitin degree premises. The construction of the upper bound uses none of them. The [previously reviewed image bound](https://github.com/amcnamara/research-complexity/blob/ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-images/review.md) covers fixed degrees above four. The direct receiver with a shorter constant fraction of logarithmic width attains this degree threshold even with the simplest argument below.

## Which saving needs which proof

Write $`u=\lceil\log_2(n+2)\rceil`$. The table shows total positive gate bounds. The first three rows suppress factors $`2^{O(u/\log_2 u)}`$. The last two suppress $`2^{O(\sqrt u)}`$.

| Construction | Gates | Additional ingredient |
|---|---|---|
| [Supervisor's projected read](lookup.md) at every step | $`n^{11/3}2^{3g}`$ or $`n^{11/3}2^{2g}`$ | Use the sender's label on the known pair, then direct or affine sums |
| [Decode ahead](ahead.md) with direct sums | $`n^{7/2}2^{3g}`$ | Prepare the next strip once every $s$ ordinary steps |
| [Decode ahead](ahead.md#gates-including-moving-groups) with affine sums | $`n^{7/2}2^{2g}`$ | Positive projected affine sums and protected routing |
| [Longer strips](direct.md) and all ordered changes of projection | $`n^{18/5}2^g`$ | Use the earlier projection changes with a larger batch |
| [Shared changes through a butterfly](network.md) | $`n^{7/2}2^g`$ | Separate channels, stable loss set and linear-length flag code |

The starting point is [the earlier shared-amplification candidate](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/result.md). In that scan a rank increment needs one new base coordinate. A sender at a different projection has many possible solutions. The [supervisor's key observation](https://github.com/amcnamara/research-complexity/blob/ec83b85930f318d6a4610f92a0b1508050b38a28/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-073753-one-reply.md) is that the receiving row supplies the sender's label on a **known member** of the requested fiber. Therefore the sender may sum flags on the label and the one requested symbol alone. At a wrong count the member need not be stored. Its mathematical existence and injectivity still exclude every wrong assertion. This eliminates a proposed necessity of transporting the full boundary through each addition. The [attribution notes](scope.md) distinguish this input from the subsequent work.

For the scalar bound with $`2^{2g}`$, even direct pairwise addition and routing in the long tables fit the final width estimate. Only the scalar sums need the affine speedup. The stronger one-factor prices do use protected routing.

The next step is to use both whole aligned groups meeting the next $s$ required coordinates. Store the decoded excess as ordinary linear data. After each actual permission remove the left edge on a rank increment and the right edge otherwise. The resulting interval depends only on rank and current time. It agrees across all histories entering a slot. This gives $`O(n/s)`$ preparation times, preserving the same prefix-by-prefix decisions, guards and error exponent.

The strongest version also avoids a separate projection change for every ordered pair of versions. Each [physical edge](bundles.md) carries many origins' symbols on common row data. The symbols never control other symbols' presence or the route. A replicated butterfly has few paths through any damaged vertex or edge. Since a lost receiver can become a bad sender later, the [closure proof](network.md#one-set-of-lost-versions-for-the-full-scan) bounds a **single set for the entire computation on that mask**. The [positive expander decoder](parity.md) keeps the number of versions linear in $s$ even allowing silence and contradiction. The failure probability for one common sequence remains at most $`2^{-s/2}`$. The communication cost amortized over ordered pairs, names and input positions is $`2^{g+O(\sqrt u)}`$, with no polynomial power of the boundary length. This is a statement about the scheduled family of queries. It does not put a sublinear upper bound on an isolated arbitrary dense query.

## Full implications and limits

* The [direct receiver](receiver.md#raw-port-decision-and-one-selector) uses $`D=1+\lfloor P/g\rfloor`$ leaves before padding to a power of two, and at most $`\lceil\log_2 D\rceil`$ actual NOTs. At $`g=\lfloor\ell\rfloor`$ it costs at most $`P^{9/2+o(1)}`$. At $`g=\lfloor\ell/32\rfloor`$, even direct pairwise sums cost $`P^{7/2+3/32+o(1)}=o(P^{29/8})`$.
* With $`M=16P`$ and $`h=g`$, [exactly the prescribed mask problem](receiver.md#the-specified-middle-mask-and-two-grids) costs at most $`P^{9/2+o(1)}=o(P^6g^2)`$ throughout. The prescribed two-grid conversion, including the selector and all repetitions, costs at most $`P^{13/2+o(1)}=o(P^8)`$. The second and third arguments in the table show what can already be done without the butterfly.
* At $`g=\lfloor\sqrt\ell\rfloor`$ the NOT count is $`\ell-L/2+O(1)`$. Every slower divergent width saves $`\log_2 g-O(1)`$. The powers are $`7/2+o(1)`$ directly and $`11/2+o(1)`$ via (2). [The fixed-cap calculation](receiver.md#fixed-caps) gives the endpoint by choosing a constant fraction of $\ell$ depending only on the degree. There is no subsequence loss, extra rank restriction or literal $`7/2`$ cap claimed.

[Verification](checks.md) includes 14 local Lean statements and four finite controls. The complete constructions and probabilities are hand proofs. Independent review and priority remain open. The first place to try to refute the stronger version is the reattachment of a reliable symbol after a false admission, followed by feedback into the next preparation. A joint completeness guard actually fails in the finite test. Failure of the sparse routing argument would leave the scalar and all-pairs alternatives separately checkable.

A distinct remaining question is whether the ordinary transitions need to touch both the raw moving strip and every stored coded group for every name. The present price contains $`n^4/s+n^3s`$ before width, minimized at the square-root scale. Reducing only the exchange at preparation times cannot lower this displayed bound below degree $`7/2`$. Beating it would require another change to the ordinary table work. This is an accounting limit of the current proof, with no lower bound on arbitrary circuits or complexity class conclusion.
