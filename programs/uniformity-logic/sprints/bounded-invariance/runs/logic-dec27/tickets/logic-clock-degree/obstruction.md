# What a cut in a checked history costs

CLOCK · companion to the [degree construction](degree.md) at `053c524ce28d2013c25f96b7212349033caf8e42` · 27 December 2026 UTC

**Decision.** The infimum of achievable polynomial exponents is $`\max(1,\sqrt{\sigma})`$ for a compiler required to distinguish the history joins specified below. The lower bound already applies to the longest prefix before the chosen join, except for the separate linear cost of a strictly increasing integer map. It makes no hardness claim for arbitrary representations of the same times or for the inspector.

## A fixed source and an explicit requirement

Use the alphabets, origins, time convention and positive integer $c$ of the [construction](degree.md). Put $`Z=\prod_a|\Gamma_a|`$, $`\sigma=c\log_2 Z`$ and $`s=cL(t)^2`$, where $`L(t)=\lceil\log_2(t+2)\rceil`$. Consider one fixed source with a legal stop and arbitrary joint writes and independent stays or right moves at every step. It may always stay and rewrite the observed tuple. A nondeterministic choice of accepting stop is allowed in this convention. If acceptance requires a designated sink, use a final stationary read-preserving transition into it and keep at least one ordinary idle step before that.

For all sufficiently large $t$, $`s+2\le t`$. Write any array $x$ of $s$ joint columns in $s$ transitions, moving all heads right after each write except the last. There are $`N=Z^s`$ arrays. Stay on the last cell preserving the contents through acceptance at $t$. Every such history qualifies, including the final move. Select the boundary **after the row at time** $s$, whose instruction is an idle step, **before the row at time** $`s+1`$. Neither the finite control nor the source description has to know $s$ or $t$ in advance. These are choices of runs of the fixed source.

Here is the extra hypothesis, required just for this family at each sufficiently large $t$.

1. For each $x$ there is a chosen accepted word $`v_x=p_xu_x`$ of the same length $`m=G(t)`$, with a specified cut $`k_x=|p_x|`$. The encoding may choose different cuts. Write $`K=\max_x k_x`$.
2. Whenever $`x\ne y`$ and $`k_x=k_y`$, the word $`p_xu_y`$ must be rejected. No condition on unequal-cut joins is needed.

A faithful row-by-row checker with this boundary has the property if the two sides identify the data before and after the idle step and an inconsistent join is invalid. In particular the [binary construction](degree.md) has it. All words there have the same timer prefix and row widths at fixed $t$, and the old instruction on the cut requires the next tape contents to be identical. Any distinct array changes a symbol, including when the changed symbol is under a head. The proof below needs only the two numbered conditions. It does not require local decoding, literal row widths, a particular timer, or even a meaning for the bits apart from this separation.

## Replay on a truncated prefix

Let $Q$ be the number of states of a fixed deterministic two-head verifier in the all-input model. Set $`e=L(K)^2`$. Number positions from zero at the left marker through $`m+1`$ at the right marker. For a chosen word with cut $k$, observe the first configuration in which the farther head reaches $`k+1`$. This configuration is reached using only the prefix, **before** observing any symbol past it. A simultaneous move is allowed. On the truncated input of length $k$ the very same moves reach this configuration on the right marker. Consequently the gap $g$ here is at most $`L(k)^2\le e`$, even when the full word is much longer. This uses the guarantee on rejections and the charge for moving onto the marker.

Record $k$, the control state, which head is farther with a fixed tie rule, and the $g$ positions from the trailing head through position $k$. Their bits have a leading sentinel so both $g$ and their contents are recovered. A left marker among them takes a dummy bit at its known position zero. If the verifier accepted before reaching $`k+1`$, use a special state and fixed remaining fields. Such an acceptance is preserved by every continuation of the same length. This covers $`k=0`$ and $`k=m`$ as well.

Equal records imply equal cuts. In the ordinary case the leader is at $`k+1`$, the trailer at $`k+1-g`$ and the named head positions agree. On $`p_xu_y`$ follow the run for $x$ to this configuration. Every input position that either head can still read agrees with the corresponding position on $`p_yu_y`$. The remainder of the accepting run for $y$ therefore applies, including pauses, any later change of which head leads, and the final decision. The same conclusion holds in the early case. Thus the separation requirement forces **distinct records**.

A sentinel and at most $e$ bits give fewer than $`2^{e+1}`$ codes apart from the reserved zero. There are two orientations and at most $`Q+1`$ control codes including the early case. This gives the finite inequality

```math
Z^{cL(t)^2}\le (K+1)(Q+1)\cdot 2\cdot 2^{L(K)^2+1}.
```

Only one copy of the unconsumed prefix enters the count. Treating two head positions as two independent buffers would lose the leading coefficient. The argument applies equally to any selected subfamily whose cuts are bounded by $K$, with its cardinality on the left.

## Consequence for length and writing time

Taking binary logarithms and using $`u+1\le 2^{L(u)}`$ gives

```math
\begin{aligned}
\sigma L(t)^2
 &\le L(K)^2+L(K)+L(Q)+2\\[0pt]
 &\le \big(L(K)+L(Q)+2\big)^2,\\[0pt]
(t+2)^{\sqrt{\sigma}}
 &\le 2^{L(K)+L(Q)+2}\le (K+2)\,2^{L(Q)+3}.
\end{aligned}
```

Thus the prefix cost holds up to a constant for the fixed verifier, even without first assuming polynomial growth. Since $`K\le m`$, $`m=G(t)`$ is at least this large up to the same additive and multiplicative conventions. Also $`G(t)\ge t`$ by strict increase on nonnegative integer times. A unary writer must produce all $m$ symbols. Together with the construction at every strictly larger rational exponent this proves the asserted infimum for the family, including the singleton case where the array count is one.

**Endpoint qualifications.** For a fixed finite block choice in [the upper construction](degree.md), $`b\gt\sigma q^2`$. At each successful level $h$, the actual peak $`bh^2`$ forces $`L(m)\ge\sqrt b\,h`$. On this source all sufficiently large times qualify. Since $`h\ge L(t)/q`$, a polynomial exponent for this particular layout must be at least $`\sqrt b/q`$. Its timer also contributes $`bh^2 D^{h+1}`$ at level $h$, so $`p/q`$ is its own infimum, with a growing factor even at that power. Indeed $`t+1\lt 2^{qh}`$ throughout the level. The compiler can change the layout with the target rational. No assertion of one layout meeting all limiting exponents follows.

For a stronger requirement of disjoint fixed-width rows each independently determining the entire configuration, every row of the idle period in this family needs at least $`\log_2 N=\sigma L(t)^2`$ bits. With $`\sigma\gt0`$ and $`t-s=\Theta(t)`$, that alone costs $`\Omega(tL(t)^2)`$ bits. This rules out a linear endpoint for literal rows even when the square-root obstruction is no larger than one. The single-cut hypothesis alone does not supply this repeated charge.

**First missing implication.** Preservation of qualifying lengths alone need not distinguish any two of these histories. The very source with all arrays also has an all-idle qualifying run for every $`t\ge0`$ with the optional stop. An automaton accepting every word can take $`G(t)=t`$ with distance zero. With a mandatory final transition, accept all nonempty words instead. This example separates the representation requirement from the raw spectrum even for arbitrarily large $Z$. The lower bound therefore cannot be applied to an unrestricted inspector or a compiler free to choose one witness for each time. The structural issue for a stronger result is how to force distinguishable data from the required answers themselves.

## Prior comparisons and evidence

The counting principle uses the pair condition of [Glaister and Shallit, Theorem 1, pp. 75–76](https://im.saske.sk/hospodar/literature/1996_glaister_shallit_IPL_lower_bound_nfa.pdf#page=1). Their statement bounds NFA states for a regular language. No regularity is assumed here. [Yao and Rivest, Theorem 1, section 2](https://people.csail.mit.edu/rivest/pubs/YR78.pdf#page=2) compare patterns at subword boundaries and combine multihead computations in their head hierarchy proof. See also the [conference version](https://people.csail.mit.edu/rivest/pubs/YR76.pdf#page=2). Here a single crossing suffices because only the suffix and the lagging part of one prefix remain accessible. The extra quantitative step is the charge for that part on the **truncated input**, which yields the coefficient one on $`L(K)^2`$. The adjacent history method on the other side is [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5).

The shared program search, academic graph, citation checks and public searches covered one-way multihead synchronization, lag, histories, alphabet compression, pair bounds and head hierarchies. The graph includes S2AG CS v2 dated 10 November 2026, citing years from 2020, arXiv 316 with metadata through 25 December and Crossref–arXiv links dated July 2026. The Yao–Rivest journal record has citations but an empty S2AG reference list in this snapshot. The conference DOI lookup did not resolve there. One broad full-text query hit the local temporary-storage limit. The direct journal DOI lookup and the two author-hosted texts were available. The related [multihead compression model](https://arxiv.org/abs/2510.17544) concerns oblivious movement and infinite sequences. No priority conclusion follows.

From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` separately on each linked Lean file, using its repository path prefixed by `../`. Checks used Lean 4.19.0. Each printed axiom set was a subset of `propext`, `Classical.choice` and `Quot.sound`.

* [Cut.lean](Cut.lean) at `186900a6973fa4ffa384befaeec7fa64e348150a` defines the two-head actions, markers, accepting runs, truncated reachability, records and joins. `extract` uses a cap on the reachable configurations of the truncated run, independently of the full accepting run's bound. `splice_count` proves the count with arbitrary cut cap $K$ and truncated gap cap $e$. Instantiate the latter with $`L(K)^2`$, keeping $`L(m)^2`$ on the full accepting runs. The separation premise in Lean need only exclude bounded accepting computations on the crossed words. The all-input guarantee gives the required truncated safety, and actual rejection is sufficient for separation.
* `binary_cost` and `degree` prove the integer version. For natural numbers $a,b$ with $`a\gt0`$ and $`2^{b^2}\le Z^{ca^2}`$, the count implies $`(t+2)^b\le ((K+2)2^{L(Q)+3})^a`$. These letters denote the denominator and numerator of a lower rate, independently of the upper construction's block size. The real-valued inequality above, the dense source and its application to a particular row encoding are hand arguments.
* [Roles.lean](Roles.lean) closes a separate arithmetic check for [the upper bound](degree.md). It verifies the four-role growth, unique final corner, projection to the earlier selected positions, exact digit count, total live cells before the identity in [Packing.lean](Packing.lean) and total bits charging every block. It treats the roles as a list. The automaton implementing these checks and the local tape updates still require review.

The published upper and lower arguments are candidates. An independent check should try to force a false capacity across the last incomplete side or find two different suffix computations after the same recorded prefix. The first issue for an extension beyond this representation would be deriving the separation hypothesis from a stronger observable requirement.
