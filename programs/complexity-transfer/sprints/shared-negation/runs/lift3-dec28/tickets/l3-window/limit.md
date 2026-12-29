# The price of a growing window when answers are used at specified exterior scores

**WINDOW · circuit · candidate.** For the [construction](proof.md) the number of answers entering the final monotone computation already forces the degree to grow. This count survives arbitrary overlap of the active sets, shared producers and arbitrary redesign of that computation within the model below. It also applies to Hamming weight on **all** ports. For every fixed gap $`g\ge5`$ and bounded active sets allowing $g$ groups the construction has the optimal exponent $g$ in this model. A pure rank combiner at size $`P^8`$ cannot handle gap nine even on one of the indicated intervals. The leading constant at gap eight is unresolved.

The restriction on the final computation matters. I give a linear gate test escaping all the hard pairs at once, and a separate way to remove the auxiliary answers if the final computation sees raw ports. Neither argument excludes a growing saving for unrestricted separators.

## What the final computation may use

Keep the supplied ordered split family, singleton charge, two full closures, zero error, fixed constants, nonuniformity and gate model of [the upper bound](proof.md#model-and-consequence). Consider either of two scores $R$.

1. Group as in that bound and take each group's affine dimension, assigning zero to the empty list.
2. Take each physical vertex as a group and count its enabled ports. The sum is ordinary Hamming weight.

For a nonempty set of allowed weights in a selected interval the selector flags are fixed. Write $`r(U)`$ for the score of a set of groups. A **slot** is an input to a monotone circuit combining the following information.

* It can read the group scores through all unary thresholds, including any increasing functions of these scores. Nonemptiness tests can also be included. Outside this list every further input to the combiner is a slot. There is one decision output.
* Each slot $i$ uses an arbitrary signal with a fixed set $`U_i`$ of at most $L$ active groups and an integer $`h_i`$ fixed for this interval. Write $`E_i=R-r(U_i)`$. On positives the signal may be relied on when $`E_i\ge h_i`$, on negatives when $`E_i\le h_i+r`$, for common integer $`r\ge0`$. On that word, **all** other slots must be replaceable independently by arbitrary bits without changing the required answer. Equivalently it suffices to replace them by zero on positives and one on negatives. This is a condition on how the slots are used. No semantic condition is imposed on the actual signals. They can even see the whole word. The same physical producer can supply many slots.
* A guarantee only at $`E_i=h_i`$ implies the condition with $`r=0`$. In particular the terminal decisions of (1) in [proof.md](proof.md#a-monotone-test-on-one-window) qualify with $`h_i=a-t`$. The threshold induction works after simultaneous arbitrary changes to all unmatched terminals. Here $L=g$ and only the score recurrence, window gates and nonemptiness remain above the cut. With raw Hamming weight the same lower argument even allows $`U_i`$ to consist of at most $L$ individual ports and $`E_i`$ to count their complement.

The slot is a wire entering the combiner, with one stated domain. If it serves several uses with the same domain, one may use just one slot. Different domains at separate uses may be counted separately. Each reaches a binary gate input or the final output, so $s$ physical gates allow at most $`2s+1`$ slots, no matter how expensive or cheap their production. Giving the signals for free would still leave this bound on a fan-in-two combiner. Slot substitutions are pointwise tests of robustness, never extra inputs to a proposed separator.

## A counting inequality

There is a constant $`c\gt0`$ such that one can use a pool of $`M\ge cP`$ candidate groups. Take any $g$ with $`1\le g\lt M`$. The test works on every interval containing ranks $`a,\ldots,a+g`$ for any $`0\le a\le M`$ in the first version and $`v\le a\le v+M`$ in the second. For $`0\le r\lt g`$ put $`p=g-r`$. Then

```math
(2s+1)\binom{L}{p}\binom{g+1}{p}\ \ge\ \binom{M}{p} . \qquad (4)
```

For whole-group omissions the factor $`\binom{g+1}{p}`$ can be replaced by $`\binom{g}{p}`$, equal to one at zero slack. The bound concerns gates in one actual implementation, with no summation over different restrictions or decisions.

**Common use.** Suppose the group observations of a positive $x$ are at most the corresponding observations of a negative $y$. Set all unprotected slots low at $x$, high at $y$. The combiner is monotone and the answers are one and zero. Some slot must therefore be protected on both, with signal one at $x$ and zero at $y$. In particular

```math
E_i(y)-E_i(x)\le r. \qquad (5)
```

Independence of the substitutions is important if a gate supplies two different domains. The proof also works with certificates specifying just enough high and low slots to force the respective outputs.

**Embedding on the fixed graph.** Take a matching of crossing edges on the grouped quotient. It has linear size. The quotient is connected, has linearly many groups of bounded size, and has bounded degree after deleting parallel edges. A maximal matching covers all remaining vertices by the closed neighborhoods of its endpoints. Take $M$ matching edges as the pool and reserve at least $M$ more for padding. For vertex weights use the original graph in this argument.

On every vertex start with just the all-zero tuple. On a chosen edge permit, at one endpoint, the extra tuple with a single one on that edge. This increases the relevant group rank by exactly one, since its boundary list gains the corresponding unit and all internal edges remain pinned. It also increases raw weight by one. Pad to the bottom score $a$ with these alternatives on reserved edges. The resulting word $x$ is positive.

For each set $T$ of $`g+1`$ pool positions choose one of its edges as a conflict. At its designated endpoint **replace** the zero tuple by that unit. On the other $g$ edges add the alternative as before. All mate endpoints remain pinned to zero. This is a negative $y$. Take slope one on the conflict edge only, with prescribed right side one at the changed endpoint alone. The difference from the public singleton charge is even and realized by flipping the common table offsets along a path from the charged vertex to the changed endpoint. Thus one shared table pair per edge covers every enabled port. The conflict group still has a singleton list. Every tested list is nonempty, all group scores weakly increase and the total rises by exactly $g$.

**Counting the requests covered by (5).** For whole groups one may fix the conflict separately from the pool, reserving one more edge initially, and add unit alternatives on any $g$-set of the $M$ positions. At least $p$ of those $g$ positions must be active in the common slot. For individual raw ports, use the $`g+1`$ construction. At least $p$ of the $`g+1`$ new unit ports must be active, since the removal of the old port inside the active set could only decrease its score gain. In both cases the request is a uniformly chosen $k$-set, for $k=g$ or $`k=g+1`$. A fixed slot has at most $`\binom{L}{p}`$ possible $p$-subsets to witness coverage. Each lies in the request with probability $`\binom{k}{p}/\binom{M}{p}`$. Summing over slots proves (4).

The argument permits an arbitrary pattern of shared gates within and below the combiner. In particular, representing a projection by a different matrix, selecting a different incoming edge, or choosing a smaller subcollection after seeing the graph cannot avoid (4) if the final computation has the stated guarantee. In contrast, [Lift2's omission bound](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/omissions.md) demanded signals ignoring specified positions on the entire cube. No such independence is used here.

## Hamming intervals, shared gates and growing widths

For the raw score the upper construction works directly on all ports. As in the [binary span extension](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget), give port $`(u,z)`$ the binary column

```math
c_u e_*+\sum_{e\ni u}e_{e,z_e}.
```

The target is $`e_*`$. The coherent columns sum to it and a covering table defines a linear functional one there and zero on all enabled columns. Use one local coordinate per column, in groups of sixteen at a vertex. The local subspace consists of coefficient vectors supported on enabled ports. Its dimension is the row weight. Requiring the linear combination to equal the target gives exactly the global equations needed for [proof.md](proof.md). The terminal slots now omit $g$ vertices. At width eight, ranks below $v$ can reject by the nonemptiness test. The $`15v+1`$ remaining ranks need at most $`P/8`$ intervals, so raw Hamming selection alone saves three at $`O(P^7)`$ on every large order. The grouped affine score gives the stronger seventeen on the **same graph**.

For either version a simple implementation without sharing the projected systems can explicitly recompute all exterior equations at each terminal. Under its exterior equality, determine every exterior equation by intersecting one list with its hyperplane and applying the exterior threshold there. Each threshold costs at most quadratic size from scratch, with a linear number per terminal index. Then use cubic signed elimination. For fixed $g$ this costs $`O_g(P^{g+3})`$ across terminals including selection shared across intervals, for $`g\ge5`$. Duplicating even the offset computations for all intervals would multiply that allowance by $`O(P)`$. The shared construction instead costs $`O_g(P^g)`$ for all intervals, including the descending equation data and ascending decisions. At fixed $g$ and $`g\le L=O_g(1)`$ equation (4) with $r=0$ gives the matching exponent.

Take $`g=\lceil\log_2\log_2 P\rceil`$ at every large order, $L=g$, $r=0$. Rank and selector gates still cost $`O(P^2)`$ with a nominal saving of $`\log_2(g+1)-O(1)`$. Even a terminal enumeration over $gd$ coordinates costs just $`2^{O_d(g)}`$ times a polynomial in $g$ per terminal. In (3) the internal cost for a split of dimension $M'$ including offsets is bounded by $`O_d((g+1)^2(1+M')^4)`$ since only $`g+1`$ outgoing edges and as many offsets are charged, with each bin nonempty and positive dimensional. The number of unions is decisive. Already on one full interval (4) gives $`2s+1\ge\binom{M}{g}\ge(M/g)^g`$ for whole groups. No fixed degree pays that price, even on a subsequence. The lower bound does not use the explicit terminal enumeration.

More generally, if $`L\le P^{1-\epsilon}`$ for a fixed $`\epsilon\gt0`$, $r$ bounded and $`s\le P^a`$, choose a fixed $p$ with $`\epsilon p\gt a`$. A stretch of $`p+r+1`$ tested ranks in one interval contradicts (4) eventually. Thus even **unequal** widths require linearly many intervals to cover the indicated linear range, allowing the masks to depend on the interval. This gives a constant maximum saving for the selector in this method, at every fixed degree. With $`L=P^{o(1)}`$, zero slack and degree eight, gap nine is already impossible eventually. If the integer $g$ is fixed, a degree strictly greater than $`\max(4,g)`$ suffices for the upper bound, whereas every degree below $g$ fails here for subpolynomial $L$. None of these statements addresses a free choice of all NOT inputs.

## What raw inputs change

The tested pairs have a cheap escape. On each physical edge require the two endpoints to have some common enabled bit value there. For either value take an OR of eight ports on each end. AND the two flags for each value and OR the two products. AND over edges. The cost is at most $`32\cdot2v-1`$ binary gates. This accepts every true word and rejects every constructed negative at the conflict edge. AND it with the full upper construction for a correct separator on both closures with the same NOT count and asymptotic cost. This defeats the argument that those pairs alone require the slot count when the combiner may read raw wires.

There is still a reduction in that case. Permit all raw ports in the monotone combiner in addition to its slots. The following argument uses the actual positive closure. The selector uses the same intervals on $R$. After cutting the slot wires and treating the interval flags as inputs, the remaining computation uses only AND and OR on ports, flags, slots and constants. All gates supplying observations are charged.

Replace each slot by the strict test $`[E_i\gt h_i+r]`$. On a negative all protected slots become zero. Setting the other slots high before the replacement still required rejection, so the new output rejects. On a positive $x$ suppose we can obtain a smaller positive $`x'`$ in the **same interval** with

```math
E_i(x)-E_i(x')\gt r\qquad\text{for every slot }i . \qquad (6)
```

Every protected slot on $`x'`$ now gets a one on $x$. All other slots could have been zero on $`x'`$. The new output therefore accepts $x$ by monotonicity. This works even when an exposed slot came from a nonmonotone producer. Keep any shared gates still used by the remaining computation.

Here is the price for all intervals together with $`s\le P^a`$, bounded $r$, and $`L\le P^{1-\epsilon}`$. Take $d$ to bound the group score and a fixed integer $`q\gt 2(a+2)/\epsilon`$. Use the original intervals except for the following ranks, which get singleton intervals.

* Ranks below $`P^{1-\epsilon/2}`$.
* The first $`d(q+r)`$ ranks of every old interval, or all of it if shorter.

For a remaining positive, fix a coherent witness. At least $`P^{1-\epsilon/2}/d`$ groups have positive score. In the raw Hamming case choose groups with **extra** ports beyond the witness, using the cutoff on $`R-v`$ instead of $R$ and requiring nonempty rows first. Ranks below $v$ there reject and need no intervals. A uniform sample of $`q+r`$ distinct such groups has probability at most

```math
\binom{q+r}{q}(dP^{-\epsilon/2})^q
```

of including $q$ or more from one specified active set. This uses sampling without replacement, also for raw port masks by counting touched groups. The union bound over at most $`2s+1`$ slots tends to zero. In one successful sample, reduce each selected group to its witness tuples only. Its score falls by between one and $d$, including for affine dimension because a single coherent assignment leaves a singleton boundary list. All other scores stay unchanged. At least $`r+1`$ reductions occur outside every mask, proving (6). The sample and witness are used only in the proof.

If the original number of intervals is $K$, the new one satisfies

```math
K'\le (1+d(q+r))K+\lceil P^{1-\epsilon/2}\rceil .
```

One selector on the refined intervals suffices. Rebuild the old flags by OR of their pieces. If a single decision DAG used the old flags, feed it those rebuilt flags, and take its answer only on the retained intervals. One additional shared signed elimination handles **all** singleton ranks. For each local hyperplane recover the containment bit by intersecting as before and testing the selected singleton rank on the modified sum. Each test costs $`O(P^2)`$ including the OR of gated thresholds. There are $`O(P)`$ such tests. One cubic two-sign feasibility circuit and a final positive choice by flags suffice. The same proof applies to raw weights by using the local coefficient spaces. The extra price for singleton ranks and the selector is $`O(P^3)`$. For a fixed mask per slot, compute its strict exterior threshold with one quadratic table and an OR over old flags, allowing the cutoff to depend on the interval. Total size is at most $`s+O(P^3+sP^2)`$, with at most $`\lceil\log_2 K'\rceil`$ NOTs, assuming the remaining circuit uses the old selector only through its flags. This preserves a growing saving when $`K=o(P)`$, possibly at a higher degree.

**Sharper price for bounded masks.** For constant $L$ discard just the first $`d(dL+r+1)`$ ranks of each interval. On a remaining positive reduce $`dL+r+1`$ different groups with positive score or extra ports as appropriate. No sampling or extra prefix is needed. Replace slot $i$ by the **global** threshold $`[R\gt h_i+r+dL]`$. On every protected negative it is zero. On the original positive it is one whenever the reduced positive was protected because total loss exceeds $`r+dL`$. With the cutoffs of (1), each $`h_i`$ is the selected start plus a fixed integer offset. All such thresholds can be shared at $`O(P^2)`$ cost by an OR over flags for each possible offset, with constant outputs beyond range. The new price is $`s+O(P^3)`$ and the number of intervals grows by at most a fixed factor. This retains the literal cap for $`s=o(P^8)`$. A saturated cap need not have room. The argument leaves a full decision problem on the raw wires. It does not prove that this remaining computation is expensive.

## Checks and boundary

[Exposure.lean](Exposure.lean) checks the common-slot implication, monotone replacement on a smaller positive and the original negative, the global threshold arithmetic and the finite cover inequality for whole requests at zero slack. The more general incidence calculation, host realization, sampling and prices are hand arguments. [exposure.py](exposure.py) checks 28 conflict words on two copies of the complete graph of order four joined by a matching, 864 changes to omitted ports and slack, 2,715 incidence estimates, 37,440 arithmetic choices for the replacement and 3,040 price estimates near powers of two. The small graph is a control. The matching proof applies directly to the fixed host.

Run with the [same environment](checks.md#replay), using `Exposure.lean` and `exposure.py` instead. Lean with trust zero and warnings as errors reports `propext`, `Classical.choice` and `Quot.sound` for `common` and `cover`, only `propext` for `replace` and `propext` and `Quot.sound` for `compress` and `block`. The new question is whether one can use the dependence on actual outputs **away** from these exterior scores to share the decision, or merge the subproblems without supplying these answers. The upper and scope results are candidates pending independent review. Priority remains open.
