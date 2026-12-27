# Compressing a context without fixing its outside labels

Use the [single-output model](../../../../SPRINT.md#opening-independent-review). Freeze the one NOT at one, keeping the proof syntax. Write $G$ for the positive guard. A complete proof chooses a tagged OR child and both ordered AND children, ending at variables and ones. Its support is the union of its raw labels. It passes precisely when $G$ vanishes on that support. A context has one designated hole. Its column is the set of proofs at the hole that make the completed proof pass. All choices in the unfolding are independent, even for the same physical gate.

At each physical gate or leaf there are at most $w$ primes of one chosen kind, rows or columns, with $`w\ge1`$. Hence there are at most $`2^w`$ distinct rows **and** at most $`2^w`$ distinct columns. Indeed each member on the chosen side is a union of contained primes by finite descent. On the other side its incidences with those primes determine every entry. This note only needs these cardinality bounds and positivity of the guard.

**Claim.** Every actual column has a representative with the same path from the output to the hole, encodable in $`O((B+1)w)`$ bits. Its outside labels may change. At most $`3w`$ complete proof slots suffice per physical node. Moreover, except at $`O(B+1)`$ slots in total, the AND slots at a gate all have a common fixed input proof on one side. The fixed side may vary with the gate. Here $B$ counts binary gates and we drop unreachable inputs, leaving at most $`B+1`$ raw inputs by counting wires in the output cone.

## Limiting the number of different fillings

Fix the desired context. Treat the path to its hole separately, and call every subtree off that path complete. At a physical node $v$ with complete occurrences, consider replacing their fillings by a **common list** of proofs from among those occurrences. The occurrences are disjoint by acyclicity. Choose a smallest nonempty sublist preserving the column, using every listed proof at least once. Which occurrence gets which proof has no effect. Only the union of the chosen supports matters. Write $s$ for the list size.

For $`s\ge2`$, deleting any member $i$ strictly enlarges the column. Inclusion follows by positivity of $G$, and equality would contradict minimality. Choose a proof $`p_i`$ at the designated hole accepted after this deletion and rejected on using the full list. This proof can depend on $i$.

Mark one complete occurrence of $v$ per list member. Descend the unfolded context, taking the child with more marks at a fork, to the first subtree with at most $`2s/3`$ marks. Suppose it has $b$ marks. Then $`s/3\lt b\le2s/3`$ and each side has at least one complete occurrence. The subtree root is a physical node at which to cut a proof matrix. Use the side **not containing the designated hole** to vary subsets, and let $d$ count the marks on that side. It may be either the inside or the outside.

For each $d$-subset $A$ of the list, fill all complete occurrences of $v$ on this side using exactly $A$, repeating elements as needed. This defines a row or a column at the cut. To distinguish $A$ from a different $d$-subset $A'$ take $`i\in A\setminus A'`$. On the opposite side use the entire complement of $A$ and fill the original hole by $`p_i`$. This completion rejects $A$. It accepts $A'$ since the latter union omits $i$. This proves distinctness even though the distinguishing proof can vary with the two subsets. In particular

```math
2^w\ \ge\ \binom{s}{d}=\binom{s}{j}\ \ge\ (s/j)^j\ \ge\ 2^{s/3},
\qquad j=\min(d,s-d). \qquad (1)
```

Here $`\binom{s}{j}`$ is bounded below by multiplying the $j$ ratios $`(s-i)/(j-i)`$ for $`0\le i\lt j`$. Thus $`s\le3w`$, also true for one member.

Process all nodes in order from consumers to inputs. When reducing the list at a node, replace identical complete subproofs uniformly, retaining each chosen proof at its own occurrences. This cannot split previously identical complete proofs at any processed node. The column is unchanged at every step. The result is a DAG of at most $`3w`$ different complete proofs per physical node and the single marked path. This step alone would allow up to $`O((B+1)w)`$ unrelated pairs at ANDs.

## Redistributing the uses

A slot stands for one complete subproof, allowed to have many uses. We now preserve just the outside support and the marked path. We do **not** have to preserve the individual rows of complete proofs.

Work from inputs towards the output in the compressed DAG. Each old arc from a physical parent to a child requests the list of distinct child slots it uses over the complete parent slots. The two arcs of a product count separately, even if they have the same endpoint. Each AND on the marked path makes one additional request, of size one, to its complete sibling. When the child has been processed, designate one incoming request for each surviving slot. Drop its other uses, but keep one arbitrary requested slot as a filler in any previously nonempty request that becomes empty. Leave each path request at size one. Every surviving child slot is requested somewhere.

At a gate let $a,b$ be the two resulting list sizes from its complete slots. Put the lists in slot index order. Rebuild the complete slots as follows.

* A used leaf keeps its unique proof. Unused leaves keep none.
* An OR uses $`k=a+b`$ slots, the first list tagged left followed by the second tagged right.
* A used AND has both lists nonempty. It uses $`k=\max(a,b)`$ slots. Pair the lists by index, repeating the first entry of the shorter list after it runs out. An unused AND has zero slots.

These numbers never exceed the previous slot counts. An OR previously had at least the sum of its two distinct requests by the tags. An AND previously had at least either list size. To update incoming requests, map the previous slots onto the new slots by any surjection before removing redundant uses. A nonempty list stays nonempty. No request is added where none existed. The root has only its path role. Every complete slot is reachable from the path by following requests since every one has a user and the graph is acyclic. The same leaves occur somewhere as before, so the single total outside support is unchanged.

Write $`k_v`$ for each complete slot count, $L$ for the number of used leaf slots and $F$ for the number of nonempty requests including path requests. There are at most $`3B`$ such requests. The total requested length is at most $`\sum_v k_v+F`$, by the single designated use per slot plus fillers. Thus

```math
\begin{aligned}
\sum_{v\ {\rm AND}}\min(a_v,b_v)
 &=\sum_{v\ {\rm binary}}(a_v+b_v-k_v)\\[0pt]
 &\le L+F=O(B+1).
\end{aligned}\qquad (2)
```

Only the first $`\min(a,b)`$ slots of each AND need arbitrary combinations. The other slots always pair against the first entry of the shorter list. This bound concerns a single context. The gates where the first slots are needed can change from one context to another.

## Encoding

Use unary masks of length $`3w`$ for complete slot counts and the subset of child slots requested on each arc. The marked path needs a constant number of bits per node plus its single-slot requests. This is $`O((B+1)w)`$ bits overall. Sorted selection, counts, routing and proof validation are separate circuit costs. In particular, a sum bound such as (2) does not itself give one circuit serving all these choices.

The proof applies equally to a path bypassing a distinguished gate while other complete subproofs use that gate any number of times. Reducing occurrences only within the outside preserves this bypass. It also allows different copies of one raw input to be requested both on and off the path. No disjointness of supports was used.

## Checks

[Slots.lean](Slots.lean) checks the distinguishing completion from a deletion witness, the list sum identity and budget in (2), and the shorter-list rule. Under the pinned strict toolchain `separated` prints `propext`, `Classical.choice` and `Quot.sound`. The three counting declarations print `propext` and `Quot.sound`. The cut, binomial estimate, simultaneous compression and allocation on an actual DAG are hand arguments.

[contexts.py](contexts.py) takes one path per exterior support and checks one representative per prime at column nodes. It repeatedly deletes any redundant filling, which gives the same deletion witnesses as minimum cardinality. It then constructs the new slots and requests, checking both column preservation and preservation of the compressed exterior support. It uses the [original examples](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/exterior.py) and [template generator](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/templates.py) plus six iterated squarings of an eight-way choice with a ninth input. The last control tests the representation only, with no miss promise. Counts of pairs refer to slots in separate certificates, before sharing the verifier.

| Family | DAGs | Contexts | Fillings removed | Peak slots per node | First pairs in (2) | Other pairs |
|---|---:|---:|---:|---:|---:|---:|
| Exterior controls | 3 | 93 | 0 | 1 | 19 | 0 |
| Separate children | 84 | 1,480 | 64 | 1 | 421 | 0 |
| Same child twice | 160 | 2,681 | 213 | 2 | 607 | 0 |
| Nested children | 167 | 3,621 | 157 | 2 | 985 | 0 |
| Repeated squaring | 6 | 373 | 216 | 7 | 1,764 | 120 |
