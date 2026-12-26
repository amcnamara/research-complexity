# Freezing a linear positive circuit down to individual inputs

Let a nonuniform circuit on $`M\ge1`$ variables consist of constants, wires and $s$ binary AND and OR gates, with unbounded fan-out and arbitrary depth. Use any list of its signals as outputs. Write

```math
K=2^{1+\lceil 8s/M\rceil}.
```

**Restriction lemma.** There is one assignment of constants to some input bits leaving at least $`M/(2K)`$ free, on which **every gate** is constant or an unchanged free input. The number of outputs and the number of uses of each signal are irrelevant.

## A comparison record

Independently and uniformly color the inputs with the integers $`1,\ldots,K`$. Give constant zero rank zero and constant one rank $`K+1`$. Evaluate the circuit on ranks, replacing AND by minimum and OR by maximum. At each gate select the source of the winning child, breaking ties in favor of the first child. A source is an original input index or a constant. The selected source has the rank of the gate.

A record of $s$ bits specifies all selections, one per gate, even in a circuit with sharing. From the record alone, in topological order, we can recover the two compared **source indices** at every gate. We have yet to charge the equalities between distinct indices.

Form an undirected graph on the $M$ inputs. Put in an edge for each gate comparing two distinct input sources of equal rank. Drop parallel edges. For a fixed record and subset of gates, the specified pairs of source indices are fixed. If these pairs form a forest of $q$ edges, the probability that every such comparison is tied is at most $`K^{-q}`$. Indeed, requiring equal colors along the edges costs one factor $`1/K`$ per nonroot vertex after rooting each tree. For this bound impose just those equalities, without conditioning on the record actually being selected.

If at least $`M/2`$ inputs are nonisolated, spanning trees in the nontrivial components have at least $`M/4`$ edges altogether. Some record and subset of gates specify those trees. Even summing over all records and subsets, the probability is at most

```math
2^{2s}K^{-M/4}\le 2^{-M/4}\lt1.
\qquad (1)
```

In particular a coloring exists with more than $`M/2`$ isolated indices.

## One simultaneous subcube

Choose a rank $r$ containing at least $`M/(2K)`$ isolated indices and keep exactly those indices free. Pin ranks below $r$ to zero, ranks above $r$ to one and the nonisolated indices of rank $r$ to zero.

For **each** completion of the free inputs, every gate now takes the Boolean value of the source chosen by the original rank record. To see this inductively, a comparison of unequal ranks preserves their weak order under these pins. In a tied comparison of equal source indices both Boolean values agree. If distinct inputs tie they are both nonisolated and have the same pinned value. A tied constant can only meet the same constant. Thus the indicated child still gives the required AND or OR in every case, including newly created Boolean ties. This proves the lemma.

In particular the lemma handles a joint linear-size family of arbitrary positive summaries of all sites, with no bound on their term width, support, number or overlap. If there are additional control bits, applying it separately after each choice of those bits would generally give **different** free sets. The cost of getting one common record for many such choices is a separate issue.
