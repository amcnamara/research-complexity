# Cancelling cycles in labelled tables

Fix $s$ directed relations on a nonempty labelled carrier. For each require no loops, indegree and outdegree at most one, and exactly one vertex without an incoming arc. These local conditions give **one path and any number of cycles**. Following the source cannot revisit a vertex by the indegree bound. The remaining vertices must receive their predecessors from among themselves, exhausting their outgoing capacity. The path can be a singleton and a cycle can have length two.

We want a factor of one exactly when **all** relations are spanning successors, zero otherwise. This must work separately for every fixed joint table, including all ordinary facts. We use the signed cycle idea of [Jeż, Michaliszyn and Witkowski, Section 4](https://arxiv.org/pdf/2610.19943v1#page=10). Their sum counts configurations in a fixed description. Here the objects are actual tables. We need the signs even while only some of their pairs have been exposed.

## A word of marked endpoints

Choose a subset of the present arcs in every relation. The choice belongs to a particular symbol and direction, even if other symbols agree on the pair. Call these arcs marked. At the end require equal marked indegree and outdegree at each vertex for each symbol. Thus no path arc is marked, and along each cycle either all arcs or none are marked. This gives exactly one choice per subset of cycles in the list of relations.

Give a marked arc $`u\to v`$ of relation $i$ the ordered pair of tokens

```math
 (u,i,\mathrm{out}),\ (v,i,\mathrm{in}).
```

Use vertex-first lexicographic order, then symbol, then outgoing before incoming. Concatenate the pairs in any order into a word $W$. All tokens are distinct by the degree bounds. Write $`I(W)`$ for the inversion count and put

```math
 \epsilon(W)=(-1)^{I(W)},\qquad
 w(W)=(-1)^{\lvert W\rvert/2}\epsilon(W).
```

Moving two whole arc pairs past each other has even parity. Thus the order of the arcs, including within one unordered pair, has no effect. The order **inside** each arc pair matters.

**Complete sign.** At a balanced marking, the marked arcs of relation $i$ form a permutation $`f_i`$ on a set $`V_i`$ of vertices. Order the arc pairs by tail and then relation. Replace each head temporarily by the same vertex as its tail. This gives the sorted token word, since every used vertex-symbol combination has both tokens. Restoring the actual heads permutes just the incoming tokens by the disjoint permutations $`f_i`$. Hence, writing $`c_i`$ for the number of their cycles,

```math
 w(W)=\prod_{i=1}^s (-1)^{\lvert V_i\rvert} \mathop{\mathrm{sgn}}\nolimits(f_i)=(-1)^{\sum_i c_i}.
```

Summing over the balanced markings gives one on simultaneous paths, where only the empty marking occurs. If there is any cycle, toggling that cycle in its own relation cancels the terms in pairs. This remains true when a second relation reverses it, copies it or divides its edges with a third. There is no transformation of an ordinary predicate, of a successor or of the underlying carrier.

## Partial signs

For a partial word record **which** tokens have appeared at each vertex. In particular the vertex records distinguish marked incoming and outgoing arcs for every symbol. Two facts suffice for the update.

1. **Append.** Write $D$ for the token word contributed by a newly exposed pair. With $T$ the old token set and $`b=\lvert D\rvert/2`$, the multiplier is

```math
 \frac{w(WD)}{w(W)}
  =(-1)^{b+I(D)+\sum_{t\in T}\sum_{d\in D} [t\gt d]} .
```

The three terms count new marks, inversions within the appended word, and inversions across the cut. Thus the multiplier needs no old ordering or old matching.

2. **Reorder vertices.** For an exchange of adjacent labels, with $a$ and $b$ tokens currently at those two vertices, the sign multiplier is $`(-1)^{ab}`$. Just the comparisons across their blocks reverse. If the relabelled arcs are then listed in a different order, this only permutes whole pairs. Thus when sorting a block of vertex records, count inversions between **odd** records, where odd means that the number of marked endpoints so far is odd.

Suppose the set of exposed pairs and all partial tests are invariant under permutations of a consecutive interval of vertices. Sum the signs over all partial tables having **one specified word of records**. The exchange above is a bijection of the corresponding partial tables, so the coefficient for another ordering within the interval is obtained by the same sign rule. In particular two identical odd records in that interval force zero. Bring them next to each other and exchange them, which preserves the specified record word and negates the coefficient. Identical even records have no such implication. At completion every balanced record is even.

For instance prescribe two marked tails at vertices $`1,2`$ and marked heads at $`3,4`$ in one symbol. The two bijections give opposite signs. If **two** symbols are required to use the same bijection with both marked, the contributions agree. Treating all partial coefficients as invariant, or discarding all repeated marked records, would lose one of these distinctions.

## Formal scope

[Tokens.lean](Tokens.lean) proves the append rule for the inversion sign (`Tokens.extend`) and the adjacent relabelling multiplier (`Tokens.adjacent`) in Lean 4.19.0 with Std. Encode the two local tokens of symbol $i$ by $2i$ and $`2i+1`$. The mark-count factor is unchanged by relabelling and contributes $`(-1)^b`$ on append. These lemmas are for arbitrary token lists. The use of a set in the formula relies on the degree checks. The final permutation argument, cycle cancellation, logical encoding and running time are mathematical arguments outside these declarations.
