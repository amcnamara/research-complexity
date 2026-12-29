# What a positive step leaves on the same owners

**PREFIX · circuit · candidate.** A direct move onto either type of positive from [the stable labels](../l3-selected-runs/ties.md) at `a54615ddcad9b046c791bd4360e601ddef82b4e4` cannot retain their hard comparison. Moving to an intermediate positive **above many of the old rows** can. One distribution measures survival simultaneously under all later restrictions. This gives a sufficient condition for many drops, and a necessary obstruction if the NOT budget is small.

## Fixed setting

Use [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the Lift2 ordered split graph, constants, split trees, request order, matching and singleton charge on the first core vertex. On $P=16v$ tuple ports accept every superset of a coherent global binary edge-address row. Reject every subset of the enabled tuples of common two-entry edge tables satisfying the local parity requirements. Other outputs are free. Count physical binary AND, OR and unary NOT gates once, including complements and shared computations. Inputs, constants, wires, fan-out and depth are free. Fix an exact nonuniform separator of size $`s\le P^8`$, one topological order of its $k$ NOTs, and read their actual **inputs** as the integer $p$ in that order, high bit first. Set $`K=2^k`$, $`\ell=\log_2 P`$. By the first disagreement with earlier NOT outputs fixed, $p$ is nondecreasing on the whole cube. We work with $`K\le 2P`$.

Use one installed piece $U$ on $T$ owners, $`C\ell\le T\le c_0 P`$, for sufficiently large fixed $C$ and sufficiently small fixed $`c_0\gt0`$. It uses $`16|U|=\Theta(T)`$ ports. Use the [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree inputs](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) at the brief's pin. We give the needed scale explicitly.

Take [the raw piece and constants](../l3-selected-runs/filters.md#hard-columns-with-many-different-repairs) at `f2449d46778af62890a731e346e8b93980333b17`. With the inclusive middle boundary at least $`\lambda T`$ on the socket graph, put

```math
 \gamma=\lambda/(8\cdot768),\quad H=2^{\gamma T},\quad
 a=\lfloor\gamma T/4\rfloor,\quad B=2^{2a}.
```

Increase $C$ so $`a\ge10\ell`$. The raw monotone separation cost exceeds $`H^4`$ by $`768\lceil\log_2(4H^4+2)\rceil\lt\lambda T`$. Local positive rows contain exactly one tuple per vertex, from a coherent assignment zero off internal edges. Full local negative columns use slopes on internal edges and a singleton right side at the marked vertex. Setting other slopes to zero and offsets to a path from the physical charge to the mark gives unrestricted exterior coverage. This covers **all** later subsets. A local positive extends whenever the exterior contains the all-zero tuple at every exterior vertex.

Start with hard classes $R,D$ on these local ports with no monotone binary separator of size at most $`H\ge2^{4a}`$. For a fixed initial exterior the rows in $R$ have label $g$ and the columns in $D$ label $`t\gt g`$. Every word on both sides misses a common set of repair ports $S$. Adding any one of them to any column in $D$ makes it positive. The [stable-label theorem](../l3-selected-runs/ties.md) supplies such classes at its nonexceptional positions. Its stability on exterior pins is optional here. For **any** one fixed compatible exterior one may instead use its class argument without the vote. Test small marked components as in the raw proof, then classify each remaining column using the first $`a_0=\lfloor\xi T\rfloor`$ individual repairs, its label and the first repaired label. No stability is required. For sufficiently small fixed $`\xi\gt0`$ there are at most $`HK^2`$ classes since $`\binom{16|U|}{a_0}\le H`$. For each positive label discard rows using a selected repair, handled by an OR. Ordered pairs with positive label at least the negative label have the guard below. If all remaining pairs cost at most $H$, AND their tests over negative classes per positive label and OR over the positive labels. Including the small-component test the cost is at most $`HK^3(H+16|U|+3)+K+H+1\lt H^4`$. This justifies starting also on the reviewed width-seven circuit, where $`K=\Theta(P)`$ and the low-NOT hypothesis is unavailable.

## The first failed move

A positive consisting of one tuple per vertex of $U$ fixes its entire local row on every further positive subset. Testing that row by an AND separates those local positives from any local negative at the same compatible exterior. Changing the exterior can introduce a problem elsewhere. It cannot restore a second local row below the first one.

For $`y\in D`$ and $`q\in S`$, any positive below $`y\cup\{q\}`$ on the local ports must have $q$. Otherwise it is below a column covering even unrestricted exterior ports. Hence **none** of $R$ survives. Every old negative still misses $q$ after clipping, so testing that one port separates the remaining positives from them. Also $`p(y)\le p(y\cup\{q\})`$ at a common exterior. That negative cannot itself pay for a strict move to its repair. No negative can physically contain a retained positive, by disjointness of the closures. A larger **integer label** on an incomparable negative is the relevant alternative.

This test has a precise limit. When the column has a nonzero slope at the repaired vertex, a different raw column there with a nonempty row cannot fit below the repaired word and contain $q$. A full row has sixteen entries. A hyperplane of eight entries differing from the old hyperplane intersects it in at most four, and adding one point gives at most five. The same argument excludes any new covered row retaining at least six entries there and containing $q$. The full negative closure allows smaller rows, so this does **not** exclude a new hard comparison. Any positive top with one tuple added to the original column remains above that column. This does not mean the clipped old class is hard.

## One law for every future top

There is a probability law $`\mu`$ on $R$ for which **every** monotone test of size at most $B$ rejecting all of $D$ accepts mass at most $`2^{-a}`$. Otherwise on any nonempty remaining set of rows such a test accepts more than that fraction under the uniform law. Remove the accepted rows successively and OR the chosen tests. Starting with at most $`2^P`$ rows, after $`(P+1)2^a`$ choices fewer than one remain. The price is at most $`(P+1)2^a(B+1)\lt H`$. This contradicts hardness. In particular the law can be uniform on a subset. Fix it once.

For a physical top $z$ with compatible exterior let $E$ be its current exterior and set

```math
 R(z)=\{x\in R:x\subseteq z|_U\},\quad
 D(z)=\{y\cap(z|_U):y\in D\},\quad
 M(z)=\mu(R(z)).
```

Use the same exterior $E$ on both signs at this step. If $`M(z)\gt2^{-a}`$ the residual comparison needs more than $B$ gates. Any cheaper monotone separator could first clamp the missing ports to zero for free. That rejects every original column and accepts all the surviving rows. The conclusion holds for **every** top at once. It does not require independence of the choices or a new hardness hypothesis on an induced subgraph.

At any such top a hard inverted pair still exists for the **actual** $p$. Partition both sides by the label after installing $E$. If the positive label is at least the negative label, cut the NOT outputs to the complements of the guessed negative word. Sweep the producers backwards from the cut output, AND for guessed one and OR for guessed zero. Earlier differences decide and equality passes the true output. This [monotone comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) costs at most $(s-k)+k=s$. If every remaining pair had cost at most $`2^a`$, combining all pairs as above would cost at most $`K^2(2^a+1)+K\lt B`$. Thus one inverted pair needs more than $`2^a`$ gates. In particular at the original fixed exterior the surviving rows keep $g$ and some new negative class has label strictly **above** $g$. Its label can be below $t$. When the exterior changes, both labels may have to be selected again.

## From conditional mass to one sequence

Choose a physical positive top $`z_0`$ with all local ports enabled and the fixed initial exterior, so $`M(z_0)=1`$. Require every later top to be a physical subset of the preceding one with compatible exterior. At any top define $u(z)$ as the maximum label of a host negative below $z$. One can instead maximize only over $D(z)$ with the current exterior. For the stronger demand of keeping this original source of negatives, use the latter convention throughout. The preceding hard pair guarantees a positive of lower label than either maximum. It need not guarantee much surviving mass at that positive.

For an integer $`b\ge1`$ consider the following test. Whenever a reached top has $`M(z)\ge2^{-a/2}`$, some subset $z'$ with compatible exterior satisfies

```math
 p(z')\lt u(z),\qquad M(z')\ge2^{-b}M(z). \qquad (1)
```

For $`m=\lfloor a/(2b)\rfloor`$ iterations this gives one sequence with

```math
 M(z_i)\ge2^{-bi},\qquad
 p(z_i)\gt p(z_{i+1}),\qquad K\ge m+1. \qquad (2)
```

Indeed choose a single attaining subset, which is positive since it contains a row. Its label is below a negative label at most $`p(z_i)`$. Restart with the **actual subset**, clipping the negatives there. Multiplication gives the mass bound by induction and every residual has cost greater than $B$. The count uses the empty prefix with $`W=\alpha=1`$. This is a nested restriction argument. It neither assumes independent copies nor prices a repeated use of the same circuit as another circuit. We evaluate the negative witness at the old top. Every disabled port stays disabled along the positive trajectory.

One checkable sufficient input for (1) is a law on eligible lower tops containing each surviving row with probability at least $`2^{-b}`$. Averaging the indicators against the current conditional $`\mu`$ gives one attaining subset. It is enough to have this mean guarantee directly. The laws may vary after each choice. Equivalently the minimum price in bits for a step is the negative binary logarithm of the largest retained mass fraction at a qualifying positive. These prices add on a single path. No averages from unrelated paths are concatenated.

At $`T=\Theta(P)`$ any $`b=o(\ell)`$ would beat the one-step-per-logarithmic-piece count. In particular a bounded $b$ would exclude $K=o(P)$. Conversely, whenever $`K\le a/2`$, taking $`b=\lfloor a/(2K)\rfloor`$ forces a reachable top after fewer than $K$ successful steps where **every** qualifying subset retains less than $`2^{-b}`$ of its conditional mass. Its current comparison is still exponentially hard. If the sole demand is strict positive descent, substitute $p(z)$ for $u(z)$ throughout. At the resulting obstruction every compatible subset retaining at least this fraction has the **same** transcript as its top. This last statement need not hold when using the smaller negative maximum.

The obstruction is a necessary consequence of a small budget. The missing step is a bound on the loss in (1) valid on all circuits with a growing saving. The hard laws and all choices here are for proof only. They add no outputs or gates to the separator.
