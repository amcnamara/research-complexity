# Counting the full decision with two renewal periods

**WINDOW · circuit · conditional implication.** Here $n$ counts the permission columns in a positive span test. The [local result](local.md) leaves two substantial premises. Neither the estimate on one fixed good input nor the knowledge that certain symbols exist gives the needed family of circuits.

## What would complete a positive supplier

For each fixed matrix, target and interval as in [the local data](record.md#data-and-premises), consider trials fixed before the permissions. Give each trial its own common global sequence. Let $`V=S n^{o(1)}`$ be the total number of fine versions across its centers, with $`\Theta(s)`$ per center. Take $`s=n^{1/3+o(1)}`$, $`S=n^{2/3+o(1)}`$ and $`s\mid S`$, using the basic periods or the [adjusted periods](keys.md#storage-and-scale) for the optional array of keys. In both cases $`S/s+n/S=O(s)`$.

1. **Populations.** For each promised mask require success except with probability at most $`2^{-B_*}`$, with $`B_*=S n^{-o(1)}`$. Success requires the common rank slack, a strict majority of centers each satisfying the center slack, and in each such center at most $s$ exceptional versions throughout the scan. All other versions there satisfy the list and label hypotheses at every needed prefix, including additional keys if used. Take the local code length above $`2s`$. Rank concentration for common equations, conditional center and fine tails, and survival of these populations under faults at **every** coarse reset all need justification. Multiplying marginal estimates on versions sharing a center would be unjustified.
2. **Coarse exchange.** On that same success event a fixed positive circuit supplies [the distributed output](reset.md#exact-output-requested-per-receiving-row) from the old banks at every coarse boundary. This includes the identity of the actual pair across representations, silence or safety off the true indices, and completeness at the true indices. Price all long requests, replies, changes of equations, error protection and physical sharing together at most $`nV Ss\,2^{\gamma g+o(\log n)}`$ per boundary for a fixed constant $\gamma$. This is the aggregate version of the proposed price per receiving name. Exceptional outputs may vary by boundary only if the same surviving populations still satisfy the induction. No good-set flags may be supplied.

A deterministic family with a majority of successful trials for every mask would work as well. Under the stated probability bound take the least odd $`F\ge 8n/B_*`$ independent trials, decreasing $`B_*`$ to at most $S$ if needed. At each fixed mask majority failure costs at most $`2^F 2^{-FB_*/2}\lt2^{-2n}`$ eventually. Union over all $`2^n`$ masks fixes the entire circuit once. Vote among versions within center, centers within trial, and then trials. The resulting circuit gives both signs with zero error. All memberships, thresholds and votes use positive gates.

Put $`\beta=\max(2,\gamma)`$ using affine projected local sums and direct routing. With completely direct local pairwise sums take $`\beta=\max(3,\gamma)`$. Besides the exchange, charge $n$ ordinary positions, at most $`\lceil n/s\rceil`$ local renewals, and at most $`\lceil n/S\rceil`$ coarse preparations, including old-table reads, optional [key preparation](keys.md), and recompression when used. For $`FV=n^{1+o(1)}`$ total positive size satisfies
```math
 \begin{aligned}
 C(n,g)&\le FnV\,2^{\beta g+o(\log n)}
       \left(ns+\lceil n/s\rceil s^2+\lceil n/S\rceil Ss\right)
       +O(n^2+FV^2+F^2)\\[0pt]
       &\le n^{10/3+o(1)}2^{\beta g}.
 \end{aligned}
```
The quadratic terms cover shared thresholds and even quadratic votes. The ceilings fit because $`S\le n`$ eventually. This is a conditional bound with uniform subpolynomial overhead across widths. Repeating $S$ additions for each of $S$ senders per receiving row would replace $Ss$ by $`S^2`$ and the resulting exponent by $`11/3`$. Preparing the labels does not fix that cost.

## Fixed family and one selector

Keep the [Lift2 comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison) with the labelled ordered split graph, trees, requests, matching, fillers, constants and first-core singleton charge $c$ frozen before circuit choice. Write
```math
  P=16v,\quad \ell=\log_2 P,\quad L=\log_2\ell,\quad
  16\le g\le\ell,\qquad D=1+\lfloor P/g\rfloor
```
at every sufficiently large order $v$, with integral $g$. Count each physical binary AND, binary OR and unary NOT once including input complements and shared producers. Inputs, constants, wires, fan-out and depth are free. Require one deterministic nonuniform decision with zero error on both full closures. Leave the gap free.

Use the [port matrix](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector)
```math
         A_{i,z}=c_i e_*+\sum_{e\ni i}e_{e,z_e},\qquad \tau=e_* .
```
For each coherent edge-address row the repeated edge terms cancel and the charge sums to one. Every superset therefore spans the target. On a word covered by a common two-entry edge table satisfying the vertex parities, give each edge-coordinate the value of its table entry and give the star value one. This functional kills every allowed column and has value one on the target. Every subset fails membership. The span test handles the entire disagreement of previous regional answers by itself.

Pad to $`A_*=\mathrm{diag}(A,I_P)`$ with target $`(\tau,0)`$. For raw weight $x$ enable the raw ports and the first $`P-g\lfloor x/g\rfloor`$ added columns to form $`S_0`$. Their solution coefficients must vanish. The new weight is $`y=P+(x\bmod g)`$. Build all raw thresholds with $`O(P^2)`$ positive gates. Locate the quotient in a balanced binary search on $D$ possibilities padded by impossible high leaves. At each depth OR the parent-gated midpoint comparisons. Exactly one parent is active. Share one complement of this result among all parents for the low branch and the result for the high branch. Prefix ORs of leaves give the padding bits. This costs $`O(D+P)`$ further gates including
```math
                \lceil\log_2 D\rceil=\ell-\log_2g+O(1)
```
NOTs. There are no other NOTs in either conversion.

**Direct use.** If the two premises hold for arbitrary enabled nullity and in particular this padded port test, take $`n=2P`$ and interval start $P$. Physical size is at most $`P^{10/3+o(1)}2^{\beta g}+O(P^2)`$. The next route has weaker mask requirements and a different price.

## Exactly the central promise and both grids

For [(1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) take $`M=16P`$, $`h=g`$, $`m=M+2g`$, $B$ of size $`m\times2M`$ with mark $t$. The augmented matrix has full row rank. Each nonzero row combination and each nonzero dependence has weight above $`M/32`$. All its column subsets $J$ have rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. Use the positive supplier at $`n=2M`$ with start $M$. For this route the two premises need hold only at the masks
```math
       M\le|T|\lt M+g,\qquad g\le|T|-\mathrm{rank}(B_T)\le7g .
```
It must decide $`t\in\mathrm{span}(B_T)`$ on those masks, both signs, from $T$ alone with no flags, weights, rank or auxiliary advice. Write $`s_{\rm test}=C(2M,g)`$ for the size called $s$ in (2).

Use the [pinned two-grid construction](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/transfer.md#two-sorts-of-positive-calls) and [its reviewed scope](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md). For clarity, with $`r=\mathrm{rank}((A_*)_{S_0})`$ and $`R=\mathrm{rank}(A)`$, set $`d_0=y-r`$ and $`d_1=R+P-r`$. These are the dimension of the enabled kernel and the dimension of the row space supported on the complement, respectively. For $`q=0,g,\ldots,g\lfloor P/g\rfloor`$ use $`T_q=R+q+2g`$. A target trial appends $`l=\max(0,q-g)`$ random homogeneous rows. The complementary tests ask for a vector in the second space hitting a fixed nonzero mark under $`j=T_q\le2P`$ random forms. The guard at $q$ requires no complementary hit on the suffix starting at $`T_q`$.

* On a feasible mask take $`q=g\lfloor\max(0,P-r)/g\rfloor`$. Then $`d_1\le T_q-g`$ and $`q\le d_0\lt q+2g`$. At each suffix index, a hit and a nontrivial kernel have probability at most $`2^{-g}`$ each. The target adjustment is vacuous or has $`d_0-l\ge g`$, giving surjectivity except with probability $`2^{-g}`$ and leaving nullity below $`3g`$.
* On an infeasible mask with $`d_1\ge T_q+g`$ the last grid point $`j\le d_1-g`$ in the suffix leaves $`g\le d_1-j\lt2g`$. This one test is onto except with probability $`2^{-g}`$. For any other guess $`d_0-l\lt5g`$. The expected surviving kernel size $`1+(2^{d_0}-1)2^{-l}`$ bounds the probability of nullity above $`6g`$ by $`2^{1-g}`$. Adding equations preserves infeasibility. No promise on any other reply is used.
* The [fixed regularization](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/transfer.md#use-the-exact-central-promise) adds $g$ nullity, fills the weight, projects to $m$ rows and pads by disabled columns. It discards bad global choices before use. Including its errors, a required trial fails with probability at most $`8\cdot2^{-g}`$. The already fixed positive supplier on each eligible matrix introduces zero error within its promise. Use the least odd count at least $`16P/g`$ independent trials per index. Majority failure is at most $`2^{-4P}`$ per required sign. Union over $`2^P`$ masks and $`O(D)`$ required indices fixes all trials. Dualize the whole complementary suffix, including majorities and constants, to compute the guard positively from $`S_0`$. AND each guard with its target majority and OR these guesses.

There are $`O(D^2)`$ physical supplier copies. Including quadratic majority circuits, the suffix, final gates and the selector, (2) costs
```math
   O(D^2(s_{\rm test}+1)+D^3+P^2)
          \le P^{16/3+o(1)}2^{\beta g}/g^2+O(P^3).
```
Thus for $`g=\lfloor c_0\ell\rfloor`$ with fixed $`0\lt c_0\le1`$, $`\beta c_0\lt 8/3`$ suffices for $`s_{\rm test}=o(P^6g^2)`$ and the literal $`P^8`$ cap. For $`\beta=2`$ full width would give $`P^{16/3+o(1)}`$ supplier gates and $`P^{22/3+o(1)}`$ gates via (2). For $`\beta=3`$ the bound via (2) at full width has exponent $`25/3+o(1)`$ and does not certify that cap. Every fixed fraction below $`8/9`$ works there.

## Scaling and what already holds

* The two-scale conclusion **if completed** gives the midpoint $`\ell-L/2+O(1)`$ at $`g=\lfloor\sqrt\ell\rfloor`$ and an unbounded gain $`\log_2 g-O(1)`$ for every slower divergence. The size exponents are $`10/3+o(1)`$ directly and $`16/3+o(1)`$ via (2), both below eight.
* At every fixed degree $`a\gt10/3`$ directly, take $`0\lt c_0\le1`$ with $`\beta c_0\lt a-10/3`$. Then $`g=\lfloor c_0\ell\rfloor`$ gives $`\ell-L+O_a(1)`$ NOTs with $`o(P^a)`$ gates. For example $`a=27/8`$ and $`c_0=1/128`$ work for $`\beta\le3`$. With just (1), replace $`10/3`$ by $`16/3`$ in this degree calculation. The degrees are fixed independently of the desired saving. No conclusion at equality follows from a subpolynomial overhead.
* Separately, the [single-scale WINDOW](https://github.com/amcnamara/research-complexity/blob/01074531ff909ccfad8bd0d44a22692da372d39e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-queries/receiver.md) and [joint-operand](https://github.com/amcnamara/research-complexity/blob/bd2be159b5ffb268ebbd1239cb7f2c99da0397fe/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/uniform.md) candidates give $`P^{9/2+o(1)}`$ directly and $`P^{13/2+o(1)}`$ through (2) even for $`g=\lfloor\ell\rfloor`$. They give the endpoint for every fixed degree above $`7/2`$ directly. The [checked width result](https://github.com/amcnamara/research-complexity/blob/799403e877bde559ed06c6eb1d52d21765f54b8e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-width/review.md#separate-full-decision-and-cap-checks) already gives the endpoint for every fixed degree above four. Its supplier price $`n^4 2^{g+O(\sqrt{\log_2 n})}`$ gives $`s_{\rm test}\le P^{5+o(1)}`$ and hence $`P^{7+o(1)}`$ via (2) even at full width. These earlier results do not rely on the new reset.
* Under [induced packing, Index lifting at the original alphabet and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), with alphabet $`2^{32784}`$, the comparison $`2^k\ge c_1v/(a\ell+2)`$ gives $`K_a(P)\ge\ell-L-O_a(1)`$ at fixed degree. Hence the displayed upper endpoint would be sharp up to constants in each applicable range. The existing reviewed endpoint at eight already excludes the unrestricted lower midpoint and the proposed $`\ell-O(1)`$ lower endpoint there, including on subsequences. No strengthening of the lower bound is claimed.

All conclusions above are for every sufficiently large order when their stated inputs hold there. A supplier or population theorem restricted to a subsequence only yields the corresponding restricted implication. A statement about one prefix alone has neither full consequence.
