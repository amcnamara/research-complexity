# A larger system can absorb linearly many rank changes

**Candidate control.** Keep [the same comparison and residual](fusion.md). This test goes beyond the [rank condition](coarse.md) at `58b600fce011cc459422c1232e475225310c23b8` and the admitted totals of [the filter](filter.md) at `e03b709cfe01e944976cc1cd7c724077c8edecad` on a family with a common upper bound on local directions.

On a prescribed piece let each tuple leaf or tree interior $v$ have a proposed binary subspace $D_v$ of its incident bits. Other sites may be ignored. Require that, after opening permissions, the differences of any two locally allowed stars lie in $D_v$. Require also that **every** homogeneous edge assignment with local stars in these spaces and agreement on the piece vanishes on the tested permission incidences. Boundary bits may be free. Use the same spaces on the upper and deleted words. A fixed list of spaces suffices. We also allow the spaces to be computed by a cubic Boolean circuit from a list of marked identities of prescribed total $m$ obtainable positively in cubic size, unchanged under deletion. These identities may for instance specify a switch placement.

Then one cubic positive flag detects **all** moving deletions and changes on no fixed deletion on this family. For any $`O(P/h)`$ such proposals on the same or different pieces the sum of the flags plus the coarse rank in [the tree calculation](trees.md#all-covered-times-for-one-producer) gives its full conclusion (7). In particular if one proposal covers each piece then the discrepancy sum is $`T-O(P/h)`$ with $`H=\Theta(P/h)`$, positive price $`O(P^4/h)`$ and zero actual seven-rank loss. Here $`h=\ell`$ or $`h=\sqrt\ell`$. The exact loss uses proposals and identity marks reading no core sites. The joint decision fits the literal cap.

## Reading cosets by positive tests

At the supplied number of marked identities use omitted counts to recover both signs of each one. Thus obtain $D_v$ in both signs. At each vertex replace the raw nonempty list $T_v$ by

```math
 W_v=\{a+b:a\in T_v,\ b\in D_v\}.
```

An OR of tests for an enabled port in a proposed coset gives membership. On the trials each list meets exactly one coset. The opposite of membership is the presence of some port in a **different** coset. These are positive computations on the raw ports and the paired space data. Opening permissions would not change the cosets. The moving deletion leaves the opposite value at the permission, so the same cosets still apply.

Use the joint affine solution and local projection test $E$ of [the filter](filter.md#a-safe-test-even-on-malformed-words), using raw lists for the final membership tests. A real positive upper row supplies a solution. Every solution uses its same permission bits by the homogeneous hypothesis. Thus removing the required bit fails $E$, while a fixed deletion retaining a real row passes. Clip the flag to zero below the prescribed number of marked identities and one above it. These gates cost $O(P^3)$ per proposal, independent of how many coset shifts and underlying layouts it admits.

There is also a safe version for (17). Use raw lists as the propagated lists in (19), take the proposed lists above, and use the five flags only at the correct marked count. A raw row survives these tests even if the proposed direction spaces were wrong. For a valid proposal on the moving trial, the paired coset data are complete and nonconflicting, and the upper lists cover all raw ports. Therefore the moving deletion fails. Adding a constant number of flags per proposal to the same selector gives (17)–(18) at unchanged asymptotic prices when there are $`O(P/\ell)`$ proposals. This uses no identification of active layouts.

## A growing family of releases

Use the two route batches of [the interval test](adaptive.md#varying-a-linear-number-of-routes-in-place) on a linear piece. At one designated end $v$ of each of the linearly many optional matching edges, distinguish one local draw $g_v$ of the first graph. Choose independent local draws for which dropping **all** the distinguished rows still leaves no short dual word. This is possible by the [same avoidance estimate](coarse.md#existence-and-failure-of-the-local-rank-condition), bounding the connected-set probabilities now by $`2^{-2043j}`$ since the matching drops at most one row per vertex. Switches are on old coordinates independent modulo the full old sum space.

Start with the reduced spans, duplicating an existing draw at every designated end to keep the specified number of draws. For each activated optional edge add half the new coordinates freely at each end as in (8). At $v$ add one further row giving the value one on a particular new coordinate assigned to the opposite end, and $g_v$ on the old coordinates. This replaces the duplicate. The opposite end can cancel the new bit. Thus the new sum space factors as the old sum space with exactly the activated $g_v$ restored, times the full space on the new coordinates. Small support dual exclusions and independence hold for **every** subset.

On the physical graph keep all old check columns fixed. In the old equations at $v$ include the new bit with coefficient equal to that check applied to $g_v$. Omit its zero pin there. Other new columns and pins are as in the matching construction. This implements exactly the asserted span, with a basis since the old restrictions are independent and the new pure checks are independent on fresh coordinates. The extra free bit can feed old equations. Ignoring it in the old equations need not preserve the allowed shifts.

The excess $q_v$ drops from ten to eight on activation. The star grows by inclusion, so its level in the full catalogue of [the filter](filter.md#unknown-rank-changes-at-many-possible-sockets) strictly rises. Elsewhere the levels cannot decrease. A chain activating one edge at a time therefore traverses linearly many different totals. A list of $`O(P/\ell)`$ such totals misses most stages on this chain.

Nevertheless take for $D_v$ the opened local directions of the installation with **all** optional edges. Old parity directions remain unchanged and fresh coefficient leaves expand from singleton to equality. Other new wiring also expands from singletons. Every subset therefore has its opened differences inside these spaces at all vertices. The maximal installation has the required homogeneous property by switch independence. A single proposal works, despite the linearly many strict changes above.

One can even let the $m$ switch positions vary among all independent old positions for the full old sum space. Reserve distinct potential switch labels at each eligible receiver, putting singleton data where unused. The [positive copy certificates](terminals.md#positive-recognition-of-roles) identify exactly the installed switch variables including closed permissions. Their number is fixed by the common representative set. Conditional on their identities the maximal homogeneous directions are fixed local tables. No rank profile or list of active optional edges is needed. The actual initial rows and uniform translations in the two coupled sweeps are untouched.

## Failure to combine directions

Independence for each choice alone does not imply independence for the sum of its directions. For instance in five bits add either $e_1$ or $e_1+e_5$ to the span of $e_1+e_2,e_3+e_4$. Either extension leaves $e_5$ independent, but the span of both contains it. With $e_5$ the permission direction, a common relaxation admitting both new directions can lose the forced bit. This is a linear control on the inference, without an asserted physical lower bound. The unresolved case combines unknown rank changes with layouts having no cheap list of such common systems.

[Envelope.lean](Envelope.lean) checks saturation and identical cosets. [envelope.py](envelope.py) checks 379,184 nonempty lists, 864 subset comparisons and the incompatible pair. The graph and cost statements are hand proofs.
