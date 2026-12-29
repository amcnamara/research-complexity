# One pair of laws for errors, raw cuts and a varying veto

**GUARD · reuse · candidate.** The factor two in the [relative margin](../../reports/2026-12-29-014629-two-laws.md) permits two different challenges **on the same positive draw**. The first limits the score of every polynomial pair to the old scale. The second makes the score exponentially small for a class that includes adaptive comparisons of unrestricted real scores of the two parts of the input. Results here concern a restriction on each of two functions, with a separate partition allowed for each.

## Setting and conclusion

Use the [fixed comparison](../../reports/2026-12-29-003129-hour-one.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [current objectives](../../../../SPRINT.md#remaining-work-in-lift3-dec28). Fix the labelled Lift2 ordered split graph, its constants, matching, requests and trees, and singleton charge at the first core vertex before any circuit. Set $`P=16v`$, $`\ell=\log_2P`$ and $`L=\log_2\ell`$. Require deterministic nonuniform decisions on every superset $U$ of a coherent binary address row and every subset $V$ of a common two-entry edge-table word satisfying the local charge parities. Gap behavior is free. Count physical binary AND, OR and unary NOT once, including complements of raw ports and shared producers. Inputs, wires, constants, depth and fan-out are free. The literal comparison is at $`P^8`$.

Use the [reviewed regional pair](../l3-review-projections/review.md) with its fixed logarithmic catalogue. Put $`Z=\{F_-=0,F_+=1\}`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. A pair of positive raw circuits $`B\le A`$ on the whole cube hits when $`D=A-B=1`$. Both circuits may err, depend on both laws and share gates. There are no supplied membership bits. Write

```math
 \Phi(D)=\Pr_\mu[D=1]-2\Pr_\nu[D=1].
```

Assume the original simultaneous induced packing, full Index lifting at $`q=2^{32784}`$ to rational degree, and connected rational Tseitin degree exclusion on the split socket graph. For each fixed $`a\ge8`$, at every sufficiently large order, there are laws $`\mu,\nu`$ on $X,Y$ and a set of $`8m=\Theta(P)`$ physical ports with these properties.

1. **Unrestricted tests.** Every pair of size at most $`P^a`$ per test has $`\Phi(D)\le O_a(\ell/P)`$. In fact one pair with $`O(P^3)`$ gates per test attains $`\Omega_a(\ell/P)`$ on these laws, with no negative hits anywhere in $Y$.
2. **Restricted tests.** Give each test its own partition of the marked ports with between $`4/9`$ and $`5/9`$ of them on either side. Give both sides all unmarked inputs and the actual total weight. Allow arbitrary local functions, adaptive ordinary bits and comparisons of the form $`[f(\mathrm{left})\ge g(\mathrm{right})]`$ on arbitrary real values. These can depend on the public history. Each side may use the final outputs of the one-sided filters below. Even a single joint computation interleaving the two partitions is allowed. It must indicate hits correctly as a **simulation of the proposed tests**, including their errors. The analytic allowances assign no free physical gates.

For some fixed $`c,\delta\gt0`$, write $E$ for hitting after more than $`\delta P`$ total queries, where one comparison or one bit costs one. A variable stopping rule is allowed. Count any private final bit by sending it. Then

```math
 \Phi(D)\le \min\{1/h+P^{-2},\ \Pr_\mu[E]+2^{-cP}\},
 \qquad h=\Theta_a(P/\ell). \qquad (1)
```

In particular if both tests use $`o(P)`$ queries, even only on positive hits, the score is at most $`2^{-cP}`$. There is no bound on the numerical precision of the local scores. Actually **all computations in the second test**, even signed ones, satisfy the second inequality by the same proof. A polynomial number of cut pairs, with the choice determined by weight, also works. More generally either partition may depend on weight. It cannot be chosen from an unrestricted list using the whole unmarked layout for free. A precise extension on selecting partitions follows below.

3. **One-sided filters.** One can omit from the communication count the final answers of up to $`2^{\eta P}`$ globally increasing tests, each rejecting all $Y$ or accepting all $X$. Each may have up to $`2^{\eta P}`$ positive gates with all raw ports and as many arbitrary increasing helpers, each on at most $`\eta P`$ raw ports, for sufficiently small fixed $`\eta\gt0`$. The omitted answers simultaneously defer on the entire data cube with probability at least $`1-2^{-\Omega(P)}`$ over the controls. Internal uses crossing the partitions remain charged. This only grants the stated final bits. The first inequality requires the actual positive gate bound for the complete two circuits.

**Stakes.** The [count receiver](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b` would turn a uniform margin $`\Omega(\ell^\theta/P)`$ at $`P^6`$ into $`K_8\le\ell-\theta L+O(1)`$ with total cost $`o(P^8)`$ for fixed $`0\lt\theta\le1`$. The two targets have $`\theta=1/2,1`$. Even $`\omega(1/P)`$ would yield a growing saving. On our laws any such scoring pair must spend linear communication on at least the claimed excess mass up to exponentially small error. As one application, if every pair of separately redesigned word comparisons at $k$ NOTs admits such descriptions with $`O(2^k)+o(P)`$ queries, **then $`k\ge\ell-O(1)`$** for exact decisions in that class. Indeed their hits partition $X$ and vanish on $Y$, so one score is at least $`2^{-k}`$. This excludes any unbounded saving even on a subsequence at any fixed polynomial degree in the class. It leaves unrestricted $`K_8`$ at the inherited lower comparison $`\ell-L-O(1)`$. A law giving $`O(\sqrt{\ell}/P)`$ or $`O(1/P)`$ for all unrestricted pairs at $`P^8`$ would respectively reach the lower midpoint or endpoint. The escape below rules out using **these** laws for either.

## Install three large pieces alongside the sweep

Here and below the [direct equations](../l3-product/product.md#the-map-and-constants) are those at `86682b0a0c758623998ecc4f32f4378a58c4789a`. For a connected induced owner set, retain its socket cycles and internal links. At a socket take binary coefficients supported on permitted tuples of incident labels. Require the same sum on both sides of each edge for each label and total $u$ at one reserved socket. This propagates total $u$ everywhere. Call feasibility at $`u=1`$ success. At zero demand zero always works. Every tuple has its own physical permission port at the tuple vertex in addition to the enabled zero star. The retained trees enforce the cell and demand equations by parity, using only constants and single raw wires.

Use the [two-scale construction](../../reports/2026-12-29-014629-two-laws.md#fitting-two-scales-on-the-unchanged-graph) with the following changes.

* Reserve **three** disjoint linear expanding sets instead of two. At skeleton order $`n=\Theta(P)`$ take size $`\lfloor \xi n\rfloor`$ with $`0\lt\xi\lt\rho/4`$ small, where $\rho$ is the packing fraction. From the packing at $`T=\lceil C\ell\rceil`$ keep disjoint small pieces totalling a sufficiently small fixed fraction of $n$. Delete their owners from the three reserved sets and prune as in that proof. Indeed at expansion $\sigma$, maximum degree $\Delta$, and original order $N$, delete $`e\ll N`$ marked vertices and iteratively remove shores of at most half the remainder having boundary less than $`\sigma/4`$ times their size. The removed shores at first reaching $`N/4`$ would total at most $`5N/8`$ and have original boundary at most $`\Delta e+5\sigma N/32\lt \sigma N/4`$, impossible. Each retained graph has linear order and fixed expansion. Dropping a link uses zero interfaces, preserving the physical host.
* Use the large pieces directly as controls $`C_R,C_L`$ and data $Q$. All three use the original alphabet and independent permissions. The small pieces are $`D_i`$. Join the marks of $`h=\Theta(P/\ell)`$ of them to the left subtree by the short traversal segment of the cited construction. Add shortest paths to a mark of $`C_L`$ and a mark of $Q$, trimming cycles to get a tree. These two additions cost $`O(\ell)`$ vertices by cubic core expansion. Keep a right mark for $`C_R`$ outside this tree. The construction of the three branches is unchanged. Specifically, a traversal segment using at most $`\tau v`$ vertices, for arbitrarily small fixed $\tau$, leaves a component containing all but $`O(\tau v)+O(\ell)`$ core vertices. This follows by summing boundaries of the small components. It therefore contains some right mark, since these number linearly in the scale of the reserved sets. Connect that mark to first contact with the tree by a shortest path of length $`O(\ell)`$. Outside both, a depth-first search with one third of the core finished has a linear stack by expansion across the finished cut. Its length exceeds the total size of the small components for small $\tau$. From the large remaining component attach a path to an exterior vertex of the right connection, extending along the longer arm of the stack. Such an attachment exists because the component before deleting the connection contained the right mark. Trim the far end to make this stem a sufficiently small **linear** length.
* Require one at the far end of the stem and copy to its junction. There the left and right bits sum to the incoming bit over the binary field. The right bit supplies its control, the left bit supplies its control, $Q$ and all $`D_i`$. The resulting function on **every permission word** is
```math
                 C_R\lor(C_L\land Q\land\bigwedge_{i=1}^h D_i). \qquad (2)
```

Use the [core placement](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. A success supplies a coherent binary row. Failure persists even with all exterior padding full, because the active constraints close on unused incidences fixed to zero. At these vertices the physical lists are affine for every permission setting. Sum equations witnessing inconsistency to get equal slopes on each edge and total right side one. Route its even difference from the prescribed charge by edge offsets on a spanning tree to obtain covering tables. Unrestricted padding vertices can use tautologies. Thus failure gives $V$. Omitting an interior stem equality outside any one tested region allows one up to that vertex and zero beyond it. A response at the source cannot carry one through the first missing vertex with zero exterior. This puts the whole cube in $Z$. It uses only that the catalogue regions are logarithmic.

Choose $\xi$, the small-piece total fraction and the used core fraction sufficiently small, in that order. Used vertices can total less than $`v/10`$, since the physical vertices and permission counts per owner are bounded by fixed constants. Retain the zero star everywhere outside, with arbitrary additional padding. Let $R$ be the number of permissions of the three large tasks combined. Use $R$ exterior ports to make their weight together with these ports **exactly** $R$ on the laws, enabling a prefix of the required length. This fits since $R$ is bounded by the number of active tuple vertices. Call this group $I$. Independently fill a uniform prefix of another $`\Theta(P)`$ exterior ports. All other physical ports off the permissions and padding have fixed values. For a fixed sweep word the two signs of $Q$ will occur at every one of these offsets. Shrinking the small-piece fraction ensures a common interval of $`\Theta(P)`$ weights across all sweep words. No count is supplied to the physical circuits.

### Control laws

For a linear control piece the three premises give monotone price greater than $`2^{\gamma P}`$ for some fixed $`\gamma\gt0`$. This holds for the pruned graphs by the same [cycle rounding](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) and direct lifting on each connected socket graph. Choose independent laws on failures of $`C_R`$ and successes of $`C_L`$ as in [REDESIGN's removal argument](../l3-boundary-queries/game.md#two-distributions-for-suppressing-free-checks) at `ebb14f03a1bfdd079ee1080564ae5ce9d4917a7e`. On the left a positive test of size $`2^{\gamma P/3}`$ rejecting all failures accepts at most $`2^{-\gamma P/4}`$ of the law. Repeatedly delete at least this fraction of remaining successes if possible. Exhaustion would give a correct OR of $`O(P2^{\gamma P/4})`$ such circuits below the lower price. Use the uniform law on a nonempty remainder. Use the dual AND deletion on the right.

For a filter of item 3, replace each extra increasing helper by its positive minimal terms. The resulting size is at most $`2^{\gamma P/3}`$ eventually for small enough $\eta$. For a filter rejecting $Y$, fix a failed right control and set all data and padding to the top. Every failed left word forces rejection. For a filter accepting $X$, fix a successful left control and set all data and padding to the bottom. Every successful right word forces acceptance. Union bound the exceptions over the bank. Monotonicity gives simultaneous deferral everywhere else for **all** data and padding. This argument uses the full permission cube before imposing any compensating count. Conditioning on deferral is unnecessary.

### The sweep

Choose $C$ large enough that the price on each small piece exceeds $`P^{a+15}`$ for all large orders. By [the hard single-piece laws](../../reports/2026-12-29-014629-two-laws.md#hard-laws-on-a-single-piece), there are laws on coherent rows and failing columns whose acceptance difference in this direction is at most $`P^{-2}`$ for every positive test of size $`P^a`$. Indeed, otherwise finite minimax gives a mixture whose minimum row acceptance exceeds its maximum column acceptance by more than $`P^{-2}`$. Sample $`4(P+1)P^4`$ independent tests and threshold midway. The elementary Bernoulli tail bound there and union over at most $`2^P`$ words fix a successful list. The tests and quadratic count fit below the price.

Start all small pieces at the top. Replace them successively by independent rows of these laws. Choose a uniform step. Write $S$ for its post-step word and $T'$ for the corresponding pre-step word with the fresh piece instead changed to an independent failing column. In particular changing that piece never changes the compensating padding in $I$.

For the moment let $`Q^+,Q^-`$ be any two laws on success and failure of $Q$, independent of the sweep and controls. Use the same control laws and padding rule everywhere. Set

```math
 \mu=(S,Q^+),\qquad
 \nu_s=(T',Q^+),\qquad \nu_p=(S,Q^-),\qquad
 \nu=(\nu_s+\nu_p)/2 . \qquad (3)
```

The notation includes all exterior data. Equation (2) proves both memberships. Conditional on the exterior and past, the positive-minus-failure difference for $A$ is at most $`P^{-2}`$. At failure the value of $B$ is at most its pre-step value by monotonicity. Thus the difference for $D$ at the step is at most $`P^{-2}`$ plus the expected drop of $B$ on the positive path. These drops sum to at most one. Hence

```math
 \Phi(D)=\mu D-\nu_sD-\nu_pD\le\mu D-\nu_s D\le P^{-2}+1/h. \qquad (4)
```

Here $`\mu D`$ denotes its expectation. This part is the supervisor's sweep, independently suggested by the two-law test. It does not itself beat the lower comparison.

## A physical pair escaping the cut restriction

This works for **any** choice of $`Q^+,Q^-`$ just made. Let $J$ be the set of small-piece permission ports, with $`|J|=O(P)`$. Take $`w=\lfloor d\ell\rfloor`$ with sufficiently small fixed $`d\gt0`$, and a most populated bin $`[j,j+w)`$ of $`|x_J|`$ under $\mu$, among consecutive bins starting at zero. Write $K$ for the AND of all fixed one ports, including exterior zero stars. Build

```math
 \begin{aligned}
 B&=[|x_I|\ge R+1]\lor[|x_J|\ge j+w],\\[0pt]
 A&= B\lor\big(K\land[|x_I|\ge R]\land[|x_J|\ge j]
       \land(\widehat C_R\lor(\widehat C_L\land\widehat Q
                  \land\bigwedge_i\widehat D_i))\big). \qquad (5)
 \end{aligned}
```

On the exact group count $R$, implement each large task by ordinary binary elimination on its coefficient equations with signs pushed to the literals. At a negative permission literal $i$ supply $`[|x_{I\setminus\{i\}}|\ge R]`$. Thus both rails are correct on the entire relevant layer. The three ordinary circuits with both rails cost $`O(P^3)`$ gates, and all omitted counts by separate prefix tables also cost $`O(P^3)`$. No negative literal is taken from a free input.

On the selected bin for $J$ use the [single-bin clipping calculation](../../reports/2026-12-29-013129-game.md#why-changing-the-sweep-alone-cannot-improve-this-test) at `50c4c316df3d81fbb0cbc62e5b0a60cdf82dd815`. Each increasing $`D_i`$ is on at most $`H\ell`$ raw inputs at constant $H$, with a signed implementation of size $`O(\ell^3)`$. Choose $d$ so $`d\log_2(eH/d)\lt 1/2`$ and $`d\lt H/2`$. Each local cut of local count plus $`wD_i`$ uses at most $`P^{1/2}`$ cleared sets eventually, with polynomial in $\ell$ cost per state. Compute the other $J$-count cuts at $`O(P^2)`$ cost per piece and OR over splits for the sum cut at $`j+w`$. This gives $`\widehat D_i=D_i`$ throughout the selected bin. Including all guards and all pieces, (5) costs $`O(P^3)`$ positive gates even counting both circuits separately.

Every hit on any word has both counts in range and all fixed ones present. Restore the pins, keep the permissions and drop optional padding. This gives a successful installation word below the word, hence it belongs to $U$. In particular the score has no negative penalty even outside the layouts. On $\mu$ the exact count always holds and the winning bin has mass at least $`1/(1+\lfloor |J|/w\rfloor)=\Omega_a(\ell/P)`$. The veto is a physical disjunction of two actual overflows. The choice of two counts exploits the laws. No analogous concentration of a complete hard subsystem has been proved for arbitrary laws.

[The parity data and the second inequality](cuts.md) specify the remaining choice in (3). [TwoLaws.lean](TwoLaws.lean) checks the indicator and mixture arithmetic. All placement, size, probability and asymptotic statements here are hand arguments. These are structural deductions, with no new independent review or priority claim.
