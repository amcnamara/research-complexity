# Reading repeated coordinates through an arbitrary implementation

**Effective form of the [variation bound](variation.md).** Let $A$ be an arbitrary binary circuit on $n$ inputs with at most $q$ gates, and let $V$ be one fibre of its output. Given the circuit and $D\ge1$ in binary, one deterministic polynomial-time procedure prints a partial assignment or declares the small nonempty case impossible. If $`1\le |V|\le D`$, its partial assignment agrees with **every** word in $V$ and leaves at most

```math
L+(10(q+1-n+L)+2)(L+1),\qquad L=\lceil\log_2 D\rceil \qquad (7)
```

coordinates undetermined. The clock is polynomial in the explicit circuit description, $n$ and the digit length of $D$. The partial assignment need not be the same for equivalent circuits. It need not extend to any point of $V$ if the small nonempty promise fails.

## Local information suffices

Trim to the output, cut repeated uses and split the marked trees into stretches as in [the tree decomposition](variation.md#from-a-circuit-to-the-trees-and-paths). Use each unmarked tree as one block. Treat each stretch as one block with its lower endpoint supplied as a parameter. A stretch contains its side trees. The blocks partition the used raw inputs, including those that are roots on their own. Count constant leaves as having no raw inputs. Leave all unused raw inputs undetermined.

For an unmarked tree retain **every** value whose fibre has size from one through $D$. For a stretch retain **every** ordered pair of lower and upper endpoint values whose transition fibre has size from one through $D$. In either case record, for every coordinate in the block, the set of bit values attained in the union of the retained fibres. Declare failure if any required block has no retained fibre, or if more than $L$ raw variables are unused. Otherwise fix exactly the coordinates with singleton sets.

To compute these local records, at each node tabulate the count and possible bits at each raw position for each of its two output values. Combine two disjoint children by multiplying counts for each value pair and adding over pairs that give the requested output. Take the union of the possible bit sets over just the positive products. Begin a stretch twice, once per fixed value of its lower endpoint. This arithmetic uses at most $n+1$ bits per count. Even storing a full array at every node is polynomial. There is **no** enumeration of assignments to all cut wires.

Given a word of $V$, its actual boundary values select a retained fibre in every block. Indeed replacing just that block by any assignment from that fibre keeps the whole output unchanged, as in the variation proof. Thus every used local fibre has size at most $`|V|`$. Including other fibres as well is safe. For an unmarked tree with both outputs retained the whole cube has size at most $2D$. With just one retained use the read-once estimate. For a stretch the path estimate applies literally to the set of **all** retained pairs. So at most $2(L+1)$ coordinates in any block remain undetermined. The same block count and unused-input bound as in (6) prove (7).

## An invariant way to recognize a proposed word

Suppose a designated part of a word consists of $m$ blocks of $h$ repeated bits, where $h$ exceeds the bound (7). If $V$ contains such a word, the repeated string is unique. In each block some bit has been determined and agrees with **all** words of $V$. Read the determined bit and reject inconsistent determined bits in a block. Equivalently one could complete by arbitrary bits and use strict majority with more than twice the bound.

This procedure by itself need not detect whether the proposed word exists. In applications, compute a specific word from the decoded row and **check its membership by evaluation**, including exact agreement with the repeated blocks. If a candidate passes, every eligible description of the same function will recover that row and pass this membership check. If no candidate could pass the check, no description will pass. Empty fibres are harmless. This makes the resulting decision invariant even for circuits whose behaviour on all other inputs is unrestricted within the size and sparsity bounds.

A simple distinction from evaluation access is useful here. At width $mh$, consider one unknown singleton whose word encodes $m$ repeated bits. Its indicator fits $mh-1$ gates. For $D=1$ and $h\ge3$ the bound (7) is two. A circuit reader can recover the $m$ bits in polynomial time on this family. A deterministic algorithm seeing only membership replies to whole words and promised such a singleton can require $`2^m-1`$ queries to identify it. A sequence of negative answers can exclude at most one candidate per query. The decision above does not assume black-box access suffices for every invariant test.
