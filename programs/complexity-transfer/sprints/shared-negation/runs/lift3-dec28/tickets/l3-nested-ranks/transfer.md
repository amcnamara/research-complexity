# What the nested events would have to buy in gates

**PRIOR · compare · candidate.** The [probability calculation](deletion.md#sharp-cost-of-the-certificate) solves the rank prerequisite. Its constants can be fixed before the mask, with no rank or success flags. The calculation does **not** give a new positive gate bound. This note prices the first missing implication and checks the full transfer separately at actual supplier prices.

## Equal cost comparison

Write $`u=\lceil\log_2(n+2)\rceil`$, $`16\le g\le\log_2 n`$. The independently [confirmed sharing calculation](https://github.com/amcnamara/research-complexity/blob/32caac989876363cf7284d1ffa17d79a2432ab55/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-sharing/review.md) at [the original pin](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md) costs $`n^{15/4}2^{g+O(u/\log_2 u)}`$. [Common production](https://github.com/amcnamara/research-complexity/blob/0c3d11cfeba262dadb159f21d327160a1b84e977/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-common-laws/record.md) gives the candidate price

```math
         2^{O(u/\log_2 u)}
                  \min(n^{7/2}2^{3g/2},n^{11/3}2^g)
```

including the tests and voting for a decision. At the same width the stronger [joint operand calculation](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/uniform.md#physical-count) at `51fcfb073` and [scalar-query construction](https://github.com/amcnamara/research-complexity/blob/01074531ff909ccfad8bd0d44a22692da372d39e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-queries/result.md) at `01074531f` give the candidate price

```math
                       n^{7/2}2^{g+O(\sqrt u)}.                       \qquad (12)
```

These are deterministic costs on the whole interval with arbitrary nullity. The two publications supporting (12) share ingredients. Neither substitutes for independent review.

For example, at group length $b$ the physical accounting underlying (12) charges $`n(b+n/b)`$ per version per input position and $`nb^2`$ amortized per version per renewal every $b$ positions, apart from the common label and overhead factor. There are order $n$ versions in total. This gives $`n^3b+n^4/b`$ before that factor. Choosing $`b\simeq\sqrt n`$ balances these terms. Substituting either $`b=n^{1/3}`$ or $`b=n^{2/3}`$ in the two-term accounting would leave degree $`11/3`$. The latter substitution illustrates the size of the terms only. No extension of a one-level rank hypothesis is needed for this arithmetic.

## The missing lemma

Use $`s,z=\Theta(n^{1/3})`$, $`S=sz`$, and threshold $`k=z`$ in [the deletion result](deletion.md#from-one-mask-to-one-choice-of-constants). Define $`E_B(n)=2^{Bg+o(\log_2 n)}`$ with fixed $`B\ge1`$, uniform in the stated width range. Assume a positive sender and receiver invariant with the following properties.

* At each position per leaf it maintains $`O(n)`$ names, internal lists, count and rank slots and labels, with ordinary updates costing at most $`n(s+z+n/S)E_B(n)`$ gates, including the whole label factor. In particular a length $`O(s+S/s+n/S)`$ data record suffices with these update charges.
* A renewal must supply each good complete row with observations of the **same mathematical pair** in every reply used for decoding. It must preserve subrecords at every permitted guess and exact flags at the true indices, simultaneously despite the deletions in (9). This includes composition across multiple relays, moving boundary and label conventions, and any rank-dependent selection. Assume renewals every $s$ and every $S$ positions cost at most $`ns^2 E_B(n)`$ and $`nsS E_B(n)`$ per leaf respectively, averaged over the whole communicating trial. Charge all routing and decoding, including work done for eventually discarded endpoints.
* The shared records suffice for both membership signs, including initialization, terminal read, activation and every vote, within the total below. In particular they give correct decisions at surviving leaves and use only positive gates on the original permissions. No unknown linear forms on a varying vector are supplied free.

Indeed with order $n$ leaves across trials the needed total follows by multiplying the ordinary charge by $`n^2`$ and the two renewal charges by $`O(n^2/s)`$ and $`O(n^2/S)`$ respectively,

```math
      O\left(n^3(s+z+n/S)E_B(n)\right)
                    =n^{10/3}2^{Bg+o(\log_2 n)} .                    \qquad (13)
```

Subpolynomial redundancy including $`k=\lceil z/u\rceil`$ changes only the error in the exponent. The [final votes](deletion.md#from-one-mask-to-one-choice-of-constants) fit. At $`B=1`$ this saves $`1/6`$ in degree relative to (12) at equal width. At $`g/\log_2n\to c`$ and $`B\gt1`$ the improvement requires $`(B-1)c\lt1/6`$ at leading order.

**First gap.** The equations of a fine version see a short window of $`C_jY`$, where $`C_j=P_{S,j}C_0`$. Applying an independent $`O(S)`$-band change to common data can require $`O(S)`$ consecutive coordinates of $`C_0Y`$ to specify even this window. Rank preservation between those equations does not deliver the needed value from the short record. The earlier [single-level exchange](https://github.com/amcnamara/research-complexity/blob/0c3d11cfeba262dadb159f21d327160a1b84e977/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-common-laws/blocks.md#refresh-only-between-blocks) relies on a known solution with a common early part and known boundary. A change of basis can make that boundary different at each center. Even if a full array of replies can be decoded after delivery, the right sides, labels and shared channels to deliver it still need a proof. Reusing the $`nb^2`$ renewal charge with $`b=S`$ would exceed $`nsS`$ by $`S/s`$. This diagnoses the missing saving in that accounting. It is no general lower bound on queries. The [earlier two-direction obstruction](https://github.com/amcnamara/research-complexity/blob/092d5f056eacffead38dcd0585cd445b0e823e54/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-measurements/views.md#two-directions-with-no-time-restriction) at `092d5f056` applies under its own local observation and interaction limits, which a joint renewal need not obey.


## Fit to the published local renewal

The [two stored families](https://github.com/amcnamara/research-complexity/blob/375a36aa83b5d89e5edc31b78dbb3c129b8004f8/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-local-renewal/record.md#record-on-one-row) and [local renewal](https://github.com/amcnamara/research-complexity/blob/375a36aa83b5d89e5edc31b78dbb3c129b8004f8/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-local-renewal/local.md) at `375a36aa8` narrow this gap. To match that interface use its larger padding, rounding $`n+4(8S+8s)+4S`$ up to a multiple of $`4S`$. All rank estimates here require only divisibility, sufficient padding and $`N=O(n)`$, so they still hold. Set $`s=z=\lceil n^{1/3}\rceil`$, $`S=s^2`$. The global and center injectivity, inverse displacements, center-unit lists, windows and majority of separating maps in that record are exactly covered by [the local conditions](events.md#fine-versions). The common deletion sets permit its $s$ exceptional sources within each retained center. In its long groups of $S$ positions, one can assign the linear symbols of the two-axis decoder from [the deletion calculation](deletion.md#what-deletion-means-for-a-positive-decoder). This assigns a requested functional. It does not transport its value.

The local construction pays the ordinary and fine-renewal terms with a width factor $`2^{3g+O(\sqrt u)}`$, or $`2^{2g+O(\sqrt u)}`$ using its projected sums. In particular its [reset interface](https://github.com/amcnamara/research-complexity/blob/375a36aa83b5d89e5edc31b78dbb3c129b8004f8/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-local-renewal/reset.md#exact-output-requested-per-receiving-row) needs only $`O(1+S/s)`$ coded values in the two families for each receiving row. They depend on the receiver's actual solution. The [grouped change price (2)](https://github.com/amcnamara/research-complexity/blob/d9054ecf7f349a6ac0588b2f989bdfc8ea2f493d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-grouped-changes/section.md#price) addresses sharing long coefficients in a family with a common section and protected rank signal. This is a separate local ingredient. Our optional rank paths have neither that common section nor a delivery rule for those values at the needed shared price. The first missing implication at these pins is precisely the simultaneous coarse reset. With width coefficient two throughout, (13) would improve on (12) for $`g/\log_2 n\to c\lt1/6`$ and attain the endpoint at every fixed degree above $`10/3`$ directly by choosing a sufficiently small positive $c$.

## The fixed problem and the two signs

Use [the specified Lift2 family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) with $`P=16v`$ at each sufficiently large order $v$. The labelled four-regular ordered split graph, matching, requests, split trees, address order, ties, constants and fillers are fixed before choosing a circuit or budget. Only the first core vertex carries charge one. Count every physical binary AND or OR and unary NOT once, including complements of inputs and shared gates. Input nodes, wires, constants, fan-out and depth are free. Circuits are deterministic nonuniform, with zero error required on the two full closures and no condition in the gap. Let $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Use $`16\le g\le\ell`$ growing and integral.

For the [middle supplier (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) keep $`M=16P`$, $`h=g`$, $`m=M+2g`$, a fixed binary matrix $B$ of height $m$ with $`2M`$ columns, and a mark $t$. Here $B$ denotes the matrix, unrelated to the constant in (13). The augmented matrix has full row rank. Every nonzero row combination and every nonzero dependence has weight strictly above $`M/32`$. Every subset $J$ of its columns has rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. At $`n=2M`$ require the positive AND/OR supplier on the mask $T$ alone to decide

```math
 [t\in\mathrm{span}(B_T)]\quad\text{for}\quad
      M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g .
```

No weights, flags, ranks, bases, complements or other advice are provided. This includes both signs. The annihilator has dimension in $`[2g+1,9g]`$. The rank estimates hold here and impose no extra restriction. The prior upper bounds apply on the larger interval problem with arbitrary nullity.

Use [the port representation](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#from-the-raw-word-to-two-intervals). The column belonging to tuple $z$ at vertex $i$ is $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$ with the prescribed charge $`c_i`$. Every coherent row sums to $`e_*`$ since the edge entries cancel. Every superset therefore hits. Give a functional value one on the mark and the common table bits on the edge-address entries. It kills all columns of a covered word by the required local parities. Every subset therefore misses. This one bit settles the residual as well as the rest of both closures.

## Selector and actual supplier charge

At raw weight $x$ set $`D=1+\lfloor P/g\rfloor`$. Compute positive thresholds in $`O(P^2)`$ gates. Select $`\lfloor x/g\rfloor`$ among $D$ leaves in a padded complete binary tree. At each depth gate each midpoint threshold by its parent for the right child. One NOT of the OR of those flags, gated back to the parents, gives the left children. Exactly one flag is live at each depth, including at exact multiples of $g$ and at $`x=P`$. Thresholds outside the range are constants. Cumulative ORs of leaf flags enable the first $`P-g\lfloor x/g\rfloor`$ of $P$ new identity columns in a fresh direct summand, with target zero there. Padding preserves membership and puts the weight in $`[P,P+g)`$. This uses $`O(D)`$ additional gates with $`\lceil\log_2D\rceil`$ NOTs shared across all calls.

An arbitrary-nullity supplier can run directly once on these $`2P`$ positions. With only (1) use [the full grid and completion](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#one-right-side-instead-of-a-list). To check the charge, write $R$ for the raw port matrix rank, $r$ for the enabled padded rank and $`w=P-r`$. The enabled kernel and the row space supported on the complementary permissions have dimensions $`d=w+(x\bmod g)`$ and $`d'=R+w`$. These ranks are for the proof.

* At each guess $`q=0,g,\ldots,g\lfloor P/g\rfloor`$ append $`\max(0,q-g)`$ random rows with right side zero to the padded target test. Guard the answer by the complement of the suffix OR of tests on the complementary row space hitting the first unit with $`j=R+q'+2g\le2P`$ random rows, over grid values $`q'\ge q`$. Dualize the entire complementary positive computation, including votes and constants. This uses only the padded permissions.
* On a hit take $`q=g\lfloor\max(0,w)/g\rfloor`$. Then $`q\le d\lt q+2g`$. With failure at most $`2^{-g}`$ the extra rows are onto on the kernel and a witness adjusts to their zero values, leaving nullity below $`3g`$. Also $`d'\le R+q+g`$, so at every applicable guard index the complementary map is injective and misses the unit except with probability at most $`3\cdot2^{-g}`$ per test.
* On a miss, if $`d'\ge R+q+3g`$, the last grid index $`j\le d'-g`$ is in the suffix and leaves dimension between $g$ and $`2g`$ before the test for surjectivity, meaning $`g\le d'-j\lt2g`$. Surjectivity fails with probability at most $`2^{-g}`$ and otherwise kills the guard. In the remaining case $`d\lt q+4g`$. Infeasibility persists, and the expected surviving kernel size $`1+(2^d-1)2^{-\max(0,q-g)}`$ makes nullity above $`6g`$ cost at most $`2^{1-g}`$ in probability. Thus an unconstrained answer behind a failed guard cannot force acceptance.

Use [the global completion](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#put-every-test-in-the-same-middle-interval) at interval start $`a=P`$ or $`P-g+1`$. Add $g$ enabled zero-bottom columns, $`M-a-g`$ enabled top units, random top parts on nonunits, the projection to $m$ rows and disabled fillers. On success the weight lies in the required interval, nullity rises by exactly $g$, and the answer is unchanged. Globally invalid draws receive a fixed constant. The cited calculation includes all three augmented matrix requirements and bounds conversion error per required mask by $`3\cdot2^{-g}`$.

Using the conservative total $`8\cdot2^{-g}`$ per required test, take the least odd $`N_0\ge16P/g`$ repetitions per index. Failure of a required majority is at most $`2^{N_0}(8\cdot2^{-g})^{N_0/2}\le2^{-4P}`$. Union over the $`2^P`$ words and $`O(D)`$ indices fixes every draw. OR the guarded answers, sharing the suffixes. At **actual deterministic supplier price** $`s_{\rm supp}`$, this pays $`O(D^2)`$ whole suppliers, $`O(D^3)`$ for votes, and the selector,

```math
                O\big(D^2(s_{\rm supp}+1)+D^3+P^2\big).              \qquad (14)
```

No cost has been divided by the number of versions in one trial.

## Scaling at fixed polynomial degrees

Suppress $`P^{o(1)}`$ factors, add $`O(P^2)`$ to the direct cost and $`O(P^3)`$ to (14). Both columns use the same selector. The direct column requires arbitrary nullity.

| Status | Middle supplier or direct cost | Full cost by (14) |
| --- | --- | --- |
| [Checked sharing](https://github.com/amcnamara/research-complexity/blob/32caac989876363cf7284d1ffa17d79a2432ab55/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-sharing/review.md) | $`P^{15/4}2^g`$ | $`P^{23/4}2^g/g^2`$ |
| [Stronger candidate (12)](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/uniform.md#full-decision) | $`P^{7/2}2^g`$ | $`P^{11/2}2^g/g^2`$ |
| Conditional (13) with linear label cost | $`P^{10/3}2^g`$ | $`P^{16/3}2^g/g^2`$ |

At maximum width the first two actual supplier bounds are $`P^{19/4+o(1)}`$ and $`P^{9/2+o(1)}`$, both $`O(M^6)`$ and $`o(P^6g^2)`$. The corresponding full prices by (14) are at most $`P^{27/4+o(1)}`$ and $`P^{13/2+o(1)}`$, strictly below literal $`P^8`$ eventually. With the missing premise and linear label cost the last row would give $`P^{13/3+o(1)}`$ and $`P^{19/3+o(1)}`$ respectively. For an arbitrary fixed width coefficient $B$ in (13), take $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ and $`Bc`$ below the desired fixed degree minus $`10/3`$ directly or $`16/3`$ through (14).

At every growing width the NOT count is $`\ell-\log_2g+O(1)`$. Width $`\Theta(\sqrt\ell)`$ gives $`\ell-L/2+O(1)`$, width $`\Theta(\ell)`$ gives $`\ell-L+O(1)`$, and any slower divergence saves $`\log_2g-O(1)`$. With a suitably small fixed positive fraction of $`\ell`$, the endpoint holds at each fixed degree strictly above the corresponding base exponent in the table. No assertion at equality of the cap exponent follows.

Keep precisely [the three lower inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing, Index lifting at $`2^{32784}`$ and connected rational Tseitin degree. For minimum size $`C_k(P)`$ under $k$ NOTs the comparison $`\log_2(2C_k(P)+1)\ge c_0(\log_2 v+v/2^k)`$ implies $`K_a(P)\ge\ell-L-O_a(1)`$ for the minimum NOT count within any fixed $`P^a`$. In particular the reviewed upper at eight already rules out the stronger unrestricted lower midpoint and constant-loss lower endpoint. These are all-order statements. There is no new gate saving or NOT lower bound, even on a subsequence. The sharp obstruction here is restricted to certifying the fixed random architecture by the stated error bound and union over masks.
