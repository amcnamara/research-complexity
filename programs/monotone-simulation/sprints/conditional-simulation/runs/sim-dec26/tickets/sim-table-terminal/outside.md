# Selecting local descriptions at the same order

This comparison keeps the given sizes, start, matching and fixed price sets at each order. [The single-layout test](fiber.md) instead uses polynomial enlargement and changes the terminal. Here use the standing premise of ordinary size $`N^A`$ at **all sufficiently large native orders**.

Freeze the outside $`Z=Y\setminus F`$. Suppose for every $Z$ there exists a list of signed DAGs on $F$ satisfying exactly the low winning and upper rejection requirements of [the ticket](counts.md) on that outside. Fix the list of price sets $`E_1,\dots,E_l`$ independently of $Z$ and use a common polynomial bound on the description length, including every entry. Pad unused slots with zero. The local DAGs need no efficient dependence on $Z$.

**Then one polynomial list at these same slots works for all outside graphs.** Its matching truth table on partial negative rails for each $Z$ equals that of some good local list for that $Z$. In particular requiring a positive computation with no matching negatives in the local syntax is permitted. The reverse direction follows by fixing outside rails. Common polynomial size, including the slot count, is essential to the implication.

## An ordinary outside selector

A description can name the type and two predecessors of each gate in topological order, signs only at inputs, with padding to fixed length $P$. Consider the Boolean predicate of $Z$ and a proposed prefix of the description asserting that some completion passes the following tests.

1. The syntax is valid.
2. For every matching word $X$, if $`Z\cup X`$ is false of weight $q$, every slot rejects the genuine matching rails.
3. For every matching word $X$, if $`Z\cup X`$ is true of weight $w$, there exist a slot $j$ and a mask $`T\subseteq E_j\setminus X`$ of size at most $`b_j`$ making this slot accept with the matching negative rails genuine off $`E_j`$ and set exactly to $T$ inside it.

By (1) this is the desired proof property, including bypassed reads. The implication checks, gate evaluations, sizes, membership tests and native predicate on the assembled graph have polynomial ordinary size by the premise. The predicate has the form of an existential block, a universal block and an existential block, of polynomial lengths.

For the precise closure used here see [TABLE, the projection calculation before (10)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md#a-fixed-circuit-for-approximate-sizes). Each existential projection of a Boolean predicate of gate and input length at most $Q$ has ordinary size $`O((Q+N)^{2A}+Q+N)`$. The local record representation fixes parameter bits by their two signs and lets the quantified bits vary. A native graph of even order $`O(Q+N)`$ fits its records, singleton padding and isolates, and can be taken large enough for the premise. Universal projection is by complementation on both sides. Three such bounds composed still have a fixed degree. This prices the prefix predicate simultaneously on all its parameters.

Use $P$ copies for the successive prefix bits, taking the zero extension when it admits a valid completion, one otherwise. Existence at the empty prefix and induction yield a valid description. The selector depends **only** on $Z$. This argument bounds nonuniform circuit size. No projection is performed by a monotone subcircuit on matching inputs.

## Preserve the masks under universal evaluation

Use both signs of the chosen program bits, charged as outside logic. Each predecessor is a guarded OR over earlier outputs or input rails, with equality flags on the chosen address. Take a guarded OR of the prescribed AND, OR, input or constant types and similarly select the output of each slot. This construction uses only positive gates on the supplied matching rails. By induction in topological order it evaluates the chosen description **even when both rails of a matching position are zero**. The proof cost therefore transfers without any assumption about how many branches its DAG contains. For instance $`O((N+P)^3)`$ gates suffice for the interpreter, addresses and input signs in addition to the $P$ selector copies. The count substitution (13) can follow this step with the same gap.

If the local hypothesis instead gives a single incomplete slot from the fixed menu for every nonempty subset of the low true words, winning at least an $`N^{-L}`$ fraction of it at a common price and with full local upper soundness, the same argument works. Greedily taking the uncovered subset costs at most $`\lceil N^L(M+1)\rceil`$ copies by $`2^M e^{-(M+1)}\lt1`$. Repeat each fixed slot this many times before selection, or combine the copies for one price set by an OR in its slot. The selector tests complete descriptions, so there is no string encoding an arbitrary subset among its parameters.

This accounts for the possible exponential number of outside graphs. It leaves the existence of a good local computation at every outside as a separate premise. A price set chosen freely after seeing $Z$ need not be a slot of this fixed menu.

[Finite selector and partial-rail checks](outside.py)
