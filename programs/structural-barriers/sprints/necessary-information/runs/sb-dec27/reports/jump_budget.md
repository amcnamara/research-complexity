# What an intermediate number of extra layers buys

**Alignment result for [redesign](../../../../../OBLIGATIONS.md) · supervisor candidate.** Write $`h=2^n`$, $L=h+2n$, $`K=\lceil n/\log_2 n\rceil`$ with $`n\ge2`$. Allow any integer $`0\le J\le L`$ extra layers. For the lookup problem below I get, uniformly in $J$,

```math
W_{\rm pub}(J)\asymp W_{\rm ex}(J)
\asymp\left(n+K\left(\frac{h}{1+J}\right)^{1/K}\right).
\qquad (1)
```

For instance, $`J=\lfloor\sqrt h\rfloor`$ gives order $`n^{3/2}/\log_2 n`$. Any polynomial in $n$ extra layers leaves the order of the width for consecutive layers unchanged. Width of order $n$ is possible precisely when $`h/(1+J)\le (C\log_2 n)^K`$ eventually for some constant $C$. Thus even a vanishing fraction of the original layer count can suffice.

**Contract.** Return $`[x=i]V_i`$ on all pairs of $n$-bit addresses and every binary table $V$ indexed from zero. At fixed public seed a gate in layers $`0,\ldots,L+J`$ reads a single wire and either answer selects a gate in a strictly later layer. Start at layer zero. Each path queries all $L$ wires once and terminates with an answer. It has at most $K$ maximal nonempty table runs in its actual sequence. The order may be adaptive. Width is maximum gate count per layer over all layers and seeds including terminals. Layer numbers, jumps and descriptions are free. Charge all state. Require success at least $2/3$ on each input fixed before the coins, or exact deterministic answers.

**Inputs to the argument.** I used the [consecutive construction and replay](https://github.com/amcnamara/research-complexity/blob/5d8ffd5c5d9bf46a05e954aa70973aba44ab285c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md), the [independent consecutive check](https://github.com/amcnamara/research-complexity/blob/5d8ffd5c5d9bf46a05e954aa70973aba44ab285c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-intervals/review.md), and the [sibling construction](https://github.com/amcnamara/research-complexity/blob/5d8ffd5c5d9bf46a05e954aa70973aba44ab285c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/upper.md). The $`\Omega(n)`$ term uses the separate [total gate estimate, (1)](https://github.com/amcnamara/research-complexity/blob/5d8ffd5c5d9bf46a05e954aa70973aba44ab285c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/proof.md) at `5d8ffd5c5d9bf46a05e954aa70973aba44ab285c`, an author proof awaiting independent review. The other lower bound and the construction below do not need that estimate.

## A count with one allowance per interval

Fix a table and seed. Keep both successors at address tests and just the actual successor at every table test. All remaining paths are feasible by filling in each fresh address bit as it is queried. At each reachable gate, setting all unread wires to zero gives the same continuation from any reaching history. It exhausts the complement of the read wires, so even the read set is determined. The logical rank $t$ is the number already read. A gate at rank $t$ must have physical layer between $t$ and $t+J$ because $L-t$ more edges are needed to reach a terminal.

Choose one incoming edge per reachable nonroot vertex to make a spanning tree. It keeps every vertex, might end a path early, and advances one logical rank per edge. Mark the address tests. At most $D=2n$ marks in at most $b=K+1$ blocks occur on any path. Every unmarked node has at most one child. In **every** interval of $u$ consecutive ranks the tree has at most

```math
wu+S\quad\text{vertices},\qquad w=W,\qquad S=WJ .
\qquad (2)
```

Here $W$ is the physical width. The interval fits in $u+J$ physical layers. A bound on a single rank would lose the factor $1+J$ at each recursive cut.

**Lemma.** In any such tree with (2), integer $`w\ge1`$, $`S\ge0`$ and mark bounds $D,b$, the number of marks is at most

```math
(D+2S)\left(\binom{w+b}{b}-1\right).
\qquad (3)
```

Induct on $b$. With zero blocks there is nothing to count. Otherwise follow the unique initial path to the first mark, if any, and root there. Charge the first $D$ ranks at most $wD+S$. Cut at depth $D$. Each cut subtree has at most $b-1$ blocks on a path. Indeed, any mark at or below the cut has an intervening unmarked ancestor after the first mark, since there can be at most $D$ marks. This also handles a cut inside a later block.

Sort the subtrees by decreasing final occupied rank. For the $j$-th subtree with $`j\le w`$, every preceding subtree occupies at least one vertex at every logical rank in its span. Subtract these disjoint vertices in each interval. This yields (2) with $w-j+1$ and the **same** $S$. For an interval that extends outside the subtree, first intersect with its span.

There may be more than $w$ subtrees. Take the union of **all** those past the first $w$. If nonempty, from the cut through the last rank of this union the first $w$ trees occupy at least $w$ vertices at every rank. Subtracting them in this single interval leaves at most $S$ vertices in the union. This is the only additional charge for all surplus trees together.

Thus with $C=D+2S$ the initial and surplus costs sum to at most $Cw$. The first $w$ subtrees cost at most the sum of the inductive bounds at widths one through $w$, padding missing trees by zero. Since $`\sum_{v=0}^w\binom{v+b-1}{b-1}=\binom{w+b}b`$, the result is (3).

## Recovering the table on average

Let $A$ be the smaller of (3) and $`D2^D`$, the binary branching bound from the same tree. Restore all edges. One report for the fixed table describes at most $A$ marked gates, an initial destination and, per gate, its address coordinate on the diagonal $x=i$ and two destinations. A destination follows forced table transitions to the next mark or to one of two answers. Number and pad to $A$ slots. This replays all diagonal answers with at most

```math
M=(A+2)\big(n(A+2)^2\big)^A
```

possible reports. The rank and skipped layer numbers need never be reported. The bound uses the unrestricted address domain to count the tests before restricting to the diagonal.

For completeness, take independent uniform table and common address. At a fixed seed any one candidate report has score $Z$ equal to the sum of agreements minus disagreements with the table over all addresses. Complete invalid reports arbitrarily. Then $`\mathbb E\exp(Z/3)\le\exp(h/18)`$ by independence and $`\cosh t\le\exp(t^2/2)`$. The exponential for the chosen report is bounded by the sum of those for all reports. Jensen and averaging over seeds give $`h/9\le\ln M+h/18`$ since expected score is at least $h/3$. Using $`A\le 2n\,2^{2n}`$ yields $`\ln M\le13nA`$. Thus

```math
h\le234n(2n+2WJ)\binom{W+b}b .\qquad (4)
```

For either minimum one may take $`W=O(n^2)`$ by the consecutive construction. Use $`\binom{W+b}b\le(\mathrm e(W+b)/b)^b`$. For an absolute constant $C'$,

```math
W+b\ge \frac b{\mathrm e}
\left(\frac{h}{C'n^3(1+J)}\right)^{1/b}.
```

The $b$-th root of the polynomial loss tends to one. Replacing $1/b$ by $1/K$ in the exponent of $h/(1+J)$ also costs a factor tending to one, since $`n/K^2=o(1)`$. Finally the total gate estimate gives $`nh\le1716(2L+1)W`$ for $`n\ge32`$ by fixing a seed with average diagonal success at least $2/3$. Hence $`W=\Omega(n)`$ absorbs the subtracted $b=o(n)$. This proves the lower side of (1).

## Spend the extra layers once per path

Use $`\ell=\min(n,\lfloor\log_2\max(1,J)\rfloor)`$, $`B=2^\ell`$ and $`a=n-\ell`$. The table is partitioned into aligned blocks of size $B$. Reserve $s=B$ extra layers if $`\ell\gt0`$ and zero otherwise. In either case $`s\le J`$.

**Reach the chosen block.** If $`a\gt0`$, split the high $a$ bits into $`q=\min(a,K-1)`$ balanced consecutive groups. Use the [ordered digit scan](https://github.com/amcnamara/research-complexity/blob/5d8ffd5c5d9bf46a05e954aa70973aba44ab285c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md#exact-deterministic-scan), retaining the agreement flag. Read each group's paired address bits. For a digit of value $j$ ending after $d$ high bits have been read, discard exactly $`j2^{n-d}`$ successive table cells. This needs the digit and group, since the layer minus $2d$ gives the current table position and the parent block is aligned. At a boundary enter the next actual query immediately. These ranks use consecutive physical layers and width at most $`8q2^{\lceil a/q\rceil}`$. When $a=0$ omit this part.

**Finish locally.** For the chosen block numbered $z$ start at physical layer $`t_z=2a+zB`$. Read the remaining $`\ell`$ pairs retaining the low index and agreement. Read the target cell and save its bit conjoined with agreement. Starting with the singleton just read, read its aligned sibling, then the next larger sibling, always in increasing order within each sibling. After each sibling the parent is complete and one low bit of the block number can be dropped. There is one table run locally. With the incoming flag included, there are at most $`(2\ell+8)B`$ query gates. The address part uses at most $6(B-1)$, the target at most $2B$, and each of the $`\ell`$ sibling scales at most $2B$.

Pack each local logical rank separately at width $`2\ell+8`$. The sum of ceilings is at most the number $`2\ell+B`$ of query ranks plus the gate count divided by this width, so the local queries finish within $`2\ell+2B`$ layers. When $`\ell=0`$ just use one query layer. Direct the last edges to the common suffix at $`t_z+2\ell+B+s`$, carrying the answer. This is layer $`2n+(z+1)B+s`$. From here read the rest in increasing order, using the layer minus $2n+s$ as the next table index, and terminate at $L+s$. Zero waits and an empty suffix need no extra gates.

**Simultaneous cost.** Local query windows start $B$ layers apart and have length at most $3B$ because $`2\ell\le B`$. At most three such windows overlap. Give disjoint positions to those windows, the ordered prefix and the two suffix states. A path enters only its own local window, so the extra layers are charged once. Its number of table runs is at most $`q+1\le K`$, taking $q=0$ for the empty prefix. If $q=a$ the prefix costs $O(n)$. Otherwise its width is $`O(K(h/B)^{1/(K-1)})`$, which gives (1) since $`B=\Theta(1+J)`$ and $`n/(K(K-1))=o(1)`$. The local gates are counted separately for each block. After the merge the block number is unnecessary.

## Checks and limits

Run `python3 -B jump_budget.py` here. The [compiler and replay](jump_budget.py) checked 245 graphs including every integer budget for $`2\le n\le6`$. It propagates fresh wire sets and run maxima through both edges at every reachable query and verifies the physical layer cap. It replayed all 248,064 inputs counted with budgets at $n=2,3$ and 8,840 sampled paths for $`4\le n\le10`$. At $n=10$ widths for $J=0,32,1024$ were 62, 38 and 28. These are construction costs.

[Lean](JumpBudget.lean) checks the residual and surplus charges and the binomial recurrence given the interval and tree inequalities. All four declarations passed at trust zero on the project toolchain with the sibling Mathlib build. The tree argument, program interpretation, probability bound, construction and asymptotics are hand arguments. [Wegener, Chapter 6](https://epubs.siam.org/doi/10.1137/1.9780898719789.ch6) permits missing variables on a read-once path. Here every input wire must be read. No unrestricted lower bound follows. Priority and independent review remain open.
