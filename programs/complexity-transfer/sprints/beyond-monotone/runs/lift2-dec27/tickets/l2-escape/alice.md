# One negation when Alice can add ports in small connected groups

**Hand derivation for the circuit obligation.** The two-address [sprint model](../../../../CONTROL.md#the-promise-matters) uses a connected simple graph on $v$ vertices of degrees $`1\le d_w\le\Delta`$, odd public charge $c$ and $`P=\sum_w2^{d_w}`$ vertex ports. Write $`Z_w`$ for the tuples enabled at vertex $w$. A raw Alice word has one tuple at each vertex, with the two copies of each edge address equal. A raw Bob word enables exactly the tuples whose selected edge bits sum to $`c_w`$ modulo two. Write $A,B$ for these sets and $`\uparrow A,\downarrow B`$ for their order closures. A matched tuple at each vertex would give even total charge on Bob's tables by edge cancellation, so the closures are disjoint.

All prices count physical binary AND and OR and unary NOT gates, including producers and complemented inputs. Wires, fan-out, depth, constants and inputs are free. Each separator is exact on the indicated promise. Only the lower bound at zero NOTs uses an external hardness assumption. Use the simple four-regular family of fixed positive expansion and one charged vertex for the numerical costs, with $P=16v$.

## The four gates use a different input

The [earlier circuit](https://github.com/amcnamara/research-complexity/blob/a54a9a232abf8ac4a30fa9da8289330d89e3d2b1/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/reverse.md#L25-L33) ORs two **wrong-pattern** ports for each of two tuples at one vertex, ANDs those two answers and negates. The ORs hold on every raw clause column because two distinct patterns cannot both occur. The [projection](https://github.com/amcnamara/research-complexity/blob/a54a9a232abf8ac4a30fa9da8289330d89e3d2b1/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md) to vertex ports ANDs over all wrong patterns. It discards the two ORs. Copying one vertex port into both pattern positions fails on a raw Bob word with an empty row there. On the original clause words the four gates also fail at the all-one upward word and the all-zero downward word.

In fact **no four-gate separator exists even for raw vertex words** in the four-regular control. Four binary gates and arbitrary sharing can read at most five inputs in the output cone, by counting edges of a connected graph. With a NOT among four gates the maximum is four. For any fewer than $16$ queried ports a uniform Alice address assignment avoids all of them with positive probability by the union bound. If some vertex goes unqueried, Bob can set all queried rows to zero as well. Prescribe defects at those vertices and, if needed, at one unqueried vertex to give odd total. The required edge parities are then even in total after adding the charge. Realize them by constant tables, solving on a spanning tree from the leaves. If all vertices were queried with at most five reads, the graph has exactly five vertices and prescribing all five defects works. For $`v\ge16`$ the same argument forces at least $16$ reads.

A correct raw control costs at most $62$ gates with one NOT. Test that one fixed row has weight exactly one. Its weight on Bob's side is zero, eight or sixteen since the selected parity is affine in the tuple. Merge two groups by OR on nonemptiness, and OR their two weight-at-least-two flags with the AND of their nonemptiness flags. Pay at most four gates per merge, then a NOT and an AND. Adding one tuple to the tested Alice row defeats it. Deleting seven tuples from a half-full Bob row also defeats it.

## Either closure requires every port

Fix any port $(w,t)$ and an Alice assignment attaining it. As above take constant tables with the unique defect at $w$. The Bob word has an empty row at $w$ and full rows elsewhere.

* With raw Alice, lower that Bob word to the Alice word minus $(w,t)$.
* With raw Bob, raise the Alice word to the Bob word plus $(w,t)$.

Each pair differs at just that port. Thus either one-sided problem, and hence the two-sided problem, needs every input at every NOT allowance. If there are $b$ binary and $u$ unary gates, connectivity gives $`2b+u\ge P+b+u-1`$, so $`b\ge P-1`$.

## Raw Alice against every downward modification

Compute $`G=\bigwedge_w[Z_w\ne\varnothing]`$. For each edge and each endpoint, OR the ports with a given address, once for each of the two addresses. Compute $D$ by ORing over edges and the two orientations the AND of opposite address flags at opposite ends. Output $`G\land\neg D`$.

If $G$ holds and $D$ fails, every endpoint has one possible address on every incident edge and the two ends agree. Thus this recognizes exactly $A$ on the entire cube. In particular it rejects every downward Bob word, including all inconsistent singleton rows. In the control, $G$ costs $16v-1$. Each edge costs $`4\cdot7+2+1=31`$ before the final OR over $2v$ edges. With the last NOT and AND the total is at most $80v$. This is order-optimal by the port lower bound. A single added port on **any** raw Alice word produces a conflict, so the second closure fails immediately for this circuit.

## Quantitative extension

Call a vertex multiple if $`|Z_w|\ge2`$. For $`0\le t\le v`$, accept exactly the words in $`\uparrow A`$ in which every connected component induced by the multiple vertices has size at most $t$. There is a circuit of size $`v\exp(O_\Delta(t+1))`$ with at most **one** NOT. This works against all of $`\downarrow B`$. In particular $`t=O(\log v)`$ allows polynomial cost even with many separated groups of additions.

1. Test $G$. Also require, for every edge, that some two enabled tuples agree on that edge.
2. For every connected vertex set $S$ of size one through $t$, require a simultaneous choice of enabled tuples on $S$ and its outside neighbors, with agreement on all edges internal to this union. OR over choices satisfying agreement, ANDing the selected input bits. These are all monotone tests.
3. Form one monotone signal by ORing, over connected sets of size $t+1$, the AND of the multiple flags there. AND the complement of this signal with the previous tests.

An actual assignment passes all positive tests. Conversely, if the circuit accepts, every multiple component has size at most $t$, since a larger connected set contains a connected subset of size $t+1$. Each such component has a choice by step 2. Its exterior neighbors have unique tuples by step 1 and maximality of the component. Consequently all choices agree on overlaps. Edges between unique rows already agree by step 1. This gives a single global address assignment.

There are at most $`v\Delta^{2(s-1)}`$ connected sets of size $s$, by walking a spanning tree out and back. For step 2 each set uses at most $`m=(\Delta+1)s`$ rows and at most $`m2^{\Delta m}`$ binary gates before conjoining the results. Multiple flags and edge tests cost $`O_\Delta(v)`$ together. Step 3 costs at most $`(t+1)v\Delta^{2t}`$ binary gates plus one NOT and the output conjunction. This proves the stated bound. For $`t\lt v`$, adding one extra tuple at each of $t+1$ connected vertices is a first failing positive by number of additions. This is a limit of the displayed circuit only.

## Zero negations

Every increasing separator for $A,B$ works on both closures. All four monotone minima coincide. A DNF over edge address words costs at most $`v2^{|E|}-1`$ gates, or $`v2^{2v}-1`$ in the control. For the converse take the [reviewed host statement with its external premises](https://github.com/amcnamara/research-complexity/blob/a54a9a232abf8ac4a30fa9da8289330d89e3d2b1/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md#external-premises) as conditional input. This includes McGuire's fixed-alphabet lifting and degree statements and the expander minor transfer. A monotone circuit with $g$ gates gives at most $2g+1$ rectangle nodes on the full raw product. At each node use the rows evaluating to one and columns evaluating to zero. OR branches on the row, AND on the column, with one rectangle per physical gate or input. Every terminal port names a defective vertex. Thus for fixed degree bound and fixed positive edge expansion the common monotone size is at least $`2^{\Omega(v/\log v)}`$, equivalently $`2^{\Omega(P/\log P)}`$ on the control. No total-function one-NOT conclusion follows from these partial separators.
