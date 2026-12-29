# Receivers, shared observations and the selector

Keep the [fixed host and two central weights](placement.md). A high permission bit makes its column available to a receiver. Each receiver can have its own labels and target. The only required output is the final decision. It may combine answers, omit optional work, read raw ports, reuse gates across all evaluations and redesign the algorithm. Count the physical union of all gates including every permission, NOT, rank or membership computation, test and output combination. There is no free span evaluation, auxiliary transcript, sampling or error allowance.

## Which terminal uses transfer?

The [piece argument](pieces.md) applies directly if, with the common flags fixed, there are suitable proofs of the positive main circuit expanded through all producers down to raw ports. A gate used more than once still costs just one gate. Different proof occurrences of its inputs can matter to the placement. A bound on the number of **distinct** high ports or nodes in a proof DAG would give no bound on repetitions after unfolding.

There is also a sufficient condition at a paid permission interface. On the experiment, suppose a positive continuation on formal signal bits admits proofs with at most $u$ uses per signal. A semantic condition on all minimal true sets of that continuation suffices. For each used high signal choose a sufficient set of raw high ports of the lower test forcing the signal to be high on every mixed completion containing those ports. It suffices that

* each such certificate touches at most a fixed number of parity rows, and
* each parity row belongs to certificates of at most $c$ different signals, counting direct raw observations too.

For fixed $u,c$ take the general result with $r=uc$ (or at least one). Replace an occurrence by a leaf annotated with its raw evidence. Give it mass the number of its parity rows. Because only one tuple is present there, one observation per such row suffices inside that occurrence. All masses are eventually below the threshold $t$ of [the piece construction](pieces.md#a-small-cut-with-several-pieces). Thus each removed piece is rooted at a physical producer, has the same mass bound as before, and the input uses per parity row total at most $r$. Its local implication from high child wires and these raw demands is valid on the very masks used in a splice. The proof goes through without expanding an implementation of a local predicate into a more expensive formula. **All original gates are charged.**

A positive-sound filter with the stipulated [rejection witnesses](placement.md) is always high on this experiment, even on the conflicting masks. Whenever its actual output is used, that occurrence can be treated as high with empty evidence. This applies also to a shared AND of such checks. Unrelated uses of internal gates still need their own justifications.

**Concrete instance.** In the [grouped receiver construction](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/together.md#columns-and-meaning-of-a-shifted-target), a bounded group lists possible boundary strings, and permissions conjoin each list bit with global liveness. Each group nonemptiness test is positive-sound and has a rejection witness on its own bounded set of rows. Hence liveness can be dropped inside these permissions for this experiment. An enabled list entry can be certified by one tuple per group row, using its witnessing internal assignment. For a bound $`D_0`$ on boundary incidences, each row contributes to at most $`2^{D_0}`$ different list entries, since groups partition the rows. With direct raw ports too, $`c=2^{D_0}+16`$ suffices. Enumerating all bounded-group lists, liveness and the permissions costs $O(P)$ gates with a possibly large fixed constant. The theorem excludes a common polynomial positive continuation with bounded uses **across the whole decision proof** over these signals on an unbounded central interval. Separate bounds for each of many receivers would have to account for their combined uses.

## Paying for other information

In the proof, the cut records high roots at most $B-1$ times, including repeats. If a more general implementation needs extra observations for splicing, the [count](pieces.md#a-collision-gives-one-forbidden-mask) has the following precise variant. Keep the same piece loads and incidence limits and require that pieces of donors with a common augmented label can still be freely combined on the constructed mixed masks. With at most $C$ choices of the extra label, multiply the right side of (1) by $C$.

For example this is valid when each piece certifies, in addition to its root, a specified set of physical wire values using its raw evidence and earlier certified claims. Use a common order of pieces. Every incoming extra claim must already be certified, and each piece implication must hold on the mixed masks. Induction in that order proves all the claims and the answer. Assigning each of at most $q$ distinct extra wires to one certifying piece with a binary value allows

```math
 C\le\sum_{i=0}^q \binom Si(2B)^i .
```

All later pieces may rely on those claims. If the order also has to be recorded, allow a further factor $B!$. For a fixed list of interfaces with fixed certifying pieces one may instead count the choice of interface and its possible bit strings. Extra raw ports are free wires in the gate budget, but their evidence or their names and values at such a boundary still matter to the argument. Equal bits on two original inputs alone give no such guarantee on a mixed input.

At fixed $r$, polynomial physical size, no exceptions and inverse-polynomial coverage, taking logs in (1) gives the necessary label capacity

```math
 \log_2 C\ge k\log_2(m/k)-O(\log P).
```

Taking $`k=\min(\lfloor g/(2(d+1))\rfloor,\lfloor\sqrt m\rfloor)`$ forces $`q=\Omega(k)`$ for growing $g$ in the stated wire model. This is a conditional requirement for such a decomposition. It cannot be added to the gate count as though wires were paid gates.

**First missing implication.** No bound on the dimension of the span enforces small evidence for a general positive permission. Given any monotone interval decision $f$, take $f$ itself as a permission and use also $v$ row-nonempty permissions with independent unit labels for all $v+1$ bits and target all ones. The AND reading each permission once is a linear-rank receiver. It has the required answers and adds at most $15v+v$ binary gates to the physical price of $f$. One global producer may therefore carry the entire difficulty. Conversely the physical positive implementation of such a receiver is itself a monotone interval circuit. In this generality a formal two-use restriction on permission bits alone leaves the arbitrary monotone decision question at polynomial cost. At a literal cap the additive term must fit. One can even use $v-1$ constant high permissions with independent labels alongside $f$ and wire the result directly from $f$, paying exactly its gate count. Redundancy elimination then just exposes the original decision. The [placement-specific filter](filters.md) gives a nonconstant example where a single extra observation itself has a large read gap.

## Hamming weights versus other selectors

Suppose $b$ NOT outputs assign **one configuration per weight** on all relevant masks. With them fixed, require the positive continuation and proof conditions above at the assigned weights, with the permitted checks if used. Assume $`s\le P^a`$ for fixed $`a\ge1`$ and constant read bound. For any two central weights with the same configuration the same paid circuit applies. Their distance is bounded by [the pair result](pieces.md#consequences-for-the-decision), whether or not intermediate weights have that configuration. Thus each configuration covers at most a constant number of the $8v+1$ central weights. There are at most $`2^b`$ configurations. It follows that

```math
 b\ge\log_2 P-O_{a,r}(1).
```

For the two-use case with $`s\le P^8`$, the explicit sufficient gap gives $`2^b\ge(8v+1)/10250`$ eventually. At other bounded signal incidences use the corresponding read parameter. A circuit that is free to vary its NOT outputs **within** a Hamming weight need not satisfy this selector premise.

For an upper price check, covering all weights by $J$ consecutive intervals with positive decisions permits a [physical selector](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/receivers.md#selector-consequence) using $`b=\lceil\log_2 J\rceil`$ NOTs and at most $`P(P+1)+6\cdot2^b+b`$ total extra gates including those NOTs. Add the size of the union of the decision circuits. At just one weight a [signed raw-column evaluation](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/receivers.md#the-initial-tests) has an $`O(P^3)`$ positive implementation by threshold complements. It makes no promise on proof multiplicities. On all weights the signed version costs at most $P$ input NOTs and $`O(P^3)`$ binary gates.

A stronger full-promise control at the same $`P^8`$ cap is the [reviewed affine rank decision](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) at $`O(P^6)`$ total size and at most $`\lceil\log_2 P\rceil-17`$ NOTs. The [joint construction](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/together.md#price-including-the-selector) supplies $`\Theta(P)`$ shifted linear-rank answers with the same NOT bound and $`O(P^7)`$ total. These selectors use affine dimensions, which are not fixed by Hamming weight. Deleting optional receiver answers need not restore a Hamming selector. Neither the reviewed [unrestricted lower comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) with its packing, lifting and degree premises nor its gap to these upper controls is improved here.
