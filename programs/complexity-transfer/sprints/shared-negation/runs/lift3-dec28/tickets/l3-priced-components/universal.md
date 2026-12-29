# Hard projections on both signs at small positive advantage

**PRODUCT · circuit · candidate under the three lower inputs.** The [positive tests using projected components](components.md) can miss almost the entire mass of **both** laws, even when the maximum advantage at the full positive price is inverse polynomially small. This persists for a polynomial bank of partitions chosen after the laws. It persists if we replace low nonbasis rank by existence of **any polynomial positive circuits** exact on the unrestricted remaining parts of the indicated component problems. The hard components can be created by opening positions that play no role in any sample. The escape below gives a logarithmic count rise on the samples themselves.

## Quantifiers

Use [the experiment](counts.md#experiment) with the labelled graph fixed before any circuit choice. Fix any constant $`p\ge8`$. At every sufficiently large order there are two laws on $`X,Y`$ with

```math
 \delta_{P^p}\le P^{-4},\qquad \Delta=\Theta_p(\ell). \qquad (7)
```

Take any bank of at most $`P^p`$ partitions into at most $`P^{1/10000}`$ groups, including the [profile scaling](counts.md#mean-implication-and-physical-cap) at **every diverging width** considered there. One can also specify a partial setting of raw bits for each partition, using it only on matching inputs. The partially fixed positions are removed from the groups and pinned to those values, including in the projection. A bank may be selected after the laws and a member selected after seeing the entire input. It is the number of possible descriptions, including the partial settings, that is bounded here. In addition, one can pin **all** nongrid positions to the particular sample without paying any description cost in this lower test, if desired. These extra pins are outside the grid of pairs described below. We make no allowance for freely observing signs inside an erased group.

Allow any preceding [sound sequential positive removals](../l3-local-orders/removal.md#sequential-removal-and-the-two-gate-allowances) at `3323e7a5f4c44813460a99d81af6191a8234a2bd` of joint cost at most $`P^p`$, including the wrapping gates. Then, except on mass $`O(P^{-4})`$ on each side, the sample survives and the following holds for **every** applicable member. Some set $`E_0`$ of at most 16 nonempty groups, each with positive actual count, has this property for **every** erasure $`E\supseteq E_0`$. Form the actual [quotient](components.md#one-system-two-descriptions) by the enabled exterior, keeping all the erased columns. Its target is in their full span.

* On a positive sample at least one nonzero target component needs $`2^{\Omega(P^{1/16})}`$ positive gates to decide feasibility of that component.
* On a negative sample there is just **one** inconsistent component. It needs $`2^{\Omega(P^{1/16})}`$ positive gates.

The circuits in these conclusions can see all erased bits positively and may depend arbitrarily on the fixed exterior. They need only give the correct component answers on **surviving** physical words in $`X\cup Y`$ with this exterior. They do have to work across all counts and profiles there. Even a circuit solving just the full projected predicate on all such completions has the exponential lower bound. By the [component algorithm](components.md#what-can-be-decided-positively), the indicated components have nonbasis rank $`\Omega(P^{1/16})`$ for every choice of basis, absorbing polynomial factors. The algorithm with a fixed exterior uses at most a polynomial times two to the nonbasis rank.

This tests a specific hypothesis for (2). A test there can use the actual band and guessed profile, ask only for one-sided correctness or exploit the signed exterior to give other sufficient conditions. No exponential lower bound for (2) follows.

## Inside one physical installation

We first specify a single binary span problem. Its permission wires will each be **one distinct raw bit**. All sums are binary. Put

```math
 n=\lfloor c\sqrt P/\ell\rfloor,\qquad
 M_0=\lfloor cP/\ell^3\rfloor,\qquad
 T=\lceil C_p\ell\rceil .
```

Use $`M_0`$ disjoint copies of a direct socket problem for an induced expanding set of $T$ skeleton owners from the [direct construction](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. These are logical copies. A column is a tuple permission, with a one at its incident label on each edge and one further entry if at the distinguished socket. Matching binary label marginals and odd total at that socket are the equations with a **unit** target. There are at most four ones per column. Keep the full alphabet $`2^{32784}`$. Write $`\beta`$ for the sum of the separate unit targets. Call these columns the data. Add a coordinate $g$ and the always enabled column $`g+\beta`$, identifying coordinate names with their unit vectors.

A **series pair** for a vector $f$ means two distinct permission columns $`r,r+f`$ with a fresh private coordinate $r$ having target zero. Equality of their coefficients is forced. Such a pair makes $f$ available precisely if both permissions are enabled. Use two separate arrays with disjoint base and auxiliary coordinates.

* In each array use $n$ bases $`e_i`$ and $n$ sets of four auxiliary coordinates $`a_{j,l}`$, $`1\le l\le4`$, called hubs. For every $`i,j,l`$ put a series pair for $`e_i+a_{j,l}`$. For each $j$ put a series pair for $`\sum_l a_{j,l}`$.
* In the first array use two **parallel** permission copies of each $`e_i`$. In the second array instead use one series pair for $`e_i`$ and one for $`e_i+g`$ per base.
* In addition use $n$ release pairs, each a series pair for $g$. The grid consists of both arrays and these releases. Its target is one at every first-array base and zero elsewhere. The whole target is this vector plus $`\beta`$, with zero at $g$.

Call a setting with exactly one permission enabled in every grid pair **native**. On any such setting the first array meets its target for free, all series pairs are ineffective, and the coefficient at $`g+\beta`$ must be zero. Success is exactly success of all data pieces. Opening just the missing member of any release pair gives success regardless of the data.

The total number of columns plus nonzero entries is $`O(n^2+M_0T)`$ including the single common column. After choosing $`C_p`$, take $`c\gt0`$ sufficiently small. This meets the $`c'P/\ell^2`$ bound of the [sparse embedding](../l3-short-bands/band.md#finite-comparison) at `38dd1c475a467c036bfe4e2268965a4fefaed5c4`, including the [placement check](../l3-review-band/placement.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5`. To recall the argument, split variable occurrences by equality trees, check rows by ternary sums and give every permission its own unary list always allowing zero. Route this graph by subdivision in a connected socket piece of linear size. Odd totals recover the affine relations by taking label-one marginals. A solution conversely gives actual tuples with unused edges set to zero. Pin outside padding. Through the [long core path](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428` the unit is forced, the successful words contain coherent rows and failure gives physical affine inconsistency, hence a common covering table using the original charge. Every tested region misses a path equality and no source response fits inside one region. Thus **every** setting, including every changed grid used below, is in $X$ or $Y$ according to its span answer. No routing circuit or decoder is supplied to a separator. The physical count is a fixed offset plus total permission count.

## Full-price laws

Use the [hidden failure](../l3-mean-gap/hidden.md#the-laws) at `5bf60450c1c773a2e03d280c593bd7930de101fa` with the following scales. Under [induced packing, full-alphabet Index lifting and connected rational degree](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc`, a monotone separator of coherent socket rows from deficient table columns with $b$ gates gives

```math
 \lambda T\le768\lceil\log_2(4b+2)\rceil
```

for a fixed $`\lambda\gt0`$. The socket span predicate itself separates those sets. Choose $`C_p`$ to force $`b\gt P^{p+20}`$. Each piece admits passing and failing laws with advantage at most $`P^{-4}`$ for every size-$`P^p`$ positive test. Otherwise finite minimax gives a distribution of such tests separating every row from every column in expectation by more than $`P^{-4}`$. Fix $`O_p(\ell P^8)`$ samples by Hoeffding and a union bound over the $`2^{O_p(\ell)}`$ words to error at most $`P^{-4}/4`$. A threshold of their sum gives exact separation in $`O_p(\ell P^{p+8}+\ell^2 P^{16})`$ positive gates, a contradiction.

Draw the exceptional index uniformly. Use the two respective laws there. Elsewhere use any common joint law of successful pieces given the index, independent of the exceptional draw, including the original independent small edits. Choose every grid pair orientation independently and uniformly on both sides. The data laws and these orientations are independent. Freezing the index, other pieces and orientations proves the full advantage bound in (7). The drift is at most $`O_p(\ell)`$ as just one piece differs under this coupling. The positive escape below proves the matching lower bound. The count and advantage here concern the physical words themselves.

Wrapping the removals around each of the two terminal constants shows that they can remove at most $`P^{-4}`$ mass of each sign. For fixed removals of cost $`P^8/2`$ this uses (7) at exponent at least eight. One cannot deduce such a bound from $`\delta_{P^5}`$ alone. For law-dependent removals of cost $C$ within $`P^5`$ the respective remaining test allowance is $`P^5-C`$. The [normalization and width calculation (23)–(24)](../l3-local-orders/removal.md#sequential-removal-and-the-two-gate-allowances) applies in full. In particular the drift changes by at most $`O(P^{-3})`$ on normalization. The law survives even the prior parity and bounded-width filters within these budgets.

## Sixteen groups

Here is why the bank cannot localize all the long dependencies. For any member, if its pins touch $s$ distinct grid pairs the probability of matching is at most $`2^{-s}`$. A specified group touching $s$ pairs has probability at most $`2^{-s}`$ of containing no one. This includes pins to zero, to one or mixed settings, and it holds regardless of the additional nongrid permissions. By a union bound, except on mass at most $`P^{-5}`$, for every applicable member the pins and **each** empty-count group touch at most $`(p+8)\ell`$ pairs each. Cross off all those pairs. At most

```math
 (1+P^{1/10000})(p+8)\ell=o(n)
```

pairs are crossed off in any one member. The known pins can be correlated across all affected arrays.

In the array to be used, delete affected bases and hubs, deleting both endpoints for a crossed pair joining a base and a hub. Retain $`N=\lfloor n/2\rfloor`$ of each. Color edge $`(i,j)`$ of this complete bipartite graph by the ordered list of group names of

* the two parallel permissions at $i$ in the first array, or the four series permissions there in the second,
* both permissions for all four $`e_i+a_{j,l}`$ pairs,
* both permissions for the hub sum.

Thus a single pattern has density $`\alpha\ge P^{-14/10000}`$. By [dependent random choice, Fox and Sudakov, Lemma 2.1](https://arxiv.org/pdf/0909.3271#page=2), in its bipartite form, we can retain at least $`N^{1/2}`$ bases every one to four of which have at least $`N^{1/4}`$ common hubs in this pattern. Indeed, take the common neighborhood of eight independent random hubs with replacement. Its expected size is at least $`N\alpha^8`$ by convexity. The expected number of bad nonempty subsets of at most four of its vertices is at most $`4N^4(N^{-3/4})^8`$. The difference exceeds $`N^{1/2}`$. Choose such an outcome and delete one base per bad subset. The exponents use $`N=\Theta_p(\sqrt P/\ell)`$.

Take the at most 14 group names of this pattern. For a negative sample include the groups of both permissions of one untouched release as well. All chosen groups have positive count. Every subsequently required wire can be changed inside this same set of groups. Its location may be different for every partition.

## Routing a hard restriction

Take a fresh direct task of $`T'=\lfloor P^{1/16}\rfloor`$ owners by the same packing premise. There are $`O(T')`$ coordinates and columns. Its unit target is in the span when all permissions are high. The same boundary inequality forces size $`2^{\Omega(T')}`$ on the full permission cube. In either chosen array, name distinct retained bases for these coordinates and reserve a separate dummy base. The slack $`O(T')=o(N^{1/4})`$ permits all the following choices.

To route a vector of weight at most four, use a **fresh** common hub for its support with unused slots filled by the dummy, taking the common neighborhood of just the distinct bases used. At each of its four slots turn on the missing half of exactly the corresponding pair $`e_i+a_{j,l}`$. Leave the other pairs there native. Use the missing half of the hub-sum pair as the variable permission or pin it to one. The four auxiliary equations force the four chosen coefficients equal to the coefficient of the sum. This realizes that vector subject to its permission, up to a dummy coordinate with an available unit. Unselected hubs keep the native settings. This operation uses only changes from zero to one or a variable wire at a former zero.

**Positive sample.** Use the first array. Turn off the enabled parallel permission at every named task coordinate, leaving both parallel copies off. The dummy keeps one available unit. The right sides are all one, so for each desired zero reserve a fresh retained helper base, also turning off its parallel unit. Route one always enabled vector supported on that coordinate and its helper. The helper forces use of this vector, changing the effective right side to zero. No task vector uses a helper. Route all task columns as above. Other bases keep their units, data pass, and the second array and releases are unchanged. Thus success is exactly success of the fresh task. This proves a lower bound even with every data value given.

**Negative sample.** Use the second array. Open the unit pair at the dummy. At the task target coordinate $`e_*`$ open just the pair for $`e_*+g`$. Route the task columns, making no other changes. In particular leave all releases native. The data alone cannot span $`\beta`$. Hence the coefficient at $`g+\beta`$ is forced to one. Its $g$ must be canceled by $`e_*+g`$, injecting the unit target into the second array, whose other targets are zero. Conversely a task solution cancels that unit and the common column takes care of all data. This is again exact, and **only additions** to the negative sample are made for every setting of the task bits.

## Why this proves a component bound

Use any permitted superset of the indicated erasures and freeze the exterior at the sample. For the positive, feasibility implies full-span membership. For the negative, adding only the missing release permission suffices, so the full-span test also passes. In the physical quotient, components are direct summands. The negative therefore fails in just the summand containing that one missing column. All other components stay feasible throughout its hard restriction, by monotonicity under additions. No correspondence between the logical and physical component labels is assumed.

If every nonzero target summand on the positive side had a small exact positive circuit on surviving completions, take their AND, costing at most $P$ times the largest size plus $P$. Zero targets always pass. On the negative side take just the circuit for the uniquely failing summand, since on that restriction the conjunction reduces to this bit. In either case **wrap the preceding removals** around that answer. Each removed input is decided by its first applicable stage, and the wrapped answer is exact on the entire displayed restriction. Substitution of wires and constants into this circuit would solve the fresh task. Subtracting $`P^p`$ and dividing by $P$ preserves $`2^{\Omega(T')}`$. The same argument works for a single circuit solving the whole projection. This proves the assertions even though the filters may delete most of the changed words. It is essential that the filters can be wrapped into a positive circuit.

## Where the tests lose coverage

For the lower test of [the component construction](components.md#what-can-be-decided-positively), the failed premise is that every erased set admits exact treatment of all nonzero target components. For the upper test it is that an inconsistent component can always be certified by solving a small full component. At any $`h\ge16`$ both coverage masses in [the sufficient criterion](counts.md#mean-implication-and-physical-cap) for these rules are $`O(P^{-4})`$, even allowing a choice from the bank. The negative erasures can carry actual deficits, as follows.

More specifically consider the [label combination](counts.md#a-positive-computation-for-one-cut) for the unpinned partitions, with its lower terminal declining on any large nonzero target component, and its upper terminal ignoring large components. In the upper terminal also return one when some **exterior** group count exceeds its guessed value, by an OR of positive threshold flags and guessed counts. This change preserves (2), since for the required rejecting test exterior counts agree. It avoids relying on an accidental rejection at false rails.

* On a typical positive of weight $r$, let $`r+16\le j\le r+h`$. Any available profile of total $`a\ge j-h`$ uses at most $`r-a\le h-16`$ deficit groups. Erase those and the selected groups. This test sees the exact exterior, including any changes made in the quotient by the extra erasures. It declines. Thus **no** label can produce an extra one at those cuts.
* On a typical negative of weight $r$, let $`r\lt j\le r+h-16`$. Subtract one from every selected group count to make a profile of total $`a=r-|E_0|\ge j-h`$. This is an available profile and is decoded uniquely at its own label. Any erasure missing a selected group triggers the extra exterior guard. Every erasure including them sees the true exterior and ignores the only inconsistent component. Thus **all** terminals for this profile accept.

Consequently even combining these particular lower tests by OR, or upper tests by AND, can earn at most $`16+O(hP^{-4})`$ mean bonus on the respective signs beyond the count baseline (for the upper test, measured downwards from count plus $h$). This also explains the constant in the construction. No such estimate has been proved for arbitrary logic at mismatched exterior signs, for individual one-sided certificates in place of full component solutions, or for terminals using the band itself. In particular exponential difficulty across all ranks does not imply difficulty on one short interval.

## A positive escape on the whole native family

For the foregoing laws, and indeed for arbitrary laws on the native successes versus **all** physical negatives or on **all** physical positives versus native failures, there are positive tests at the true price giving a logarithmic count rise or rejection. This holds on the respective upward and downward closures of the native sets too. Here is the circuit.

Let $I$ and $J$ be the fixed-one and fixed-zero physical positions of the installation, disjoint from the data and grid wires. Use the positive bits

```math
 A=\bigwedge_{i\in I}z_i\land
    \bigwedge_{\text{parallel pairs }(i,j)}(z_i\lor z_j),
 \qquad
 B=\bigvee_{i\in J}z_i\lor
    \bigvee_{\text{series pairs }(i,j)}(z_i\land z_j).
```

Write $f$ for the AND of all data predicates. The bit $`A\land f`$ rejects every $V$. Indeed a word passing it dominates a successful installation with all series pairs off. The bit $`B\lor f`$ accepts every $U$. A word failing it is dominated by a failed installation with both parallel permissions on at every base and each series pair still ineffective. These comparisons use the actual full closures. On the native family both bits equal $f$. The former covers even more successes than the upward closure of the native successes. Each gate outside $f$ is paid for in $`O(P)`$ size.

For $`h=\lfloor c_p'\ell\rfloor`$ at a sufficiently small fixed $`c_p'\gt0`$, implement either bit positively on **every** band $`[j-h,j-1]`$, returning one above the band and zero below. For each data piece with $`d\le C\ell`$ bits, binary elimination gives its predicate $`f_i`$ with $`O(d^3)`$ signed gates, using both rails internally. Apply [the cleared-set score (1)–(3)](../l3-mean-gap/edits.md#the-score) to these $d$ bits. Since $`f_i`$ is increasing, the score is exactly local count plus $`h f_i`$. Each threshold is a positive circuit of size

```math
 O\left((d+1)^3\sum_{s\lt h}2^s\binom ds\right)
 \le O_p((\ell+1)^3P^{1/4}),
```

where $`c_p'\log_2(2eC/c_p')\lt1/4`$ and $`c_p'\lt C/2`$ suffice. OR the ANDs of these $`d+h+1`$ thresholds with the corresponding complementary **thresholds** on the outside count, to test that their sum reaches $j$. A triangular table for the outside count costs $`O(P^2)`$ gates. This gives exactly $`f_i`$ throughout the band. AND over pieces, use the displayed gate $A$ or $B$, AND with the lower count guard and OR with the upper one. No complemented physical input is used. Even with separate tables per piece this costs $`O(P^3)`$ per cut and $`O(P^4)`$ for all cuts. Summing gives $`D\ge h(1-t)`$ for either all-mass coverage above, proving (7). Equivalently, on any sample pair at ordered weights with gap below $h$, ask the cut at one plus the larger weight. Thus a common ordered coupling for the count and the chosen cut must have gap at least $h$ off the rejected mass, as in [the paid observation bound](../l3-local-orders/orders.md#what-would-suffice) at `5c87e834860b77ca2c0d562d780947540e4290c3`.

On the two restricted closures use just the first answer, at the next cut multiple of $`b_0`$ where $`b_0`$ is the lesser of $h$ and the reviewed logarithmic width. As in [the full return](../l3-local-orders/orders.md#full-physical-return), share one raw count table, one selector padded to $`K=2^{\lceil\log_2(1+\lfloor P/b_0\rfloor)\rceil}`$ and both reviewed circuits. With the two final gates this costs at most

```math
 O(P^4)+P(P+1)+4(K-1)+1+\lfloor P/b_0\rfloor+O(P^{7/2})+2
 \lt P^8
```

eventually and uses $`\log_2 K=\ell-L+O(1)`$ NOTs. The reviewed outputs remain conclusive wherever they agree. On other residual inputs one still needs coverage. In particular (7) **satisfies** the desired mean inequality at a small fixed logarithmic width. The obstruction is to requiring tractable exact components on whole erased cubes as the reason for this inequality.
