# Allowing the circuit to choose one eligible failure

We strengthen [the negative test](negative.md). Suppose that on each residual negative with **at least one eligible inconsistency**, the circuit may pick **any one** such component. Only there must its output give the third-occurrence bit on every used label, indexed by actual label as in [the signed consequence](reuse.md#a-useful-consequence-for-signed-producers). Arbitrary reports elsewhere are permitted. The circuit need not report its choice. Even if the guarantee is weakened to just the words with a **unique** eligible inconsistency, (8) and (9) still hold. The qualification about eligibility matters. Some already activated failures will exceed the allowed excess. A decision may use those instead.

## Charge an entire matching, then keep a feasible alternative

Use [the same hierarchy of contacts](reuse.md#parameters-and-circuit-independent-wiring) with the following changes. We retain all the physical cost conventions. Write $`S_j=B n^{j-1}`$. Use base pads as in the first construction, with zero at both ends. Each new right pad now has up to

```math
                  u_j=\lceil 2 S_j/w\rceil
```

separated optional taps. Its far end carries a parity equation relating its arriving bit $z$ to private bits $`y_1,\ldots,y_{2n}`$,

```math
                         z+\sum_i y_i = d .
```

Here $d$ is initially free and can be pinned to one. Use one private copy per pad of the current stage's contact matrix. An enabled entry requires equality of the corresponding left and right private bits. There is **no** identification of the private bits with any center's common bit. The entry is the same positive input wire as in the main contacts. Thus all these matrices can be set together without computing a new predicate.

* At a matching, $`\sum y_i=0`$. An activated demand requires $`z=1`$, contradicting the pad's transmission from the near zero anchor. With the demand off there is a zero solution.
* At an equal-color graph with an odd number of ones, use those colors for the private bits of each activated pad. This satisfies everything with $`z=0`$ and all central bits zero. The pins at the taps are zero and allow this solution. Inactive stages take zero.

We can impose odd parity in [the biased test with leader](spread.md). Indeed after exposing the vertices of any term of at most $k$ edges and the first left color, the remaining independent colors have parity bias in absolute value at most $`(1-2/H)^{2n-2k-1}=o(1)`$, by multiplying the mean signs. Their total minority count has mean at most $`2n/H`$ and variance at most that mean. The exposed vertices cost at most $`2k+1=o(n/H)`$. By Chebyshev the probability of exceeding $`4n/H`$ is $`o(1)`$. The probability of no remaining right zero is also $`o(1)`$. Hence conditional on any such exposure with first left color zero the new global event has probability at least one third eventually, and it has constant probability before exposure. The term and compression estimates go through with the same constants. This includes the empty term.

## Physical details and possible unintended components

Use the same permanent central anchors and guard. Realize the right pad by going out on a segment of a doubled tour and returning over fresh channel labels. Use $`4u_j`$ outgoing steps, with the taps on every third outgoing step on a private cell-tree interior. Give the turnaround distinct indices and a two-bit equality. Connect the returning end to the parity system at the starting socket by separate labels. There is no identification of the two ends except through the stated wiring. The tap count and spacing are exact. Both opposite pins at a tap are off together or on together. Each contributes two units of internal excess when active and matched.

The parity system can be wired with the [contact routing](matching.md#fitting-all-contacts-on-the-fixed-host) as follows. Give each private scalar a separate center for copying through its optional contacts and one fixed line to its parity sum. Use an ordered chain of three-bit parity checks summing the $y$'s with $z$, ending in a free or pinned leaf for $d$. At the first socket tie the returned bit to a fresh local index for the input, independent of the main center. One can use a fresh wire from that index to the first parity check. For the $d$ leaf take one unary endpoint on the last check's tree. Use a fresh center for each check. For these bounded-degree checks use three distinct branches meeting at a private trivalent vertex with even parity. Specifically, for each fixed incidence route the bit over the designated channel path to one local leaf in a private cell tree. The minimal subtree joining three such leaves, with even parity on the used incidences only, gives exactly their parity equation. Internal degree-two vertices copy. To keep these three paths separate right up to the local tree even if walks overlap, give each incidence at a check its own transmission labels. A free end is unconstrained on its bit. All unmentioned incidences are free.

Here are bounds to justify this routing even with growing matrices. For each additional private center or check sample an independent uniform socket. Treat every private optional contact and every required fixed line as one more pair for conditional walks. A fixed line connects a scalar center and a check or two checks. The returned bit uses the existing pad-start location as a center for this count. Use a local bridge if a channel and its private connection use the same socket edge. Optional contacts use the two local private trees at their midpoint exactly as before. Fixed lines can just concatenate their halves by equality there. A scalar center uses a tree in its half routes including its fixed-line branch. Checks have bounded degree so can use individual half paths to their own leaves without a common trunk. Simple paths suffice after loop erasure. When two centers share a midpoint, or meet elsewhere along their mutual contact, use distinct private indices. For a fixed line an endpoint already at the midpoint can use a local connection there. At a center shared by the returned bit and the original root use separate banks for the two roles. These roles have only one additional fixed route at that socket. Socket visits on all padding paths remain bounded because each segment is followed out and back and each invocation uses separate indices. This costs a bounded number of additional banks, within the fixed constants.

There are now $`O(M n^2)`$ pairs. Repeating the conditional collision estimate costs $`O((M n^2 h)^2 w/B)=o(1)`$ since $`n\le M\le P^{1/20}`$. One may exclude coincident starts of distinct centers by the same estimate. The nonpadding size and excess are at most $`E=O(M n^2 h)=o(B/w)`$ in total. All of these choices are before any observation or test order.

On a matching trial with the demand on, an odd witness is supported along the whole pad, the near anchor path, the parity chain and each of the paired private paths. At each private copy use the pair slope joining that bit's parity branch to its enabled contact. At a trivalent parity check use its full slope. These choices cancel at every internal incidence and have odd total contribution at the terminal pin. The two unary endpoints are next to nonunary matches. Thus the alternatives at all activated taps and both anchor paths survive. In particular this component connects to its matched left pad by the main contact. Every inconsistent component in this trial needs a nonzero right side, hence some activated terminal, since the spare guard has been pruned. That terminal has just its unique unary and is in the component described. No inconsistency can arise just on a detached supply of other equations. On a feasible alternative some unnecessary equations can disappear, but each base pad still joins its leader through its permanent ground path, and every enabled main contact still joins its two central trees via their permanent anchors. Neither assertion needs the right pad's far endpoint. No choice on an unused contact can link different main components. Deleted tap equations only reduce the old excess bound.

Every matching trial also passes the free-boundary test. With all private bits zero, use one on the far part and zero on the near part of each activated pad. Put its one break outside the tested region, possible since the shortest such pad has order at least $`B/w\gg\ell`$. Taps are compatible with either bit. Other connections can take zero except the guard. Feasible alternatives pass automatically, and the spare core guard keeps the lower reviewed output zero on every mask. Inconsistency gives a table column with the unchanged charge as in [the negative test](negative.md). Thus the comparisons occur inside $Z$ on both signs.

## Saturate old failures before moving to the next one

There is a fixed constant $C$ bounding the number of possible equation nodes along the physical right pad and its opposite tap pins by $`C S_j/w`$, with the parity networks charged to $E$. Indeed the tree sizes are bounded, the number of steps is proportional to $`u_j`$, and the rounding is negligible. Retain the [old parameters](reuse.md#parameters-and-circuit-independent-wiring) except that

```math
 J=\lfloor\min(w,\ell/L)/D\rfloor,\qquad H=1024J ,
```

where $D$ is a sufficiently large fixed constant, at least $`4096+8C`$. In particular $`H\le w`$. The total length of the right pad segments fits by decreasing $\delta$ if needed, and the individual start probabilities still obey $`O(w/B)`$. There are at most $`(j-1)C S_j/w`$ possible old right-pad nodes descended from the previous groups in any one new left leader's group of base pads, even if all earlier right pads there were retained. After adding a matched fresh pad the entire component therefore has at most

```math
                  S_j+j C S_j/w+E\le 2 S_j
```

nodes. The number of base pads in that leader is at least the old fraction $`(1-4/H)^{j-1}`$ of the maximum. Only $`4n/H`$ new right pads can be in the retained large component of a color alternative at each launch. Since $`2u_i\le6S_i/w`$, the total internal tap excess carried by the leader into stage $j$ is at most $`24(j-1)S_j/(Hw)`$ by the same induction as before. Older components left behind are feasible and have no enabled contact to a new group.

At the start of each stage the fixed history is feasible. Test any matching in all groups with all the new demands and taps off. Process the new right pads one by one. First activate just that pad's demand. Next put on the first $`\lfloor S_j/(32w)\rfloor`$ taps separately. During these insertions the affected component has

```math
       s_C\ge(15/16)S_j,\qquad
       c_C\le E+24(j-1)S_j/(Hw)+S_j/(16w) .
```

So it remains eligible on both sides of every tested insertion. After this counted batch put on **all remaining taps** on that pad. Its excess is now at least $`2u_j\ge4S_j/w`$, making it ineligible, and it cannot meet any later right pad of this matching. It is still inconsistent. This proves the unique eligible failure property on **every counted pair**, including pairs late in the stage. At each such pair a specified adjacent label changes multiplicity. The associated common rank must rise as in [the signed argument](reuse.md#a-useful-consequence-for-signed-producers), regardless of which outputs were correct elsewhere.

After all the batches the one cut requiring the full stage increase accepts every matching. Apply (10) with the odd condition, tying all current matrices including those inside the private demands to the common input. Keep a passing color alternative. It is feasible again, with the retained leader, size and tap budgets just proved. Its rank has increased from the previous fixed history by at least $`BM/(64w)`$. Thus (8) and (9) follow with changed constants, even with the indicated freedom to choose.

This version rules out showing the required label signs only on **one selected eligible failure** as a general way of achieving the target costs. It still grants no right to demand such reports from a separator. Individual matching trials with older failures have other reasons to be rejected, and a decision need never expose the new taps.
