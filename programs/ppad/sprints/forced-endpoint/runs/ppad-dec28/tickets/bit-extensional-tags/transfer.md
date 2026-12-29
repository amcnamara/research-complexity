# Consistent choices give a simultaneous signed rule

**Theorem.** Let $O$ be any fixed oracle, possibly empty. Suppose one deterministic polynomial time test with access to $O$ supplies a pick bit at a proposed member of a set accepted by a printed circuit with gates for $O$. On every three-member set it picks exactly one. Assume pick bits agree across descriptions of the same set at the same arity. Then there is a deterministic polynomial time test with the same access giving each accepted word a score in $`\{-1,0,1\}`$ whose sum is one at both sizes one and three.

The test only needs consistency on sets of sizes one through three. The bit on a singleton can be zero and both bits of a two-word set can be arbitrary. We do not even use the earlier restriction that at most one word can be picked on a doubleton. The proof places no bound on the number of accepting words or picks on dense inputs. [Access and costs](access.md) give a linear bound on the number of pick queries per word, including the discovery of other words. No enumeration of polynomially many *passing tags* is used as a substitute for those queries.

For genuine common pairs with either original sign and either label the result gives **at most three passing tags per pair on every input**, retaining the distinguished copy. Only the singleton-intersection cases with one and three actual pairs require total weight one. This is the [printed per-assignment model](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/printed.md). Input graphs need no new routing. The signed rule is a test of proposed tags.

## Local data and graph

For the [discovery experiments](discovery.md), let $W$ be the accepting set and label the vertices by its genuine words. The outgoing neighbours of $x$ are the other words discovered directly from $x$. Keep at most two, taking the least two in a fixed order if needed. This truncation does nothing at sizes one and three. All experiments run on **the original predicate**. When a word is discovered we can repeat its experiments from its own address and the same input.

At a triple, use the three bits $`a_x,b_x,d_x`$ from those experiments. They are respectively the ordinary pick on all words, the pick on the isolated word and the OR on its two copies. All three are measured at the same extended arity. Here are the only properties needed.

1. The sum of the $`a_x`$ is one.
2. A word with no outgoing edge has $`a_x=b_x`$.
3. If there is no edge between $x$ and $y$ in either direction, then $`b_x+d_y=b_y+d_x=1`$.

These statements hold for either discovery implementation. Set $`h_x=b_x+d_x`$.

For each $x$, let $`R_x`$ consist of $x$ and the words it can reach in one or two edges. At size three this is the entire reachable set. Call $x$ full if it can reach all three. This can be tested locally on the promised sizes by checking whether $`\lvert R_x\rvert=3`$.

## Scores before the final correction

Use the following preliminary score at $x$.

* If $x$ discovers nobody, give it one.
* If $`R_x=\{x,z\}`$ and $z$ discovers $x$, give $x$ zero. The two words see each other.
* If $`R_x=\{x,z\}`$ and $z$ discovers nobody, give $x$ the entry below. In this case $x$ discovers $z$ directly.
* Use zero for a full observer.

| Bits $`(b_z,d_z)`$ | Score at $x$ |
|---|---:|
| $(0,0)$ | $`h_x-1`$ |
| $(0,1)$ | $`1-2a_x`$ |
| $(1,0)$ | $0$ |
| $(1,1)$ | $`1-h_x`$ |

These scores belong to $`\{-1,0,1\}`$. A singleton gets one because there is no other valid word to discover. The verification for triples has two parts.

### Triples without a full observer

In a loopless directed graph on three vertices without a full observer, outdegree is at most one and a two-edge path cannot visit three distinct words. Thus either there is a mutual pair and the third vertex is isolated, or all edges go to vertices of outdegree zero. In the mutual case the two zero scores and the remaining one already sum to one. The other possibilities are these.

**No edges.** Property 3 forces all three singleton bits equal, since any two are complementary to the same third doubleton bit. Property 2 transfers those equalities to the $`a_x`$, contradicting property 1.

**Two words point to the same third word.** Write $x,y$ for the two tails and $z$ for their common target. The tails have no edge between them, so $`h_x+h_y=2`$. Also $`a_x+a_y=1-b_z`$. In the first and last rows of the table the two contributions cancel by the first equality. In the second row they cancel by the second equality and $`b_z=0`$. In the third row they are both zero. Only the target's one remains.

**A single edge from $x$ to $z$.** The third word $y$ is isolated from both. Property 3 therefore gives $`b_x=b_z`$, $`d_x=d_z`$ and $`b_y=1-d_z`$. Properties 1 and 2 give

```math
a_x=1-b_y-b_z=d_z-b_z.
```

The case $`(b_z,d_z)=(1,0)`$ is impossible. In each other row the table gives $-1$. Together with the two scores of one this gives one. This case explains why just awarding each word that discovers nobody a unit and ignoring all other words can overcount.

### Triples with a full observer

A full observer knows all three word addresses. Recompute the direct experiments there and hence every row and reachable set. All full observers use the same data because the original input, experiments and tie breaking are identical. The least full observer in word order takes the score

```math
1-\sum_{u\in W}\text{preliminary score at }u.
```

All other words keep their preliminary scores. There is no recursion on final scores. The preliminary sum lies between zero and two. With no partial observers it is zero. With one partial observer, that word cannot reach a full observer, so it has no outgoing edge and contributes one. With two partial observers, each can reach only the other partial observer besides itself. They contribute either two ones, two zeroes, or a one together with a table entry in $[-1,1]$. Thus the adjusted score still has magnitude at most one, and the sum is exactly one.

### Safe behavior at all other sizes

If a local reachable set has more than three words, return zero at that word. For a three-word reachable set run the experiments at all three and check closure under the retained edges. If this fails, return zero. Otherwise use the full-observer rule inside that set and clamp its adjusted score to $[-1,1]$. The bounds just proved ensure the clamp has no effect on a promised triple. Use the local preliminary rule for smaller reachable sets. Every evaluation terminates with a bounded score even if different words see different proper subsets of a large instance. There is no promise check.

## Returning tags of the genuine pair

First evaluate the original predicate. In the graph model a word is the concatenation of the two proposed nonzero endpoint vertices. Each must pass exactly one mutuality equation. Check those equations on each graph and require equal labels. A rejected word has no passing tags. For a genuine word let $u$ be its original product sign and $s$ its computed score. Keep the original sign in slot zero. Add $`\lvert s-u\rvert`$ slots of the sign of $s-u$, with none if the difference vanishes. In every slot report the original common label of the given word.

Only slots zero, one and two are available, each with one canonical encoding. Every genuine word gets at least one and at most three passing tags, counted before cancellation. The net is $s$. This includes all dense mixed inputs. On an empty intersection there are no valid projections. If a singleton intersection has just one negative word, the retained negative and two positive slots are necessary under unit signs. Such inputs exist on either label by the [active-block example](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/three.md). The uniform worst-case bound of three is therefore sharp for retention in this model.

[Balance.lean](Balance.lean) proves the graph calculation from properties 1–3. The six Boolean arguments are the two outgoing bits for each of three vertices in word order. It proves the preliminary and adjusted bounds, the sum with and without full observers, and the slot arithmetic. The printed checks, their scheduling and the correspondence of the graph with the observation procedure are written arguments.
