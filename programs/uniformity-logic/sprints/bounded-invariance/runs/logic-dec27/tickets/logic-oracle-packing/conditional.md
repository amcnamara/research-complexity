# An affirmative answer for all radii would separate P from NP

**Conditional theorem.** Assume ordinary $P=NP$. Then there is a nonnegative polynomial-time unary radius $s$ satisfying the requested packing condition, and a recursive membership oracle $A$ with at most one word of each length, such that

* a deterministic inspector correct on every pair has a computable polynomial exponent on all empty sources and outside the window $`|t_M-n|\le s(n)`$,
* no correct deterministic inspector has a computable polynomial exponent on all pairs.

The assumption concerns computation **without** the constructed oracle. It is used only to put the radius construction in ordinary polynomial time. Thus a theorem deriving the all-pairs clock at every oracle from the exterior clock for every such polynomial-time radius would imply ordinary $`P\ne NP`$. This argument does not establish either ordinary class relation.

## Model

Use [the earlier conventions](https://github.com/amcnamara/research-complexity/blob/917c07679082c4263cfe77982e199af5b9dc20a6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-slack/slack.md#conventions). A source is a blank nondeterministic machine with explicit binary state lists, finitely many one-sided tapes and first acceptance time $`t_M`$, infinite if it never accepts. Reject malformed descriptions. All machines use the same membership interface. Writing one query bit takes at least one step. A separate reply step clears the query tape and resets its head. A deterministic inspector must answer $`t_M\le n`$ on $`(M,1^n)`$, including time zero, with all work charged. A computable polynomial clock means $`(n+2+|M|)^{f(M)}`$ for a total ordinary computable natural-valued $f$.

## Clusters and stored facts

For every sufficiently large integer $k$, write $`Y=2^k`$ and $`W=2^{\lfloor k/2\rfloor}`$. Partition the integer block $`[Y,2Y)`$ into $`Y/W`$ consecutive bins of width $W$. Choose one bin $`B_k`$ by the rule below. Never use the first or last bin. Set

```math
s(y)=0\quad(y\in B_k),\qquad s(y)=y\quad\text{elsewhere}.
```

Each large dyadic $m=Y$ gives $`W\ge m^{1/3}`$ disjoint point windows inside $`[m,m^2]`$. Before the first block use no selected bin. All logarithms are binary.

Enumerate binary strings in length-lexicographic order as $`M_0,M_1,\ldots`$. In each large block, for $`2^i\le k`$, store acceptance of $`M_i`$ through the lower endpoint $Y$ and through every $`z\in B_k`$. The addresses are strings of ones of lengths

```math
q(k,i,z)=4(2^{2k}+i\,2^k+(z-2^k))+1 .
```

Since $`i\lt 2^k`$, the leading bit of $`(q-1)/4`$ gives $2k$, and the offset gives $i,z$. Check the ranges and the selected bin on decoding. The lengths are strictly between $`4Y^2`$ and $`8Y^2`$ and have residue one modulo four.

A raw set $R$ uses words starting in zero at lengths divisible by four. Given the bins, complete $R$ to $`A_R`$ by adding precisely the indicated summary words with true stored facts, evaluated at $`A_R`$ itself. All questions through $z$ are shorter than the address. Induction on length gives a unique completion and preserves agreement through every length of raw agreement. Sparsity follows for any $R$ meeting the one-word condition.

**Independence of the current choice.** For fixed raw data, every computation through $`2Y-1`$ sees only summary addresses from **earlier** blocks. In particular the first time truncated above $`2Y-1`$ is determined before choosing $`B_k`$. This applies also to machines trying to compute the bin rule.

## Choose one bin without enumerating all long payloads

For each $k$, consider every tuple of the following form.

* $`16\le r\le k`$, $`m=2^r`$, a column $`0\le e\le r`$, and a machine index $`0\le i\le k`$.
* A finite earlier raw set $S$ with all lengths below $m$ and encoded in at most $`\lfloor\log k\rfloor`$ bits. Use a fixed canonical encoding, for example sorted words each preceded by its length in unary and a zero. The empty string encodes the empty set.

There are at most $`2k(k+1)^3`$ tuples. Their ranges are chosen for a later trial where $r$ can be taken as large as needed after fixing $S$.

Use a uniform binary string $u$ of length $`b_r=r-2+r^2`$. Its first $r-2$ bits specify $`0\le j\lt m/4`$, hence length $`l=m+4j`$. Its remaining $`r^2`$ bits form a payload $p$. Use a single raw marker

```math
x_u=0\,1^e0\,p\,0^{l-e-2-r^2}.
```

The exponent is nonnegative for $`r\ge16`$, $`e\le r`$. For fixed $r,e$ all markers are distinct. For a bin $B$ in the current block let the bad event for a tuple be

```math
E_B=\{u:t_{M_i}^{A_{S\cup\{x_u\}}}\in B\}.
```

Only the truncated time is needed. The events for distinct bins at a fixed tuple are disjoint. The machine can be nondeterministic and can use negative oracle replies.

### The selection test

Put $`q_0=k^7`$. Exclude $B$ for a tuple if there exist $`q_0`$ binary translations of $`E_B`$ whose union is the entire $`b_r`$-dimensional cube. Addition is coordinatewise modulo two. Repetitions are allowed.

1. If the test excludes $B$, then $`E_B`$ has relative size at least $`1/q_0`$ by counting. Thus each tuple excludes at most $`q_0`$ bins.
2. If the relative size is at least $`k^{-4}`$, independent uniform translations leave an expected number of uncovered points at most
```math
2^{b_r}(1-k^{-4})^{k^7}\le 2^{k^2+k}\exp(-k^3)\lt1 .
```
   A cover exists. Consequently a surviving bin has bad fraction strictly below $`k^{-4}`$ for **every** tuple.

Choose the first interior bin surviving all tests. There are enough bins since $`2^{\lceil k/2\rceil}\gt 2+2k(k+1)^3 k^7`$ for all sufficiently large $k$. Use any fixed start large enough for this inequality and the preceding bounds, for example 1024. Random translations prove existence only. Selection is deterministic. This adapts the translation-cover argument in [Lautemann's proof](https://doi.org/10.1016/0020-0190(83)90044-3).

### Complexity of the ordinary radius

For a given tuple, earlier bins, $u$ and current candidate bin, the predicate $`u\in E_B`$ is decidable in deterministic polynomial time in $Y$ with an ordinary NP subroutine.

* Build the list of true summaries whose addresses have length at most $`2Y`$ in increasing order of address length. Use the previously supplied bins and the raw list $`S\cup\{x_u\}`$. The explicit table has polynomial total size, even storing the strings verbatim. There are at most $2Y$ lengths and at most one possible summary per length.
* Each entry asks bounded nondeterministic acceptance with a unary bound and an **explicit finite list** of available yes words. This is an ordinary NP test by guessing a branch and checking each charged transition and reply. All needed earlier summaries are already available. Evaluate membership in $`E_B`$ by two further such tests at the upper endpoint and just below the lower endpoint. Both use this same list.
* All these tests have one fixed polynomial input bound in $Y$, uniformly across machines and levels. Nested queries do not multiply simulation exponents because the answers are stored once in length order.

Under $P=NP$ this predicate is in ordinary polynomial time. The cover test asks for a polynomial-length list of shifts and then for every $u$ that some shifted copy hits. With the shifts given, noncoverage has a polynomial-time verifiable witness $u$. Applying $P=NP$ to noncoverage, complementing, and applying it again to the existential list gives an ordinary polynomial-time cover test. The earlier bin list is an explicit input to this fixed test. There are polynomially many tuples and bins. On unary input $y$ compute all bins up to its block successively, reusing earlier choices. Their total cost is polynomial in $y+1$. No unbounded stage of the oracle diagonal is run in computing $s$.

Even without the assumption, this uniform construction computes its radius in polynomial time with a fixed third-level polynomial hierarchy oracle. The event test belongs to $`\mathrm P^{\mathrm{NP}}`$, noncoverage with the shifts supplied belongs to $`\Sigma_2^{\mathrm P}`$, and existence of a cover belongs to $`\Sigma_3^{\mathrm P}`$. This distinction will matter for interpreting the obstruction.

## Exact inspection without computing the radius

Fix a valid code $`M_{i_0}`$ accepting immediately. For source $`M_i`$ handle $n=0$ directly, reject malformed inputs, and use finite search below the first block where both indices are eligible and storage has started. The entire initial cost has a computable bound depending only on the description, by maximizing over that finite prefix and all possible oracle replies.

For a later bound $`Y\le n\lt2Y`$ ask at the formula length $`q(k,i_0,n)`$, even without knowing whether $n$ is stored. A yes means the point is stored and a no means it is absent, by injectivity and immediate acceptance. On yes ask through $n$ on the actual source and return that answer. On no, $`s(n)=n`$. Ask at the next block's lower endpoint $2Y$. If no then return no. If yes, perform exact finite search through $n$. In that case $`0\le t_M\le 2Y\le2n`$, which places $n$ inside its window.

Thus all pairs are answered correctly. On the exterior, including empty sources, the charged cost is at most computable setup plus a fixed polynomial in $n+2$, since each address has length $`O((n+1)^2)`$. This fits a computable exponent. This argument works even for the higher-complexity radius before invoking the ordinary collapse. The marker-hiding proof below allows all information in the dummy row.

## Hide the first time from all adaptive inspectors

The rest of the construction is effective without any collapse assumption. Enumerate all pairs $`(I_e,f_e)`$ of partial deterministic oracle programs and ordinary partial computable functions from descriptions to natural numbers, repeating each pair at infinitely many indices. Use distinct explicit blank sources $`C_e`$ that write $`0\,1^e0`$, guess a nonempty binary payload, deciding at each bit whether to finish, and accept exactly on a positive membership reply. They take one step per bit and one for the reply. A single marker of length $l$ in the column gives first time $l+1$. No other column or summary can witness acceptance.

At stage $`v=1,2,\ldots`$ process in increasing order every unprocessed $`e\le v`$ with $`f_e(C_e)`$ returned in at most $v$ ordinary simulation steps. Give each such index one trial. Put $`D_0=1+f_e(C_e)`$, and let $S$ be all retained raw words so far. For a trial take $r$ sufficiently large, and write

```math
m=2^r,\qquad T=m^{2D_0}=2^K,\qquad K=2D_0r,\qquad
D=(2K+3)^{1+\lfloor\log_2 K\rfloor}.
```

Require $r$ at least the bin start and $e$, the size of the encoding of $S$ at most $`\lfloor\log_2 r\rfloor`$, and $`m\gt\max\{v,T_{\rm old},|C_e|+4\}`$, with $`T_{\rm old}`$ the last cap or zero. Additionally require

```math
mDT\lt 2^{r^2}/4,\qquad D^{e+2}\le m,\qquad w=\lfloor m/(32D)\rfloor\ge e+D_0 .
```

Take the first such $r$. At fixed $`e,D_0,S`$, $`\log_2 D=O((\log r)^2)`$ and $`\log_2(mDT)=O(r+(\log r)^2)`$. Every requirement eventually holds, including the small-prefix condition regardless of the cost of earlier stages.

### Simultaneous avoidance

Consider the possible single-marker completions $`A_{S\cup\{x_u\}}`$ at this trial. Call $u$ good if no source with $`2^i\le k`$ has its first time in $`B_k`$ for any $`r\le k\le K`$. For each such $k$ the tuple range used in choosing its bin includes our $r,e,S$ and all these $i$. In particular the **same** domain of strings of length $`b_r`$ is used at every one of these levels. The fraction that are not good is bounded by

```math
\sum_{k=r}^K(k+1)k^{-4}\lt1/4.
```

This union bound needs no independence between the sources or the levels.

For a good marker, within any one of these bins every stored bit for a given eligible source is identical. There is no first acceptance inside the bin. Contract each bin to one position, keeping each block's lower endpoint too. All rows in this horizon order are monotone since they refer to one completion. All earlier levels have horizons below $m$ and hence are fixed even when their addresses are long. Later levels than $K$ cannot be reached in $T$ steps because all writes are charged. Thus there are at most $`1+\lfloor\log_2 K\rfloor`$ variable rows with at most $`2(K+1)`$ positions each. The first true position or its absence determines a row. The number of possible visible tables is at most $D$.

### Reserve paths and fix one outcome

For each possible monotone table and all integer $`m\le n\lt2m`$, simulate $`I_e(C_e,1^n)`$ through $T$ steps. Use the fixed earlier summaries, expand the table on the other stored slots, use $S$ on raw words, and answer no elsewhere. Include inconsistent table guesses. Collect the directly queried words, at most $mDT$.

The excluded words kill at most $mDT$ candidate strings by injectivity of $`u\mapsto x_u`$. The domain has $`(m/4)2^{r^2}`$ strings. More than half of the domain is therefore both good and unqueried. Since each length has $`2^{r^2}`$ payloads, at least $m/8$ different lengths remain. Choose one such string per remaining length by finite computation of the actual completions. At least $`m/(8D)\ge4w`$ distinct lengths share one table.

For any bound in the trial block, the capped computation for each of these lengths equals the simulation with this table. Induct on the deterministic steps. All summary answers on its path agree by construction, and that path avoided the single changed raw word. This includes queries on descriptions carrying part of a bound, repeated probes, adaptive branching on negative replies, and any number of invocations of an implemented inspector within the budget.

Choose $2w+1$ such lengths in increasing order, giving first times $`t_0,\ldots,t_{2w}`$. For every $`t_0\le n\lt t_{2w}`$ the extreme completions require opposite verdicts. If any common transcript there terminates by $T$, keep an extreme making it wrong, treating malformed output as wrong. Otherwise keep the middle completion. The times differ by at least four, so its entire integer interval $`[t_w-w,t_w+w]`$ has timeouts. Use the first choices in all finite enumerations. Retain just that one raw marker and freeze through $T$.

### Final oracle

Every stage ends. Ordinary simulations of proposed exponents are step bounded even when they try to predict the oracle. For a question of length $q$, compute the first $q$ stages and evaluate membership in the resulting completion. All future raw lengths exceed $q$. The bins are fixed independently of these stages, and length recursion preserves the answer. This gives a recursive oracle, with at most one word per length.

For every correct inspector and every total computable exponent all occurrences of their pair receive trials. Any permanent wrong answer would contradict correctness, leaving the middle case. Throughout the forced interval the time is greater than

```math
T=m^{2D_0}\gt(n+2+|C_e|)^{f_e(C_e)} ,
```

since the base on the right is at most $`m^2`$. This covers both $`t_w-1`$ and $`t_w`$ with one retained completion. In fact $`w=t_w^{1-o(1)}`$ along the repetitions by $`D^{e+2}\le m`$. The clocks fail across different sources. This completes the conditional theorem.
