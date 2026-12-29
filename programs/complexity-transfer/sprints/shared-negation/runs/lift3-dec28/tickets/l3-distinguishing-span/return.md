# Price of the decision on both closures

**PRODUCT · circuit · candidate.** In the [fixed comparison](compression.md#model), distinguish the cubic question for one pair of laws from the size needed to decide the full promise. I use the [reviewed joined construction](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` as the comparison. The review covers its specified price $`M^4 2^{37g+O(\sqrt\ell)}`$ for the positive test and $`P^5 2^{37g+O(\sqrt\ell)}/g^2+O(P^3)`$ using joint repetitions on the host. These already give the upper endpoint at every fixed degree above five by choosing a sufficiently small positive constant times $`\ell`$. They do not state a cubic price for a single trial. My use of varying signed data, image tables and affine transforms in [the terminal operation](late.md#terminal-operation-on-computed-matrix-entries) is a separate, unreviewed deduction.

## What one trial actually gives

Apply (19) at $`z=2M`$, taking the matrix and mark as circuit constants. No sign, rank, weight, basis or good-event flags are given about a mask. The trial gives the right answer on each fixed mask in [the exact interval (1)](compression.md#model) with error at most $`P^{-20}`$. In particular we have, for **every** pair of laws, one positive circuit of size at most

```math
                 M^3\,2^{g+O(\sqrt\ell)}
```

with advantage at least $`1-2P^{-20}`$, by averaging over the wiring choices. This is $`M^{3+o(1)}`$ when $`g=o(\ell)`$. It is still above the requested cubic price as a bound. Restricting the terminal size yields (18) and the genuine cubic tests under (20) and (21).

Take the least odd number $H$ at least $`16M/\ell`$ of independent trials. For a fixed mask the probability of a majority failure is at most $`2^H P^{-10H}\lt2^{-2M}`$ eventually. Union over all masks fixes a single list with zero error on the promise. Even a triangular positive threshold table costs $`O(H^2)`$. This prices an actual deterministic supplier for all $`16\le g\le\ell`$ at

```math
                 s=O(M^4\,2^{g+O(\sqrt\ell)}/\ell+H^2) .                \qquad (23)
```

In particular this is $`P^{5+o(1)}=O(M^6)=o(P^6g^2)`$ throughout, including $`g=\lfloor\ell\rfloor`$. The [marked dual grid construction](../l3-nullity-guards/decision.md) at `cb93c1fc03eb26e267d7410b0ead264c0819664a` gives a related candidate bound $`P^4 2^{g+O(\sqrt\ell)}/g+O((1+P/g)^2)`$ by independent-mask batches. The differences in the outside logarithmic divisor are within the subexponential overhead. The present construction moves the rank and keeps **images** throughout, and tolerates arbitrary nullity. [The earlier image calculation](../l3-dual-images/images.md) at `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f` used $`2^{2g+O(\sqrt\ell)}`$. The change of the coefficient on $g$ uses [the affine transform and gradual key change](../l3-nullity-guards/labels.md) at `e2488cde874f5f95b55186d63201a9a51e646cd2`, already available for preimages on independent masks. These contributions overlap. No priority claim is made for either ingredient or for independently combining them.

**Concurrent result.** [The faster image version](../l3-dual-images/fast.md) at `7a15697a0edb11ab287dd0b7770cfdbade5a993f` reaches the same $`2^{g+O(\sqrt\ell)}`$ factor and [the same direct degree comparison](../l3-dual-images/transfer.md). Count this consequence once. That version changes bases on the endpoint keys and permits arbitrary bits at bad destinations, with a corresponding change to the activation guard. Here temporary extra labels preserve the upper bound at **all** destination keys, including after the temporary bits have been dropped. The distinct application in this ticket is to the varying quotient matrices at a cut with polynomially many remaining permissions, as well as the limitations on measuring and reusing partial answers.

## Mandatory comparison through the middle interval

Let $`P=16v`$, with the fixed labelled Lift2 host, constants, request order, split trees, matching and first-core singleton charge $c$. The decision is deterministic and nonuniform on the $P$ raw address permissions. Charge physical binary AND, OR and unary NOT gates once each, including input signs and shared producers. Constants, inputs, wires, depth and fan-out are free.

Use the [port columns](../l3-interfaces/columns.md#the-forced-vector) at `f710864360bdd4f45e268026587e9a4e263757d2`. For a tuple $z$ at vertex $i$ take the column $`A_{i,z}=c_i e_*+\sum_{e\ni i}e_{e,z_e}`$. A coherent row sums to $`e_*`$, so the target is in the span on every superset in $U$. A two-entry covering table supplies a functional with those entries on edge addresses and one on $`e_*`$. By the local parity conditions it kills every enabled column, hence also every subset in $V$. A single span decision is correct on the two full closures, including the disagreement of regional tests. The gap is free.

Write $`D=1+\lfloor P/g\rfloor`$, $x$ for the raw weight. Select $`\lfloor x/g\rfloor`$ by a padded binary search tree of depth $`\lceil\log_2D\rceil`$ using positive weight thresholds. At a depth OR the active-node midpoint tests gated by parent flags. Negate that one bit, then route both outcomes to the children of the sole active parent and zero to all others. Positive threshold tables and all routing cost $`O(P^2)`$, including the leaf sums that enable the first $`p=P-g\lfloor x/g\rfloor`$ identity columns in $`A_*=\mathrm{diag}(A,I_P)`$. Call the resulting mask $S$, weight $`y=x+p\in[P,P+g)`$, and target $`(e_*,0)`$. The padding changes no answer. All uses share this selector, with **one** NOT per depth.

For the required substitution of (23) into [the reduction at the specified parameters](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`, put $`R=\mathrm{rank}(A)`$, $`r=\mathrm{rank}((A_*)_S)`$, and $`d=y-r`$, $`d'=R+P-r`$. These are the supported kernel dimension and complementary supported row-space dimension. The latter follows by projecting the full row space onto $S$. No dimension is supplied. For each multiple $q$ of $g$ from zero through $P$ put $`T_q=R+q+2g`$. Use two lists of ordinary one-mark span tests.

* For a complementary test take a matrix with kernel equal to the row space of $`A_*`$ and impose $j$ independent fair rows with target $`e_1`$ on these rows. Use the complementary mask. Use grid points $`j=T_q\le2P`$. After the separate majority at each point dualize the suffix OR over $`j\ge T_q`$ by exchanging AND, OR and the constants throughout. Evaluated on $S$, this is one minus that suffix on the complement. An empty suffix gives guard one. When $`d'\le T_q-g`$, each required index has injectivity and misses the target except with probability at most $`2^{1-g}`$, by union over the domain. Then the tested nullity is zero. When $`d'\ge T_q+g`$, the last point $`j\le d'-g`$ has $`g\le d'-j\lt2g`$. Surjectivity holds except with probability $`2^{-g}`$ by testing nonzero output forms. Its hit then kills the guard.
* For a target test on $S$ append $`l=\max(0,q-g)`$ random rows with target zero there. A feasible input uses $`q=g\lfloor\max(0,P-r)/g\rfloor`$. Then $`d'\le T_q-g`$ and $`q\le d\lt q+2g`$. Either $`l=0`$ or $`d-l\ge g`$, so surjectivity on the supported kernel with error at most $`2^{-g}`$ allows adjusting a witness. Residual nullity is below $`3g`$. On any infeasible input with $`d'\lt T_q+g`$ we have $`d\lt q+4g`$, $`d-l\lt5g`$. The expected homogeneous count is $`1+(2^d-1)2^{-l}`$, so nullity above $`6g`$ costs at most $`2^{1-g}`$ by Markov. No appended equations can create feasibility. This covers every potentially passing guess, including the undecided part of a guard.

To use exactly (1) on either side take lower weight $`a=P`$ or $`P-g+1`$. Add $g$ always enabled zero columns and $`K=M-a-g`$ fresh always enabled units. Give independent uniform top parts to all old and zero columns and the mark. The units absorb these parts. Project to $`m=M+2g`$ rows and append $`F=2M-2P-g-K`$ independent disabled columns. At each fixed mask, the previous enabled span with the mark has dimension at most $`M+g`$. Injectivity there fails with probability at most $`2^{-g}`$. Thus on success the answer is preserved, the new weight is in $`[M,M+g)`$ and the nullity is raised by $g$, taking $`[0,6g]`$ into $`[g,7g]`$.

Discard a globally invalid draw by a fixed constant. To see the error price, the units first fail injectivity with probability at most $`2^{K-m}`$. Conditional on their images being independent, change basis to put them first. The top parts outside the units are independent fair. The short dependence and short row probabilities are at most $`2^{M/3-K}`$ and $`2^{M/3+m-K-F}`$ by the count of short patterns, using the disabled columns for row outputs. This includes rank failure. For $u$ selected units and $`v'`$ other columns, after quotienting the units use the $`(K-u)\times v'`$ random top rectangle. Simultaneously rank is at least $`\min(K,u+v')-\lceil3\sqrt M\rceil`$ except with probability $`4\cdot2^{2M+1-\lceil3\sqrt M\rceil^2}`$ by the rectangle bound. Since $`m-K=a+3g\le P+3g`$ this suffices for the all-subsets condition. Hence each required conversion costs at most $`3\cdot2^{-g}`$ error eventually.

The combined per-index error is at most $`8\cdot2^{-g}`$. The next odd number $`J\ge16P/g`$ of independent draws has majority error at most $`2^J(8\cdot 2^{-g})^{J/2}\le 2^{-4P}`$. Union over all required indices and $`2^P`$ words fixes the choices. AND each target majority with its guard, then OR over guesses. The two grids have $`O(D)`$ indices, each of $`O(D)`$ draws. Positive majorities cost $`O(D^3)`$ altogether. The suffix and last gates use $`O(D)`$ more. The total through the complete supplier, including the selector and all producers, is

```math
 \begin{aligned}
   \#\mathrm{NOT}&\le\lceil\log_2D\rceil,\\[0pt]
   \mathrm{size}&=O(D^2(s+1)+D^3+P^2)\\[0pt]
       &\le P^6\,2^{g+O(\sqrt\ell)}/(g^2\ell)+O(P^4)
         \le P^{7+o(1)}\lt P^8
 \end{aligned}
```

for every sufficiently large order. The estimate uses $`M=16P`$ throughout.

## A shorter use of the same calculation

Since (19) is valid at **all** nullities, apply it directly to $`A_*,S,(e_*,0)`$ in the padded interval. There are $`z=2P`$ positions and $`O(P)`$ rows. Use the least odd number of trials at least $`16P/\ell`$, followed by a single positive majority. The same tail and union argument gives zero error on every original word. Use the same sole selector. The total is at most

```math
                  P^4\,2^{g+O(\sqrt\ell)}/\ell+O(P^2) .                \qquad (24)
```

This route omits both grids because it never makes a call with a bounded-nullity restriction. It includes all signed row computations on actual constants and has no extra mask-dependent inputs. It is a separate price from the substitution through (1).

If also retaining the [reviewed reports](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`, take their permitted common $`g=\lfloor c_0\ell\rfloor`$ with sufficiently small fixed $`c_0\gt0`$ as in [their price](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a`. Use the same leaf flags to route both reports and the identity permissions. With $F$ the free-boundary answer, $Z$ the zero-boundary answer, and $`H_0`$ the full span decision, $`F\land(Z\lor H_0)`$ accepts every $U$ since $`F=H_0=1`$ there. It rejects every $V$ since $`Z=H_0=0`$ there. Even adding $`O(P^{7/2})`$ for both reports and two gates to either full price leaves the literal slack at eight. There are still just $`\lceil\log_2D\rceil`$ NOTs. For arbitrary $g$ the full decision alone covers the disagreement, so the fixed scale of those reports imposes no restriction on (24).

### Scales

For every diverging $`g\le\ell`$ the budget is $`\ell-\log_2 g+O(1)`$ NOTs, with fixed degree independent of the saving. At $`g=\Theta(\sqrt\ell)`$ this gives the upper midpoint $`\ell-L/2+O(1)`$, and at $`g=\Theta(\ell)`$ the upper endpoint $`\ell-L+O(1)`$. Even $`g=\lceil L\rceil`$ saves $`\log_2 L-O(1)`$. The direct bound (24) gives the endpoint at every fixed degree $`a\gt4`$ with $`g=\lfloor c\ell\rfloor`$, $`0\lt c\le1`$ and $`4+c\lt a`$. At degree five it permits $`g=\lfloor\ell-\ell^{2/3}\rfloor`$. Full $`g=\lfloor\ell\rfloor`$ fits every fixed $`a\gt5`$. Via (23) and the two grids replace $`4+c`$ by $`6+c`$. All statements hold at every sufficiently large order. No additional subsequence gain or endpoint at degree four follows here. The image bound with $`2^{2g}`$ already permits the same endpoint above degree four with a smaller constant fraction.

The [uniform lower result](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) under induced packing, Index lifting at the fixed alphabet $`2^{32784}`$ and connected rational Tseitin degree still yields $`\ell-L-O_a(1)`$ at every fixed polynomial degree. Thus at eight the [confirmed upper comparison](../l3-review-middle/review.md) already rules out the lower midpoint $`\ell-L/2-O(1)`$ and $`\ell-O(1)`$. My candidate extension to larger widths and smaller degrees changes no lower premise. In particular, a restriction on measured updates cannot itself raise the unrestricted NOT count. The [all-budget implication](../../reports/2026-12-29-060129-all-budgets.md) at `2cd77b35735d073d26a4baed67292c2fa33af270` is a separate deduction using enlarged auxiliary instances.

## Why the smaller test remains a real price question

For completeness, suppose every ordered pair of laws admitted the cubic test of advantage $`\eta=1/(M g^{1/3})`$. The [hour-six argument](../../reports/2026-12-29-053129-hour-six.md#a-cheaper-sufficient-distinction-on-these-same-masks) at `978135fc62c8a941f6dc382cc46726c8daeaf278` applies to the finite vectors of test differences on success-failure pairs. If the convex hull missed the orthant of entries at least $`\eta`$, a strict separating linear form would have nonnegative coefficients from the unbounded directions. Normalize them to a probability distribution. Its two marginals contradict the assumption. Empty sides need only constants. Therefore a single mixture has mean separation at least $`\eta`$ on every pair.

Take $`H=\lceil128M/\eta^2\rceil`$ draws. At any fixed mask an empirical discrepancy above $`\eta/4`$ has probability at most $`2e^{-H\eta^2/8}`$ by the bounded Bernoulli estimate in [the reviewed mean proof](../l3-review-mean/review.md). Union over all masks leaves an exact positive separator by comparing the count with the least positive count on successes. Sorting by binary comparators as in [the projection price](compression.md#one-copy-per-residue) costs $`O(H\log^2(2H))`$. Including every sampled cone gives $`O(H M^3+H\log^2(2H))=O(M^6 g^{2/3})`$, hence $`O(P^8/g^{4/3})`$ on the full host for diverging $g$ by the required reduction.

If all the available tests for **all** laws were outputs of one common collection of producers of cost $B$ plus at most $b$ private gates per test, this last price could be replaced by $`B+Hb+O(H\log^2(2H))`$. Thus $`B=O(M^6)`$ and $`b=O(M^3/g^{2/3})`$ would even give a sixth-power supplier. A different expensive collection chosen separately for each law has no such automatic sharing guarantee. Nor does a single bit of (23) cost only its final wire. The cubic question asks whether there is a sufficiently cheap actual cone, possibly different for each pair. Our [positive conditions](late.md#law-consequences-at-cubic-size) and [obstructions](dispersion.md#consequence-and-limit) leave that universal claim open.
