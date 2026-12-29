# Sharing prefix counts without an anchor

**PRIOR · compare · candidate.** The exact [middle-interval task](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) has a useful scheduling rule. It works for both input polarities by using the same rule before a possible dualization. Start with [the positive prefix construction](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md#the-true-sets-for-the-analysis) at `bef9da7ab8d39e91a80e31a690f671b8fd67a8e5` as a control pending review. Its guesses carry a whole list of solutions for each possible count. Only $`g+1`$ slots per prefix are needed. The important price issue is how a shared slot learns **which equation** to test.

## Live counts

For an $n$-bit permission vector of weight in $`[a,a+g)`$ let $p$ count ones through position $i$ and $f$ count later ones. For a guessed count $`0\le w\le a+g-1`$ the guard is

```math
                [p\ge w]\land[f\ge a-w] .
```

It uses the one fixed lower endpoint $a$, even at weights above it. Nonpositive thresholds are true. Both arrays of all prefix and suffix thresholds together cost $`O(n^2)`$ binary gates, by adding one bit at a time in unary. A live count lies in $`[p-g+1,p]`$ and the true $p$ is always live. Put all counts into slots indexed by the remainder modulo $`g+1`$. At every promised word each slot holds at most one live count. OR the guards to obtain the live bit of each slot. No complements of these bits are required.

For a live destination $w$, skip reads its own slot at the previous position. Inclusion reads the preceding slot cyclically, subject to the current input bit and the OR of the **positive-count** guards of the destination slot. If an allowed read has a live source $u$, that source equals the intended count $`w-e`$, where $e$ is zero on skip and one on inclusion. Indeed for actual bit $b$ at the step,

```math
 0\le e\le b\le1,\qquad
 0\le p-w\le g-1,\qquad
 0\le p-b-u\le g-1 .
```

It follows that $`|u-(w-e)|\le g`$. The same remainder now gives equality. A dead source has all presence bits zero and must give **no** output. A dead destination masks every output by its live bit. The rule also works at $`w=0`$. The guards allow more than one count at a given prefix, but a table update never mixes two meanings of the count within a slot.

Modulus $g$ alone can break this proof. Take total $`a+g-1`$, at least $g$ ones, and an enabled step bringing the prefix to its true value $`w\ge g`$. Before it, $`w-g`$ is live since the suffix including that step contains $`a+g-w`$ ones. Skip could pass that older count to $w$, bypassing the intervening equations. This phenomenon can occur arbitrarily far from count zero. [Live.lean](Live.lean) checks the bounds, both reads, exact path, one wrap and the change of a clipped row index. [slots.py](slots.py) varies the two interval ends, both bit values and both moduli.

## Replacing a table per count

The invariant required of the transition is the following.

* At every live count, outputs are bounded entrywise by the true tables on **all actually enabled positions** of the prefix with just the equations for that count.
* At the true count the tables are exact. Only the correct predecessor for the actual bit has to give completeness. When the bit is one, skipping may be allowed as well, subject to soundness.

Indeed every live source has the exact intended count index for the branch. The skip reads only previously permitted positions and retains the same equations. Inclusion uses a genuine permission. Soundness follows from the original transition's upper guarantee for each branch. For completeness the true counts form a path of live states at **every** promised weight. On that path the correct branch receives exact tables. The final OR can use all live slots if the final check verifies the original, unshortened target on every contributing vector, with the same error control on all live slots. This argument never needs a path from an incorrect count to a true one. Its use with a new representation is proved in the image construction.

For any fixed function of the current count, produce its two value flags by OR over the individual guards of the slot whose indexes give that value. Both are zero on a dead slot. This includes whether a row is added, the identity of the new row, all its coefficients, and both sides of any named right-hand bit. A column of indexed constants costs $`O(n)`$ over **all** slots at this prefix, since each count contributes just once. A table of $`O(n)`$ coefficients and right sides costs $`O(n^2)`$ per position. These signals are shared by the $`O(n)`$ names, lists of vectors and every trial using those constants. When constants differ between trials charge their separate flags. ANDs and ORs on two value flags implement XOR exactly on complete singletons. For an actual input bit the only use in the recurrence is positive permission for inclusion.

In particular one can keep the original right sides of the control and this scheduling rule. For its proof use a union bound over all counts within $`g-1`$ of each true prefix, allowing the final OR to use the same bound per label map and list at each live count. All its step arguments rely on that slack and exactness on a true incoming path. The factor $`O(g M^2)`$ in the state count then becomes $`O(g M)`$, paying also for the just-described row flags. This is a savings in the implementation of that control. It retains a list of preimages per future name. The image alternative dispenses with the preimages.
