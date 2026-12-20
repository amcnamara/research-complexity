# Learning when two observers can share a record

**VALUE · j20-value-overlap · 20 December 2026 · starting `ee03ad1b4`.** Under the fixed-bias task of [`03654920b`](j20-value-total-interleaved.md), allow an arbitrary public assignment of independent records. Each observer sees $n$ records. Each record goes to one observer or is shared by two. Each pair shares at most one. The sharing graph has observers as vertices and a distinct shared record on each edge. With $`H=\log_2 J=\Theta_d(n\log n)`$ for the $J$ possible hidden parameters, the following lower bounds hold for total reply bits.

```math
\begin{aligned}
\text{forests} &\qquad \Omega_d(nH),\\[0pt]
\text{shared components with at most } H/32\text{ edges each}
&\qquad \Omega_d(nH),\\[0pt]
\text{all simple graphs} &\qquad \Omega_d(n\sqrt H).
\end{aligned}\qquad (1)
```

The first two match forwarding, which costs $`O_d(nH)`$ on every assignment with sufficiently many distinct records. The last improves the counting bound by a diverging factor. The general dense case remains open.

## Experiment and earlier tests

Use the separated permutations of [`1779787cb` (2)–(4)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement). Each word has $`dn`$ labeled bits in blocks of fixed size $`d\ge2`$. The prefixes are known and the hidden parameter assigns the last bits. Write $U$ for uniform words and $`p_i`$ for the density of one word relative to $U$ at parameter $i$. This is one plus half the corrected parity score of the number of all-one blocks. The count law is known and there is no count readout. By the correction and correlation bounds there, for some $`a\gt0`$ and large $n$,

```math
1/4\le p_i\le2,\qquad
|\mathbb E_U (p_i-1)(p_j-1)|\le2^{-an}\quad(i\ne j).
```

The score bounds and overlaps are invariant under common relabeling. All records are independent given $i$, with the **same value** at both endpoints of a shared edge. The finite pool can be arbitrarily large. A referee with no records chooses speakers and questions for free from previous replies and independent coins. All private and shared random tapes are independent of the experiment. Arbitrary revisits are allowed. All signaling, including stopping decisions, costs reply bits.

The goal is identification with worst-parameter error at most $`1/4`$. A fit within TV $`1/16`$ with this confidence suffices by separation. Conversely a correct index specifies the law. Forward $`O_d(H)`$ distinct words using one endpoint per word and apply the comparison event fit of `1779787cb`. This uses exponential computation and gives an index of $`O_d(H)`$ bits with expected polynomial bit work for later simulation from a stored permutation and count histogram at fixed precision. Nothing here bounds computation from below. We prove vanishing average success under a uniform parameter for small enough constant multiples of the budgets in (1), also giving the lower orders in expectation by truncation.

The recorded prediction was that the full forwarding order from disjoint groups would persist. [`ee03ad1b4`](j20-value-crossover.md) changes group size and bias under disjointness. The earlier first-exception argument [`03654920b` (2)](j20-value-total-interleaved.md#charge-the-first-violation-to-the-parent-transcript) multiplies probabilities at different speakers. Here even a single duplicated fair bit makes the equal-answer probability on a specified branch twice the product. The read-twice inequality, compare [Gavinsky et al., Theorems 1.1–1.2](https://arxiv.org/pdf/1205.1478#page=2), bounds a joint probability by the square root of the product of its marginal probabilities. For independent fair replies on $B$ private bits the sum of these bounds over leaves is already $`2^{B/2}`$. This loss would leave only the counting scale.

### Local comparison used throughout

Use [`03654920b` (1),(4)](j20-value-total-interleaved.md#composing-independent-observations-within-one-group) with $`r=\lceil J^{1/4}\rceil`$, $`t=\lfloor c n\rfloor`$, $`\gamma=1-1/t`$ and $c$ sufficiently small depending only on $a$. We may decrease $c$ below. On any group of at most $`H/8`$ independent records the average likelihood over any $r$ parameters has $`L^t`$ norm at most $`A=1+2^{-\Omega_d(n)}`$ under the base product. Hence for each fixed nonnegative function $f$ of that group, except for fewer than $r$ indices,

```math
\mathbb E_i f\le A(\mathbb E_U f^{1/\gamma})^\gamma . \qquad (2)
```

Otherwise average over $r$ violators and apply Hölder. Here $`\mathbb E_i`$ and $`\mathbb E_U`$ refer to the true and base products on the indicated records.

## Forests by conditioning on one word

Fix the tapes and pad the binary reply tree to depth $B$ with deterministic answers. At any prefix, keep the touched vertices. Treat records shared with untouched vertices as private. Root each resulting tree. For a nonroot vertex $v$ fix the value $x$ of its edge to its parent. Write $`q_v(x)`$ for the base probability of all restrictions in its subtree, conditional on this word. Write $`p_{i,v}(x)`$ for the corresponding true probability. At roots omit $x$.

Apply (2) to the private words and child edges at $v$, with

```math
f=\mathbf 1_{\text{restrictions at }v}\prod_{w\text{ child of }v} q_w(X_{vw})^\gamma .
```

Then $`\mathbb E_U f^{1/\gamma}=q_v(x)`$. Union the exceptions at each vertex over at most $`2^{dn}`$ parent words. Outside $`Br2^{dn}`$ indices, induction from the leaves gives

```math
p_{i,v}(x)\le A^{|\text{subtree of }v|}q_v(x)^\gamma .
```

Indeed conditional on the incident words the child subtrees are independent and satisfy their inequalities at these very values. Multiplying at the roots bounds true prefix probability by $`A^B`$ times base prefix probability to power $`\gamma`$. The same proof permits up to $`\kappa\log_2 n`$ parallel shared words per tree edge for sufficiently small fixed $`\kappa`$, provided the total local group size stays within (2).

The roots and touched vertices may change at each prefix. Charge the first exceptional child to its regular parent. With at most $`2Br2^{dn}`$ possible exceptional indices per parent, summing over levels and adding one successful index per regular leaf bounds success by

```math
(1+2B^2r2^{dn}) A^B 2^{B/t}/J .
```

We used $`\sum q^\gamma\le 2^{B/t}`$ at every depth. This proves the first line of (1).

## Replacing one phase of records

We give a second method for graphs with cycles. A phase comprises a collection of disjoint sets of observers, called blocks for that phase. The records changed in a block are seen only by its members. Every record belongs to exactly one phase. In a single phase we change those records from the true product to the independent base product. Other records keep their current laws. At fixed values of all records outside the phase and fixed tapes, each prefix is a rectangle across blocks. This is true even when a record is shared internally.

To allow iteration, a target is a union of list tests at the final transcript. Each test names at most $`J^{1/2}`$ candidate parameters, and accepts if $i$ is among them. Its list may depend on the transcript, the tapes, all previously changed records and the remaining records incident to a specified set of vertices called its scope. The scope is determined by the transcript and tapes alone. Initially the sole test is the referee's answer with empty scope. In the applications each phase adds at most $`2B`$ tests per leaf. Thus the number $D$ of tests is polynomial. No list sees the true index as an input.

Let $P$ be the success probability of this union before the phase. We construct an enlarged target with success probability $`P'`$ after the phase. The previously changed records and the as yet unchanged records outside this phase can be held fixed **conditional on the parameter**. All local exception sets below are defined using just their values and the fixed transcript, without using the parameter.

### Ordinary phase estimate

Suppose each block contains at most $`H/8`$ current records. For each updated block restriction on a child edge take exceptions in (2) for its indicator. Also take the exceptions after fixing any set of at most $`l=\lfloor\kappa\log_2 n\rfloor`$ current words of the block to any values, applying (2) on the remaining words. The number of tests on a block is at most

```math
(1+H\,2^{dn})^{l+1},
```

so the union of their exceptional indices fits within $`J^{1/2}`$ for sufficiently small $`\kappa\gt0`$. Add this union as a list at the parent, one for each possible next answer, on every descendant leaf. Its scope is the block, since its restrictions for those fixed answers involve only records seen by that block. Untouched blocks require no tests. Padding has no exceptions.

On a path regular for $i$ each final block restriction satisfies (2) with all these choices of fixed values. For an old test consider the current records in its scope. In each block where at most $l$ are needed, fix those records. Where more are needed, fix the whole block. Assume at most $w$ records are fixed in total for this test. For any values of these records the remaining event is a rectangle or empty, since membership in the old list is decided. Apply (2) to the unpinned parts and bound the density on the fixed records by $`2^w`$. Average over their base values using concavity. Thus the probability of this regular leaf and test under the original phase law is at most

```math
2^w A^B \Pr_{\text{base phase}}(\text{same leaf and test})^\gamma .
```

If some prospective child of a regular node is exceptional for $i$, stop at that parent, whether or not that child would be taken. These first stopping nodes are disjoint for fixed outside values and $i$. Each stopped path satisfies a new test, and each stopping probability obeys the regular prefix bound without any fixed words. Summing over at most $`2^B`$ nodes or leaves for each test, then averaging by concavity over the outside values, tapes and parameter, gives

```math
P\le (D+1)2^w A^B 2^{B/t}(P')^\gamma . \qquad (3)
```

We need no assumption that the old target is independent of the current records. The additional scopes handle precisely its possible dependence.

### Dense components with few shared records

First change all private records, one block per vertex. Use (3) with $`w=0`$. Next change all shared records, one block per connected component. Old scopes are single vertices, so even fixing a whole affected component costs at most $`w=H/32`$ under the second hypothesis of (1). Now the base experiment is independent of $i$ and the union has probability at most $`D J^{-1/2}`$. Applying (3) twice proves the second line. This includes disjoint cliques of order a small constant times $`\sqrt H`$, each observer padded by private words. Counting all their private words as one independent group would exceed the local sample scale.

## Matching phases with few replies per endpoint

For dense graphs (3) would pay $`B/t`$ too many times. Here is a different estimate for changing one matching when both endpoints of every current edge give at most $`b_0=\lfloor\beta n/8\rfloor`$ bits apiece across the entire tree. Put $`\beta=\min(a/16,1/16)`$ and decrease $c$ so $`t\le\beta n/4`$. Old scopes at this stage have size at most two. We claim the replacement bound

```math
P\le 256 (P')^\gamma . \qquad (4)
```

The added lists again have size at most $`J^{1/2}`$, with at most two vertices per scope.

Fix the outside values and tapes. For a local edge restriction $E$ with $`q=U(E)\ge 2^{-\beta n}`$ take as exceptions those $i$ with $`P_i(E)\gt (1+2^{-\beta n})q`$, using $`P_i=p_i U`$ for one word. If $m$ violate, sum their centered densities and pair with the indicator. Cauchy–Schwarz gives

```math
m^2 2^{-4\beta n}\le m+m^2 2^{-an},
```

using $`|p_i-1|\le1`$. The exceptional list therefore fits. For smaller $q$ use no exceptions and just bound the local likelihood ratio by two. Add lists and stop at the first parent of a possible exception as in (3).

For any regular prefix let $R$ count edges whose current local base probability is below $`2^{-\beta n}`$. The prefix likelihood ratio is at most $`(1+2^{-\beta n})^B 2^R`$. The count increases weakly along a path. Under the base phase law, for the full leaf count,

```math
\Pr(R\ge r_0)\le \binom B{r_0}2^{(2b_0-\beta n)r_0},
\qquad \mathbb E 2^{tR}\le 1+o(1). \qquad (5)
```

To see this, use an independent scratch word for each reply time, assigning it to the current matching edge if this is its first visit and keeping it on revisits. The chosen speaker is determined before the reply. Fix $`r_0`$ times and all other scratch words. Require each chosen time to be a first visit with a rare restriction at the end. Across the surviving paths only the selected words can branch, and each can affect replies of at most two speakers. There are at most $`2^{2b_0r_0}`$ surviving leaves by contracting nonbranching nodes. On each path the selected words are independently restricted to sets of base probability below $`2^{-\beta n}`$ each. Union over the times. The moment follows by summing the resulting binomial bound since $B$ is polynomial. This argument is uniform in the finite pool size.

On a regular **leaf**, conditional on that leaf, both phase laws factor across matching edges. On each coordinate the original conditional distribution is bounded by eight times the base conditional distribution, by the two-sided word bounds. Draw the original vector first. Independently at each edge keep its word with probability $`1/8`$, and otherwise draw from the normalized difference between the base conditional and one eighth of the original conditional. The resulting vector has the base conditional law. On a successful input choose any witnessing test. At most two current words enter that test because its scope has size at most two. Keeping those words preserves success with probability at least $`1/64`$. This works even for witnesses selected after inspecting the whole vector. The **union** of tests therefore costs a factor of at most 64, independent of the number of tests.

On stopped nodes the new target is automatic, for fixed outside values and $i$. On regular leaves apply the preceding comparison. Summing the disjoint stopped nodes and remaining leaves, and using monotonicity of the count from a stopping node to its descendants, bounds conditional success by

```math
64(1+2^{-\beta n})^B\,\mathbb E_{\text{base phase}}
[2^R\mathbf 1_{\text{new target}}].
```

Hölder with (5) and averaging over the other variables give (4). In particular, even after linearly many matching phases the accumulated additive loss in negative log probability is only $`O(n)`$ apart from the discount $`\gamma`$ at each step.

## Arbitrary simple sharing graphs

Write $`K=\lceil\sqrt H\rceil`$ and suppose $`B\le c_* nK`$ with $`c_*`$ sufficiently small. We reduce to trees with few observers allowed to speak more than $`b_0`$ bits locally, then organize the phases.

### Marking speakers

Independently mark each vertex with probability $`n^{-5}`$. If a vertex has more than $`K/8`$ marked neighbors, remove the marks of all those neighbors, simultaneously using the initial marks. The remaining centers have the property that every vertex has at most $`K/8`$ center neighbors. Truncate the protocol with failure on any attempt to exceed $`b_0`$ replies by a noncenter.

For each original successful path there are at most $`B/(b_0+1)\le K/8`$ speakers exceeding this allowance. The event of marking all of them and no other vertex within graph distance two of any of them suffices to keep their marks. Its probability is at least

```math
(n^{-5})^{K/8}(1-n^{-5})^{K(1+n^2)}
=2^{-o(H)} .
```

No center is required elsewhere. Thus some fixed marking preserves at least this fraction of the original average success. A uniform $`2^{-\Omega_d(H)}`$ upper bound after truncation suffices. We keep the failure flag when padding with dummy answers.

### Order of changes

1. Greedily color the edges between noncenters into at most $`2n`$ matchings, since each edge conflicts with fewer than $`2n`$ others. Use (4) on each. Added scopes contain only the endpoints of one edge.
2. Change all private records, one block per vertex, by (3). Old scopes have size at most two and $`w\le2n`$. The new scopes are single vertices.
3. Change center-to-noncenter edges in $K$ phases of disjoint stars, each with at most $`s=\lceil4n/K\rceil`$ leaves. Arrange that stars with different centers, even across phases, have at most $l$ common leaves. The construction follows below.
4. Change all center-to-center edges in at most $K$ matchings by greedy coloring. Apply (3) with $`w\le2`$ since every scope so far contains at most two centers.

For the star arrangement, assign colors one center at a time. At that center try successive random choices for its individual incident edges to noncenters. Forbid colors already used at the noncenter and those already holding $s$ edges at the present center. At least $`K-K/8-n/s\ge K/2`$ colors are available each time. For an earlier star of size at most $s$ and a particular new color, the chance of an intersection of at least $l$ leaves is bounded by

```math
\binom s l (2/K)^l\le (2 e s/(K l))^l=n^{-\omega(1)}.
```

Indeed each specified choice has conditional probability at most $`2/K`$, and $`s/K=O(1/\log n)`$. Only $`n^2`$ earlier stars can meet the neighborhood of this center. Union over them and the $K$ colors gives a valid assignment for the present center. Fix one such assignment and continue. No simultaneous random success over the entire pool is required.

In a star phase an inherited scope from a former star may see all $s$ records at its own center. In other current stars it sees at most $l$ records apiece, with at most $s$ in total because the current leaf sets are disjoint. Thus $`w\le2s`$ suffices in (3) by fixing just the indicated values there. A scope of size at most two also satisfies this bound. The new scopes are current stars. This is why the uniformity over fixed values in (3) is needed.

### Accounting

At the end all words are independent of the parameter. With $`D\le1+2B(2n+2K+1)`$ tests the success probability is at most $`D J^{-1/2}`$. There are at most $`m=2n+2K+1`$ changes. Iterating (3) and (4), taking base-two logs and bounding each nonnegative loss by its undiscounted value, gives

```math
-\log_2 P_{\text{truncated}}
\ge \gamma^m(H/2-\log_2 D)
-O_d(n+Ks+K\log n)
-(2K+1)B/t . \qquad (6)
```

Indeed the $`A^B`$ terms are negligible, and only the ordinary phases lose the factor $`2^{B/t}`$. The discount $`\gamma^m`$ stays above a positive constant depending only on $d$. The middle loss is $`o(H)`$. Taking $`c_*`$ small enough makes the last loss smaller than half the leading term. This proves the last line of (1) after undoing the marking cost.

## Verification and limitation

[Python](j20-value-overlap.py) checks 4,096 three-vertex forest events, 3,600 targets on restricted stars, 840 conditional atom estimates and 680 unions of witnesses on an adaptive matching with revisits. [Lean](j20-value-overlap.lean) checks five scalar and finite-sum steps at trust zero with standard axioms. The earlier `j20-value-total-interleaved.py` replay passes. The probability bounds, scheduling and asymptotic proof are by hand. Independent review and priority are open.

The proof pays $`B/t`$ in each ordinary phase. A dense set of frequent speakers can require many such phases when handled with these small blocks. Even a clique of $`n+1`$ observers with all words shared exceeds the second hypothesis of (1). A proof charging the ordinary loss to each reply a bounded number of times, or a protocol exploiting the repeated local constraints to save communication, would change the unresolved comparison.
