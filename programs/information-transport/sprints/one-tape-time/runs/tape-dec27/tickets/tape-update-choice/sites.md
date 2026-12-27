# The cost that fresh randomness still has to pay

**UPDATE · candidate theorem.** In the [query model](choice.md#setting-and-quantitative-answer), let the common preparation itself have any distribution depending on the array. Draw it before seeing the query. The transition table stays fixed and the local coins are fresh and independent of the preparation. Probabilities on a query include both sources. Allow almost sure halting and error at most $`1/3`$ on each input.

On a path mark a work position the first time either of the following happens there.

* The work symbol actually changes.
* The two possible actions on the scanned state and symbols differ, **even if the default action is taken**. Call this a choice site.

Let $J$ count the union, including restored symbols and counting a position only once. If $C$ counts distinct choice sites and $B$ counts all genuine binary choice opportunities then

```math
\max(E,C)\le J\le E+C\le E+B .
```

Unused tosses with identical actions have no effect. In particular, tosses at one marked cell can continue for an arbitrarily long time at unit cost in $J$.

## Uniform bound

Fix a machine with $Q$ states, including terminal states, and put $`c=6Q+2`$. Let $`r=\lceil2^{3d/4}\rceil`$ and $`u=\lfloor2^{d/(2c)}\rfloor`$. For all sufficiently large $d$, outside a set of uniform arrays of probability at most $`2^{-dr/2}`$, **every** preparation law with the stated error guarantee has, on all but a fraction less than $`2^{-d/4}`$ of the addresses,

```math
\Pr[\text{accept and }J\le u\mid i,A[i]]
\ \le\ 1/3+2^{1-d/16}.
\qquad (1)
```

The array is fixed in this conditional probability. Each preparation law may favor different addresses. Only the soundness bound on **negative** queries is used in (1). Since positives are accepted with probability at least $`2/3`$, their accepting paths above budget have mass at least $`1/3-2^{1-d/16}`$ on the same addresses. All costs are measured on the path giving the single answer.

Consequences on these addresses include the following.

* With random preparation and deterministic execution, $`J=E`$. Thus (1) gives precisely the proposed edit bound in this regime, allowing wrong answers. The same holds with an edit budget $`u-b`$ if local choices use at most $b$ sites, or for the **joint** event $`E\le u-b`$ and $`B\le b`$ without any global choice limit.
* If at most $`u/2`$ cells change on all paths, then with probability at least $`1/3-2^{1-d/16}`$ a positive is accepted with more than $`u/2`$ distinct choice sites. This implies an exponential expected number of actual opportunities and work moves, since unit motion must visit all those sites.
* For each sufficiently large fixed state allowance $Q$, the best possible exponential rate of the choice budget under a linear edit bound is of order $`1/Q`$. The lower rate is at least $`1/(2(6Q+2))`$ for fixed machines. In the [construction](choice.md#local-implementation-and-the-state-budget) choose $k$ a small enough fixed multiple of $Q$, rounded down, so the table fits. Even the **worst-case total** number of choice opportunities then has upper rate $`13/k`$. The alphabet can be a common fixed finite one. Take $d$ large after fixing the control. Rates here refer to the base-two logarithm of the resource divided by $d$.

## One description before all queries and all future coins

First fix a preparation, a suffix length $n$ and an integer budget $u$. Use the [frozen graph and finite covering argument](../tape-update-address/address.md#a-common-finite-set-of-positions) from `6b522e2256723c9a8259acf6d72de4d7b1247a57`, with the following modification. For each position, state and current letter including the permanent end marker, follow the original tape while there is no change, consumption, halt **or genuine choice**. Stop **before** the first such event. Add a jump to that site if it exists. Also include unit edges. The silent walk is deterministic. A crossing jump, after first reaching the neighbor across a cut, has at most $`3Q`$ possible destinations per direction. Unit edges add at most one more per direction. Outdegree is at most $`D=3Q+2`$.

Every path of cost at most $u$ has all its event sites in the same ball of radius $`R=2(n+u+1)`$ from the initial head. To see this, retain all steps scanning a previously marked site and all event steps. For a retained step at a fresh position, pay one of at most $u$ first marks, $n$ actual bit consumptions or one answer. Between consecutive retained steps at most a unit edge on departure and one jump are needed to reach the next fresh event, since the intervening unmarked scans agree with the frozen deterministic walk. Use the actual arriving state and input letter after departure. Revisiting any marked position inherits its first bound regardless of the outcomes or number of intervening tosses. This induction applies separately to every path with the graph fixed before **any** outcomes. In particular, a branching transition that consumes no bit and leaves the symbol unchanged must still be retained.

For clarity the ball size is at most $`P_c(R)`$, with

```math
P_0(R)=1,\qquad P_{j+1}(R)=(2R+1)(1+(D+1)P_j(R)).
```

In a shortest-path tree the crossing edges at each cut have distinct children and hence number at most $c$. Remove the path between the spatial extremes. It has at most $`2R+1`$ vertices, crosses every cut and leaves at most $`(D+1)(2R+1)`$ components of no larger diameter and strictly smaller cut cap. This gives the recurrence. The previous [Lean common-set theorem](../tape-update-address/Address.lean) accepts this interpretation of marks. Its `edit` step records a first marked position without requiring that its symbol changed, and `old` permits any subsequent unit move there.

Describe the ball sites in spatial order with their symbols, starting head flag and starting state. Store the behavior of each untouched gap, including both rays, by entry side, arriving state and current letter. Return the side and state on next reaching a listed site, or abort on an interior event or infinite stall. A choice inside a gap is an abort even if one branch could have silently returned. The table stops before inspecting the listed destination. Empty gaps cross directly. By [the previous coding calculation](../tape-update-address/address.md#erasing-the-distances), for $`b(v)=\lceil\log_2 v\rceil`$ use at most

```math
L=L_M(n,u)=
(2+b(G)+b(Q)+6Q\,b(2Q+1))(P_c(R)+1)
=O_M((n+u+1)^c)
```

bits, with $G$ work symbols. No coordinates, time limits or coin strings are stored.

Simulate on listed sites using their actual transition probabilities. Keep permanent mark flags and abort on first exceeding budget. **Do not abort merely on a repeated configuration.** A random walk can return many times and eventually halt. Define the decoded number for a suffix to be the increasing limit of the acceptance mass through finitely many simulated steps. Equivalently sum the products of branch probabilities on the disjoint finite first-acceptance histories. The description determines this number even if some trajectories are infinite.

Every completed excursion is deterministic, event-free and unchanged, so the decoder assigns the correct mass to each finite simulated acceptance of a realized description. Every actual finite acceptance within budget projects to such a history by coverage. Thus for fixed $`M,n,u`$ there are at most $`2^L`$ different functions giving the probability of acceptance within budget on **all** suffixes, before mixing preparations. This does not fix a chronological stream of answers and then treat its index as finite control.

## Mixing arbitrary initial tapes, including erroneous ones

Write $`m=2^d`$. More generally suppose at these lengths there are at most $`2^L`$ profiles of acceptance within a budget for single preparations. Each is a vector in $`[0,1]^{m^2}`$. Let $f$ be any mixture of them. For the application $`L=L_M(2d,u)`$, and for every incorrect pair $`f(i,z)\le\alpha=1/3`$ since the budgeted event is a subset of acceptance. Individual components need not satisfy this inequality.

For $`\eta\gt0`$, put

```math
T=\left\lceil\frac{\ln(4m^2)}{2\eta^2}\right\rceil .
```

There is an ordered list of $T$ profiles, with repetitions allowed, whose mean $g$ differs from $f$ by at most $`\eta`$ simultaneously on all inputs. Sample independently from the mixing law. For each coordinate the probability of a deviation larger than $`\eta`$ is at most $`2\exp(-2T\eta^2)`$. Indeed for a variable in the unit interval the logarithm of its centered moment generating function has value and first derivative zero at zero, and second derivative at most $`1/4`$, the variance bound under exponential tilting. Multiply these bounds for independent draws and apply Markov's inequality at $`\pm4\eta`$. Union over the $`m^2`$ coordinates gives failure probability at most half. This sampling is an existence proof, with no extra head, random advice reader or list supplied to the machine.

For a fixed list, declare a pair if $`g(i,z)\gt\alpha+\eta`$. With a successful approximation there are no wrong declared pairs, and every address with $`f(i,A[i])\gt\alpha+2\eta`$ is declared. Discard lists declaring two different replies at one address. For each remaining list declaring at least $r$ addresses, its chance of matching the array is at most $`2^{-dr}`$ since it fixes $r$ specific rows. There is no charge for selecting the addresses again. We have proved

```math
\Pr_A\left[
\begin{array}{c}
\exists f\text{ in the mixture class, sound on wrong pairs,}\\[0pt]
|\{i:f(i,A[i])\gt\alpha+2\eta\}|\ge r
\end{array}
\right]\ \le\ 2^{TL-dr}.
\qquad (2)
```

For a single preparation use its exact profile and threshold $`\alpha`$ instead, with $`T=1`$ and zero approximation loss. No discretization of very small branch probabilities is needed. The family of profiles is fixed before drawing the array, even though the particular tape, law and approximating list may be chosen afterwards.

In (2) take $`\eta=2^{-d/16}`$ and the budgets in (1). Then $`T=O(d\,2^{d/8})`$, $`L=O_M(2^{d/2})`$, and eventually $`TL\le dr/2`$. Also $`(r-1)/m\lt 2^{-d/4}`$. This proves (1).

## Tightness and controls

**Error floor.** With probability $`1/3`$ initially choose a preparation that accepts everything, otherwise choose an exact deterministic one. The latter can save the address and scan the prepared records comparing each number by ordinary shuttles, spending new marks as needed. This has worst-case error $`1/3`$ and cheap accepting probability at least $`1/3`$ on all positives. Even with a single deterministic preparation the mixture can be implemented by pairs of fair coins at the initial cell. Repeat on one of the four pairs, always accept on one other pair and use exact comparison on the remaining two. This halts almost surely and uses only one choice site.

**Sound nondeterminism.** Place the literal pairs $`i\,A[i]`$ in order. At each record, with input paused, either continue or select that record and compare the whole suffix with it. Reject at the end if none was selected. All branches halt, every accepting path is sound, and there are no edits. The branch reaching record number $j$ in one-based order may have passed $`j-1`$ earlier **choice opportunities** by continuing. Charging just the single departure from the default action would miss this cost. Giving this scan fair choices in order does not give large acceptance probability to late records. The [weighted scan](choice.md#how-a-scan-selects-a-physical-divider) uses repetitions and moving interval boundaries to achieve high probability.

**Free lookup.** A nonuniform trie with free state transitions can decide the entire query without changing cells. A random-access array can be read with an address buffer and column counter of $`O(d)`$ bits. These models lack the one-head crossing constraint. Choosing a random initial tape also does not simulate a separate sequential stream of fresh actions at unboundedly many locations for free.

**Why the query timing matters.** The preparation distribution is common to all suffixes. For a single favored query one can always place its record first and fall back elsewhere. The conclusion is uniform over laws on typical arrays, with most addresses taken *inside* each law. No simultaneous hard address across all preparations is asserted.
