# Queries that can start partway down a path

Use [the five symbols](../bit-overlap-summary/controls.md#the-original-five-symbols) and [the masked print](../bit-overlap-summary/print.md) at `a89549076ac04496e30b4ba14af4962949e608e0`. Depth here counts edges, starting at zero at a root. The following sufficient condition permits arbitrary depth, private wiring, variable high groups and unbounded fan-out. Its cost depends on a local length $L$, which must be fixed independently of the print width.

## A window test

Write $D_e$ for the allowed digits at state $e$. A table $T$ gives the state from one parent digit. The four rows are distinct. Two rows always intersect since they exclude at most two of the three positives between them. Compute the reachable digit set $U_k$ at each slot $k$ by forward unions, starting with the actual root rows. This is exact because a choice on any single root path can be extended to all branches. Skip roots and tables $T$ constant on $U_k$ for the following test, where $k$ is the addressed parent of the slot being checked. Such constraints can be sent explicitly as constant rows.

Let $d$ be the depth of $k$. Trace $h=\min(d,L)$ edges up from $k$ to $u$. Start at **any** reachable row at $u$, using just that row as the available digits there. Run the $h$ tables after $u$ down to $k$ by forward unions. Require $T$ nonconstant on the resulting set for **each** such start. This tests for a way of distinguishing digits at $k$. It need not make every predicate on $U_k$ nonconstant in the window.

If every constraint passes or was skipped, the following protocol uses $O_L(r)$ common bits and $O_L(1)$ role queries per proposal and leaves one genuine survivor. It also works if $b$ exceptional constraints are evaluated locally from their addresses, adding $O(b\log(r+1))$ message bits for those addresses. Use flags per slot and a packed list. This includes $b=O(r/\log(r+1))$ exceptions at linear cost.

At $L=0$ every reachable row at a transmitting parent must already distinguish some two outputs of the requested table. At any fixed $L$, taking roots as the start recovers [bounded depth](../bit-overlap-summary/profiles.md) for parent depths at most $L$. Another sufficient condition is that every path segment of $L$ transitions forgets its initial row in the sense of the forward union. The reachable set at its end is then the same for every reachable start there. Such paths may be arbitrarily long. For example, index the digits as $P_0,P_1,P_2,N_0,N_1$. The table $(0,1,2,0,1)$ takes all three nonstar values in total and at least two on each row. Applying it twice from any row gives the whole alphabet. No single digit works across all its rows.

## Sending the tests

Make one group for each tuple consisting of

* the residue of $d$ modulo $L+3$ and the value of $h$,
* the list of $h$ tables after $u$ down to $k$,
* the target table $T$ and a proposed digit $c$ for its output slot.

There are constantly many groups for fixed $L$. Membership as a potential target is computed before seeing any candidate, with a separate copy for each $c$. The same group can test targets at many different depths. The following describes a single group.

For each marked parent $k$ of a target, mark the path from $u$ through $k$. Paths starting at the same $u$ request the same list of tables and the same $T$. Overlapping paths in one depth block have this same start since each node has only one parent. Along any root path successive blocks are separated by a target level and at least one more level before the next start. Process the forest in depth order during preprocessing. At a marked start its actual incoming row in this query construction is already fixed, independently of all candidate digits.

Choose a common assignment along the marked paths down to just before their final slot. At $k$ choose two alternatives $a_0,a_1$ in the **same** resulting row on which $T$ differs. This is possible. The final union in the window test is a union of rows with pairwise intersection. If every constituent row were constant under $T$, their constants would agree. Thus there is a row with two different values and a path to that row. This also covers $h=0$. Pick a digit $z$ in one output row and outside the other and orient the alternatives so that

```math
[\, z\in D_{T(a_b)}\,]=b.
```

Here $z$ may depend on the start context and need not equal $c$. Send the alternatives at $k$ and the corresponding $z$ at **each** target. Fan-out does not require several choices at the same parent.

Give each target a second, untested digit common to both rows at its parent alternatives. Every other child of a transmitting parent gets just such a common digit. Children of a target likewise get a digit common to the rows induced by the two possible target digits. This resets the dependence. Complete all other unmarked positions with an allowed digit given the fixed choice above them. This assignment is consistent also in branches leaving a marked path. For example, a node immediately below a target cannot be the start of another marked path, by the spacing of the residues. Every incoming row used at a new start is reachable. One can realize it by setting earlier targets to their untested digits.

Send these data by slot, including flags and tables, in constant space per slot per group. Also send a positive legal word built in preprocessing by taking the first available positive at every step.

## Using a group

For a proposed word $v$ and prefix ending at $i$, check the skipped and exceptional constraints directly on that prefix. For each group set the digit at **every** marked parent $k$ to $a_b$ for

```math
b=[\, c\in D_{T(v_k)}\,].
```

This lookup uses the public group and the candidate at the same position. It never looks up the target's private address. Use $z$ at a target just when its position lies in the prefix and its proposed digit is $c$. Else use its untested digit. The only possible failures of the assembled word are now precisely failed tests at selected targets. Read its one full old role. Conjoin all the group replies for legality and the explicit checks. This gives the exact prefix predicate even when $v$ is illegal. All parents of selected targets precede them. Reject syntax errors directly.

Apply [the indexed bank construction](../bit-overlap-summary/controls.md#a-sufficient-condition-with-private-addresses). At a bank position the two adjacent prefix tests and at most five substitutions at the first failure suffice, including on names coding illegal raw words. The fixed involution uses the transmitted positive word and the failure involution pairs the excluded symbols. This leaves only the canonical old name of that positive word unmatched. The argument of [Bank.lean](../bit-overlap-summary/Bank.lean) uses just the prefix tests and these two involutions. There is no bound on the length of a path in the original forest in this application.

## Physical price

Take width $m=\Theta(r)$ with room for a word and index in the bank and the full one-based locality-two layout

```math
N=m+1+2m(6+2\lceil\log_2(m+1)\rceil).
```

The observations after preprocessing are solely the message and the stated full-name roles. Include the $r$ colour inputs in the message. Form each canonical name with exclusion gates zeroed, as in [compilation and decoding](../bit-overlap-summary/print.md#compilation-and-decoding), using $O(r)$ gates. A full role is implemented by decoding, checking the canonical trace and testing the addressed predicates by multiplexers, with $O(r^2+N)$ gates. This checks even malformed names and charges the hidden reads inside a physical implementation.

For a conservative uniform bound on preprocessing use $O_L(r^2\log(r+1)+N)$ binary gates. Read the designated fields and compare the print with the template. Compute the reachable sets, capped depths, residues and last $L$ tables in printed order with forward multiplexing. Propagate marks up at most $L+1$ times by comparing addresses with fixed positions and taking disjunctions. In forward order propagate selected paths and alternative digits, using constant tables for each marked window. These are bounded records. Printed order is a topological order and computes the same choices as depth order. Address list packing for exceptions can use prefix counts and pairwise comparisons within the stated bound. A public cap on the number of exceptions fixes the padded message length. Reconstruction of exceptional tests by the proposal fits the same bound. With no exceptions the local work outside the role implementations costs $O_L(r)$ gates. The bank indexing, sign tests and both directions use the same input data, with free reuse of a wire and constant repetition of the roles. This is a sufficient physical price, without any lower bound on an unrestricted circuit that reads the full print.

## A limitation of fixed tests

Consider the narrower requirement of a fixed list of query templates. In each template, parent positions chosen as transmitters independently support both alternatives, with all receivers switched off, in the sense that **every** setting gives a legal complete word. A receiver can distinguish the two alternatives at its parent by its own row. Require the list to cover each indicated receiver in at least one template. The construction above has these properties for all constraints passed to groups.

Start a chain with $D_1$. The next row is $D_1$ just if the preceding digit is $P_0$, and $D_0$ otherwise. At each chain slot attach a separate receiver with table $T$ equal to $1$ on $P_0$, $2$ on $N_0$ and $0$ elsewhere. Its three rows have empty common intersection. To distinguish this receiver, at least one of the two alternatives at its parent must be outside $D_0$. This requires $P_0$ at **every** strict chain ancestor. If an earlier chain slot were also transmitting in this template, choose its alternative other than $P_0$ independently. That would make the later exceptional alternative impossible. Thus a chain of length $q$ in slots needs at least $q$ templates, even though a known chain has a cheap direct solution.

There is a separate obstruction from branching. Give each internal node two children, with the $D_1$ rule triggered respectively by $P_0$ and $N_0$ at the parent and with $D_0$ otherwise. Start with $D_1$. A legal word realizes $D_1$ at at most one node per depth. Attach the same receivers at depth $d$, optionally repeating and permuting their parent addresses. A template can transmit to receivers of at most one such parent. Otherwise the simultaneous exceptional settings would require two distinct active nodes at that depth. Covering all $2^d$ parents takes at least $2^d$ templates. Any one desired path is individually feasible.

These are obstructions to independent simultaneous transmission. They do not bound arbitrary proposal maps. In particular they permit an input-dependent choice of another method, as well as cheap direct addresses on publicly ordered paths. The disjoint seven-symbol lower bound uses a different obstruction. The common digits needed even to reset a single varying parent can fail there.
