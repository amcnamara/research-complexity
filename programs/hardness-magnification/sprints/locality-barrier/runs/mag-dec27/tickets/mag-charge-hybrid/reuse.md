# When feedback still costs the full order

Continue in the [hybrid model](sampling.md#model) with $`S\le(3-\delta)N`$. Cut the incoming wires to queries and treat their outputs as formal sources. For an ordinary gate $v$ let $`a(v)`$ be the number of distinct raw rows reaching it and $`b(v)`$ the number of designated observations it reaches. Reachability includes the vertex itself. These numbers are **hypotheses on paths**, never gate charges.

**Candidate.** Either of the following conditions suffices for $`Q=\Omega(H)`$ with free fan-out and arbitrary query topology.

1. For every answer string, constant propagation and simplification leave at most $`(2-\epsilon)N`$ ordinary binary gates, for some fixed $`\epsilon\gt0`$.
2. After optionally treating a further $`o(H)`$ ordinary signals as formal sources, for every $`\epsilon\gt0`$ some fixed $C$ suffices so that eventually all but $`\epsilon N`$ ordinary gates satisfy

```math
a(v)\le C n^2\quad\text{or}\quad b(v)\le C .
\qquad (9)
```

For instance $`\sum_v a(v)=O(Nn^2)`$ suffices by counting. Another example allows every gate on an unbranched tail to see arbitrarily many raws, with the other gates each seeing at most a constant times $n^2$ raws. The conditions allow linear reuse and arbitrary feedback from query answers.

### 1. A different small circuit after each fixing

Apply [the matching argument](../mag-charge-monotone/oracle.md#a-matching-and-a-common-restriction) at `585c9bfd025500feb349bab56011342729926efd` in each fixed circuit, with **all** $N$ sources eligible. For completeness, if the matching leaves at least $`\epsilon N/4`$ unmatched, use one leaf from each tree without a stub or direct observation. Otherwise remove the opposite pin of each matched gate. A gate with only one remaining pin merges no undirected components of raw inputs. There are at least $`N+M-(2-\epsilon)N-d\ge \epsilon N/2`$ components with a raw input and no observation for all large $n$, where $M$ is matching size. All but at most $`\epsilon N/4`$ of these have at most $`\lceil4/\epsilon\rceil`$ removed wires with tail there. Take one target per such component. Force the controllers of those wires outside its singleton unit. [Restarting](pairs.md#restore-all-ordinary-gates) proves invisibility even if its own gate was on the list.

Each raw input serves at most once as a target and at most once as a controller, by the matching. Each support therefore meets at most $`1+\lceil4/\epsilon\rceil`$ others. Greedy packing gives linearly many disjoint restrictions. [Transfer (1)](sampling.md) now proves the assertion. As a concrete feedback case, if $`(1-\delta+\epsilon)N`$ distinct paid gates each take a query answer directly, all these gates simplify after fixing. This suffices even if one answer drives them all. Counting two pins of the same gate twice here would be invalid.

### 2. Obtain many local tests before placing changes

We first prove a statement **without (9)**. A cheap blockwise background can be fixed together with $`\Omega_\delta(N)`$ disjoint units, each with one or two raw sources. All sources outside the units stay at the background. For each fixed answer vector at least one single flip per unit is invisible on that background. More precisely, singletons cannot affect any observation. Each pair has an ordinary intercept. Every differing path from the pair to an observation must pass through that intercept, and one single flip does not change the intercept. The choice of flip may depend on earlier signals. Further, if the intercepts of a subfamily cannot be reached from other units in that subfamily, these choices in the subfamily work simultaneously for any subset of the flips. The rest of the proof uses this last condition only on the sparsely sampled positions.

Detach any optional signals as in condition 2, including their true values in the answer vector. Push signs to pins and simplify binary gates with repeated predecessors. Work with at most $`(3-\delta)N`$ binary gates. To prove the local statement we start with fully independent fair bits at the raw inputs as a tentative background, then justify bounded independence by **locality of the tests**. It would be incorrect to set an arbitrary subset of eliminated variables to zero and then overwrite them by a fresh cheap coloring.

#### Bounded local changes

Take $`\sigma=\delta/10^6`$. Split every driver of more than $`10/\sigma`$ outgoing pins, including terminal uses, into a new terminal fed by the driver and separate formal copies for each use. The total number of new terminals is at most $`\sigma N`$ by the incoming pin count. Formal sources with no terminal needed, such as detached answers, may always be copied. Disregard equalities between the copies for graph analysis. In the actual circuit they carry the corresponding true values. Rejoining the terminals to the copies preserves acyclicity. The resulting graph for local work has bounded undirected degree.

A round makes the following proposals. Use fixed vertex labels to resolve choices.

* For each gate with repeated predecessor, propose eliminating the gate by the identity, negation or a constant.
* For each surviving raw with at least three distinct direct binary gates with distinct pins, propose restricting it to its own background bit and eliminating three such gates.
* Also allow a raw with two such uses with opposite forcing bits, each driving a binary gate other than these two, to be restricted. Propose its two uses and one such successor per use, possibly the same successor. Both uses simplify. At least one has been forced, so its proposed successor also simplifies. Give each raw at most one proposal.

Proposals touch at most four gates. A gate occurs in at most seven proposals, since direct uses involve at most two raws and any immediate predecessor in turn involves at most two. Activate proposals independently with probability one half. Keep an activated proposal only if no other activated proposal overlaps its gates or includes an immediate **predecessor** of one of its gates. Thus no two retained gate sets overlap or have an edge between them. Each proposal survives with probability bounded below by an absolute constant $`c_0\gt0`$, since the number of possible blockers is at most $`12\cdot7`$. This bound does not depend on outdegree.

Read only the retained proposals' raw values and do the indicated simplifications simultaneously. Replace every other use of each restricted raw by its background bit. Keep unrequested constant simplifications for later, treating constants as source pins. Even two proposals reading raws that occur at the same gate cause no problem, since substituting an extra constant preserves the simplification. Restricting a raw never depends on the value it has. The number of gates goes down by at least three per restricted raw and at least one per retained proposal. A shortcut within one round traverses only a bounded number of old edges by nonadjacency of the gate sets. New constants may always be copied by use. For any fixed number of rounds the maximum degree and the radius of the original neighborhood needed for any current local inspection are bounded by constants depending only on the round count and $`\delta`$. This follows by induction. Each round only inspects incident gates, their immediate neighbors and competing proposals in bounded radius, then replaces wires by bounded paths. The degree bound need not be uniform over all round counts.

Stop just before a uniformly selected round among the first $`R=\lceil3/(c_0\sigma)\rceil`$, independently of all choices. The expected number of proposals then is at most $`\sigma N`$. Indeed the sum of expected retained counts over the $R$ rounds is at most $3N$. At stopping, exclude raws still making a proposal from eligibility. For any remaining repeated gate, add a terminal for its predecessor, and use a fresh formal source for the gate's value, determined by that terminal. If several are consecutive, take the terminals on the correspondingly substituted predecessors. These changes do not identify any formerly distinct pins and create no extra successors for a raw. In particular every eligible raw has at most two direct binary uses. If it has two with opposite forcing values these cannot both drive binary gates outside the two.

#### A matching and path witnesses visible locally

Use the undirected multigraph on eligible raws from [the matching proof](pairs.md#cut-one-wire-per-matched-gate). It has maximum degree two, counting stubs. Independently exclude each eligible raw with probability $`\sigma`$. For the remaining graph exclude also the components of size greater than a constant $r_0$ chosen so that the expected number of these additional exclusions is at most $`\sigma N`$. For a specified raw to belong to such a component requires a run of at least $`\lfloor r_0/2\rfloor`$ surviving vertices in one of two directions on a path or cycle, of probability at most $`2(1-\sigma)^{\lfloor r_0/2\rfloor}`$. Excluded raws stay fixed. Gates with just one eligible raw input are stubs. Match maximally in **cardinality** in each remaining component and then minimize the sum of matched gate indices in topological order. Both component-size tests and matching now use only bounded neighborhoods. Preserve the original topological order on surviving ordinary gates.

Write $a$ for the number of restricted raws, $e$ for all exclusions after restriction, $A=N-a-e$ and $S'$ for remaining binary gates. Then

```math
S'\le 3(N-a)-\delta N=3A-\delta N+3e .
```

Use the marking argument in [the graph proof](pairs.md#tracking-unobserved-paths), but give **every vertex** one label in addition to separate labels for the removed pins of matched gates. There are $O(N)$ such labels, including copied formal pins as each has a use. Choose a constant marking probability $p$ small enough that the expected number of new terminals is at most $`\sigma N`$. Choose $K$ in (5) to make the expected number of bad raws at most $`\sigma N`$. Write $D$ for the total number of terminals including original observations, copies' drivers, repeated-gate replacements and marks. The expected value of $e+D$ plus the number of bad raws is at most $`7\sigma N+d`$. With probability at least one half their sum is at most $`\delta N/64`$ for large $n$.

On this event, if $`A-M\ge\delta N/8`$ use the tree restrictions in components without a direct observation of an eligible raw, allowing for all $D$ terminals. Otherwise [the owner count (6)](pairs.md#a-first-branching-vertex-or-a-terminal) gives before discards at least

```math
A-\frac{S'-M}{2}-D
\ge \frac{7\delta N}{16}-\frac{3e}{2}-D
```

units. After discarding bad sources this still leaves linearly many disjoint units. The use of new labels is important. For each good paired source, the entire retained region reachable **avoiding** its intercept has at most $K$ old vertices and at most $K$ removed labels. No terminal is reachable there. For a good unused singleton, bound its whole reachable region in the same way. Each vertex reachable avoiding the intercept contributes its own omitted label, even in dead parts of the graph.

We need not compute the pruning, owners or that packing locally. Instead count **all** the following witnesses.

* In the tree case allow every leaf with its neighbor as control, or isolated raw, in a stubless tree with no direct terminal.
* Allow any singleton with the bounded region just described and no reachable terminal.
* Allow any pair and a vertex $v$ with these bounded avoiding regions, no terminal reachable avoiding $v$, and unique paths from the two sources to $v$ in the retained graph, entering through distinct predecessors. Require $v$ to be an ordinary gate with both pins retained.

These last tests require no check that $v$ reaches a terminal. A search stopped at $v$ or after $K+1$ old vertices suffices. The paths from both sources have bounded length and are visible in these searches. Every pair previously counted passes these conditions. Give each singleton or pair the external forcing prescriptions from [the restart lemma](pairs.md#restore-all-ordinary-gates). At most $2K$ external bits are required. The tree case uses its own direct forcing rule. In the split graph any varying path from a unit to any terminal must visit its intercept if present, and is impossible if absent. Rejoining the copies preserves this assertion, since a path through any copy must first reach a corresponding terminal. In particular a path to the intercept itself cannot first use a varying copy, by acyclicity.

### A common center at a merger

Fix such a pair, with raw rows $x,y$ matched to $g_x,g_y$ respectively when present. An unmatched source has no matched gate. Label the gates so $g_x$ precedes $g_y$ if both are present. With just one match call it $g_y$.

The intercept $v$ has two distinct incoming arms in the retained graph $G$, one on each source's unique path to $v$. Path uniqueness is explicit in the test. A matched gate is **live here** if on its own source's path to $v$. Any retained path from such a gate to $v$ is on that same path by uniqueness. Place the outside controls at their forcing values as in [the restoration argument](pairs.md#restore-all-ordinary-gates).

A differing signal before $v$ along a path to $v$ can enter by a restored edge only through the pair's own matched gates. Indeed follow differences from the raw pair. At any first restored edge an outside controller forces the destination. After an internal crossing restart along the controller pin, just as for a path to a terminal. Equivalently the last restored edge of any differing path to $v$ must enter a live matched gate on the arm it affects. Every bypass of the arm's retained path must therefore rejoin at that matched gate. In particular, above the matched gate along the arm, or throughout the arm in its absence, every other input to an arm gate is fixed under variation of the pair. A varying off-path input would give a second retained route after the last restart, or a forced gate would have changed.

An earlier matched gate $g_x$ can receive influence from $y$ at its removed pin only if the tail **is** $y$. A retained path of positive length from $y$ to the tail would begin at an earlier gate than $g_y$. That gate is unmatched since the retained raw pin at a matched gate belongs to its controller. Switching $y$ to this earlier gate contradicts minimality. A return from $x$ to the removed pin of $g_x$ is ruled out in the same way, including the distinct-pin condition. Before $g_x$ no restart through either own gate is possible.

If $g_x$ is live and its removed pin is $y$, then $y$ uses both its available successors. Consequently $g_y$ is live too, since only its matched pin remains in $G$. Both gates have an outgoing binary use toward the merger, distinct from each other. Their forcing values of $y$ must coincide by the simplification rule. Set $y$ to that value. Varying $x$ then has no effect at $v$, whatever the bit at $x$.

In every other case the $x$ arm consists, as far as dependence on the pair is concerned, of a chain of signed AND or OR operations starting at $x$ with fixed other inputs. Even an earlier matched gate off that arm can only contribute to the $y$ arm via $g_y$. The $x$ arm is constant or passes $x$ with a **fixed sign**. Prescribe the value of $x$ making that sign force the merger when the arm passes. If $g_y$ is live set $y$ to force $g_y$. Otherwise prescribe either bit at $y$. When the $x$ arm passes, changing $y$ cannot affect the merger with $x$ as prescribed. When it is constant, changing $x$ cannot affect the merger, since any influence on the other arm would have to enter via $g_y$, which is absent from it or forced. This proves the promised center property, allowing arbitrary dependence of the controlling input of $g_y$ on the pair when it is unforced.

### Put the background in the projections

For fully independent initial bits, condition on all random choices other than the raw bits and on the sequence of restricted raws and their values. All unrestricted bits remain independent fair bits. The choices to restrict depend only on previously read bits. The graph, matching, marks and the list of candidate witnesses and their prescribed bits are now fixed. Each candidate passes its outside and center prescriptions with probability at least $`2^{-(2K+2)}`$, enlarging $K$ to at least one. Hence in expectation linearly many candidates pass.

For fixed auxiliary random choices, whether a specified witness is present and passes reads only raw bits in a bounded neighborhood in the initially split graph. Proposal and stopping tests, component truncation, earliest matching, bounded searches and the signs on the two paths all have bounded radius. We do **not** condition on the global good-count event when testing a witness. The count used here sums these local indicators even when the global count is poor. The initial degree bound now gives an absolute $`k=k(\delta)`$ bounding the number of bits in each neighborhood. Random choices in local steps can be preassigned to each possible local identifier and round. Bounded independence of order $k$ thus gives **the same expectation**. This use of locality avoids conditioning the bounded-independent distribution on a long restriction history.

In each block independently use a polynomial of degree below $k$ over the binary field of size $B$, taking one fixed binary component. This gives the required independence on all rows and costs $`O_\delta(m^2)`$ gates per local witness by schoolbook arithmetic. Some such background and auxiliary choices have linearly many passing tests. Each raw belongs to only boundedly many candidate supports, since all members, controls and identifiers are within bounded distance in the split graph, of bounded degree. Greedy selection gives $`\gamma N`$ or more disjoint passing witnesses with $`\gamma=\gamma(\delta)\gt0`$. Freeze every raw outside their sources to the chosen background. Keep the eliminated values unchanged. This finishes the common-center assertion, with the simultaneous part made explicit next.

### 3. Sample and account for interference

Each gate occurs as intercept in boundedly many selected witnesses, by locality. Apply (9) with $`\epsilon`$ small enough that at most half the witnesses have exceptional intercepts. Keep a linear number all of one type, either those without intercept or those with $`a(v)\le Cn^2`$, together called the first type, or those with $`b(v)\le C`$, called the second. Use $`\gamma N`$ for the reduced lower bound on their count, changing the constant. Here the counts for $v$ refer to its original vertex **before** splitting high fan-out and making the local changes, after the optional detachments.

Freeze all nontarget rows, including the prescribed controls. For each fixed vector of answers and optional bits, evaluate on the common background. Choose one hidden source per kept witness at this evaluation. It is important that sampling comes **after** this choice.

Use the walk part of [the sampling construction](sampling.md#visiting-the-targets), with its bin lookup and independent data bits, now **without colors**. First independently permute each block's suffixes by a uniform invertible affine permutation. Visit one raw position per layer of the permuted block by the specified walk. Keep each visit independently with probability $`\theta\in(0,1]`$ chosen below. Toggle the background by a stored data bit at each kept visit to a source, fixing all unused data to zero. This thinning needs no inner computation. The permutation, center and final XOR cost $`O_\delta(m^2)`$ extra gates per block. Choose the bin coefficient small enough that all resulting words are projected, including words with any subset of data bits fixed.

Conditional on any permutations, for each fixed answer vector the hidden sources have density at least $`\gamma`$. The dense-layer calculation (3) and the binomial lower-tail bound for the independent thinning give at least $`\beta\theta H`$ kept hidden visits except with probability $`\exp(-\Omega_\delta(\theta H))`$ for a fixed $`\beta\gt0`$ independent of $`\theta`$. This holds simultaneously for all answer vectors with probability tending to one if $Q$ is sufficiently small compared with $`\theta H`$, absorbing $`o(H)`$ optional bits. We use only finitely many positive constants for $`\theta`$.

Conversely condition just on the walk positions **in permuted coordinates**. The fraction visited per block before thinning is $`Jr/B=\Theta(1/n^2)`$ in the notation of the sampling proof. Pairwise uniformity without replacement of the affine permutation within a block and independence between blocks show that any two specified distinct positions are both kept with probability at most $`(c_1\theta/n^2)^2`$ for an absolute $c_1$ after fixing the bin coefficient and block scale.

#### First type, few incoming sources

Join the two members of each pair. Also join every two sources in distinct units whenever a member of either unit can reach the other's intercept in the original graph after detachments. There are $`O_\delta((1+C)Nn^2)`$ edges by the ancestor bound. Discard both ends of every edge with both ends kept. Expected discards are $`O_{\delta,C}(\theta^2 H)`$. Choose $`\theta`$ small enough to make this at most $`\beta\theta H/8`$.

On the remaining data cube change only sampled hidden bits, leaving arbitrary common values on the other sampled sources. Each altered pair's intercept keeps its background value because no other sampled unit can reach it and its own partner was not sampled. A differing observation would now contradict the respective unit barrier. For a tree leaf its unique gate is forced, and for other singletons there is no route. Thus, given the answer vector, the hidden bits do not affect the observations.

#### Second type, few outgoing observations

Restore the connections to formal copies, remove the temporary terminals and leave all prescribed controller gates at their forced constants. In this graph **every path** from a selected pair to an original observation must go through the pair's intercept. Indeed the [restart proof](pairs.md#restore-all-ordinary-gates) only needs a path that does not use a forced destination. For rejoined copies, first apply it to the segment before the first such copy. Simplifications give only shortcuts. Hence each selected source reaches at most $C$ observations. Write $k_j$ for the count of selected sources reaching observation $j$ in this graph. Then $`\sum_j k_j\le CN`$.

For observation $j$, pay one extra bit for its output if $`c_1\theta k_j/n^2\ge1`$. Otherwise discard both endpoints of every pair of its reaching sources for which both were sampled. This includes members of the same unit if they can both reach that observation. In expectation the sum of paid bits and discarded positions is at most

```math
\sum_j \min\{1,(c_1\theta k_j/n^2)^2\} .
```

This uses $`2\binom{k_j}{2}\le k_j^2`$ below threshold. No need to discard a source twice. Each unpaid observation now has at most one sampled source in its entire ancestry. With answers given, it is therefore constant or depends only on that source. When that source is hidden its single-flip test at the common background proves constancy, with all other sampled bits arbitrary.

One common constant density works. For $`z\ge0`$,

```math
\sum_{\theta=1,1/2,1/4,\ldots}
  \theta^{-1}\min\{1,(\theta z)^2\}\le4z.
```

Split where $`\theta z`$ falls below one and sum the two geometric series. Summing the normalized expected cost over these choices of density gives at most $`4c_1 CN/n^2=O_C(H)`$. Thus among a sufficiently long **constant** initial list some $`\theta`$ makes the expected cost at most $`\beta\theta H/8`$, uniformly for every sufficiently large size. Using only one density without adjusting to the multiplicities could put every output near the threshold.

#### Image count

In either case, with positive probability the simultaneous sampling test holds and the sum of paid bits and discards is at most $`\beta\theta H/2`$, by Markov's inequality. Use that sample. If the final cube has $P$ dimensions, the image at each fixed answer vector has size at most $`2^{P-\beta\theta H/2}`$, counting even the paid observations. Taking the union and using recovery gives $`Q+o(H)\ge\beta\theta H/2`$ as in (1). This proves condition 2.

### Consequence for a possible saving

For $`Q=o(H)`$, after **every** extra cut of $`o(H)`$ signals the graph would need linearly many gates simultaneously reaching more than constantly many observations and reached from more than a constant times $n^2$ raw rows. More precisely, the proof only needs a linear subfamily of either type among the disjoint witnesses. Thus apart from $`o(N)`$ selected pairs for each fixed $C$, their intercepts would have to fail both tests in (9). This gives a uniform positive fraction of $N$ distinct such gates for every fixed $C$ eventually. This is a path condition. There can be many such paths at linear size. The unresolved step is controlling a succession of hidden choices that may change when earlier sampled bits are varied.

Compare the [supervisor's shared ancestor test](../../reports/2026-12-27-085444-reuse.md) at `9595e720bf8442041afebf4a21374a16e0298b76`. That test is for arbitrary binary gates near $2N$ and bounds ancestry only at shared gates. Here we use forcing in the De Morgan basis and count also unshared gates with many observation descendants. A long chain feeding one highly shared result can have large counts in both directions at all its unshared gates. One may cut a few such results under the optional-bit allowance, but the two hypotheses are different.
