# Linear access bound and uniform clock

The [discovery proof](discovery.md) gives a direct quadratic implementation. The following implementation preserves both properties used by the [signed rule](transfer.md) with at most $17m+4$ pick-bit calls to observe one vertex of width $m$. It need not give exactly the same edge set. No masks are supplied as truth tables.

## Selecting the masks

Fix $x$ and one of the three Boolean responses. A mask signals when its response differs from that with the empty mask. For the doubled-given-word test the response is the OR of the two bits. Use the $2m$ sides

```math
P_{i,c}(u)=[u_i=c],\qquad c\in\{0,1\}.
```

Read the signal on each side. To *read a word on a mask* $P$ with background $B$, use $m$ experiments. Record bit $j$ as one exactly when the mask $`B\lor(P\land [u_j=1])`$ signals. Default to the empty background. As always, recheck the decoded word on the original predicate and exclude $x$.

1. If some coordinate has two signalling sides, use the first such coordinate and read a word on each of its two sides.
2. Otherwise, if any side signals, read one word on the intersection of **all** signalling sides.
3. Additionally, in the ordinary test only, if the full mask signals and some coordinate has two silent sides, use the first such coordinate. Read a word on the one side with the zero side as background.

Use the union of valid discoveries from these experiments, with the same two-neighbour cap. The background experiment is independent of whether the first two steps found anything.

## Why these experiments suffice

Suppose the two other members of a triple are $y,z$. Call the singleton addition of $y$ visible if the response with just $y$ added differs from the empty response. Every mask including $y$ and excluding $z$ has this response. Every mask excluding both gives the empty response. Even in a doubled test these facts involve at most three accepting words. We place no consistency requirement on doubled tests that include both companions.

If $y$ is visible, it is discovered. In step 1 both sides have to contain a companion, so each contains exactly one. The bit reads on the side of $y$ distinguish it from an empty addition. Otherwise **every signalling side must contain** $y$. If it did not, it would have to contain $z$ and the opposite side would contain just $y$, giving two signalling sides. Because some coordinate separates $y$ from $z$, at least one signalling side excludes $z$. Hence the intersection in step 2 includes $y$ alone among the companions and recovers it. This is precisely the implication needed when comparing two descriptions with one of the two words doubled.

For the ordinary response, suppose the full mask signals. If either singleton addition is visible, a discovery has already been made. If neither is visible, a mask signals exactly when both companions are present, by consistency up to size three. Any separating coordinate has two silent sides. Conversely, two silent sides must separate the companions. The background in step 3 now includes one companion, so the signal on each new mask reads the corresponding bit of the other. This proves that a word discovering nobody has the same ordinary bit in the full triple and alone.

[Linear.lean](Linear.lean) proves the two-sided split, intersection and background implications. It uses the signal as an abstract predicate of the mask. In the doubled tests its only hypotheses on observations are the empty and specified singleton responses. The coordinate sides are asked once with fixed encodings. Arbitrary answers on sides containing both companions do not affect either argument.

## What is counted

Each mask is a coordinate test, a conjunction of at most $2m$ such tests or one additional bit restriction and a possible background. Syntactic construction is direct from the observed bits. The ordinary blank and full probes and the two blank probes on the two copies use four calls in total, sharing the ordinary blank with the doubled-others test. That blank tests the same singleton. In the first round each of the three types uses $2m$ masks. In the second each uses at most $2m$ bit reads, plus at most $m$ extra for the ordinary background test. Each mask costs one, one and two calls respectively. Thus the bound is

```math
4+(1+1+2)(2m+2m)+m=17m+4 .
```

At most seven proposed neighbours are checked, including unsuccessful proposals. The masks within a round can be printed in parallel. For an entire tag check, first observe the proposed vertex, then its at most two retained neighbours. If there was just one neighbour and the reachable set has size three, observe the third vertex as well. If two neighbours were present, any newly reached word outside those three makes the reachable set too large and needs no further observation. Each observed vertex is processed at most once. Consequently there are at most $3(17m+4)$ pick-bit calls, in at most six successive rounds of such calls, and at most $21$ candidate membership checks beyond the original word. Rounds here group independent pick tests. Each test itself may use adaptive oracle calls.

Let $L$ be the bit length of the printed input predicate including charged assignment arity. With two labelled graphs we first print the joint predicate by a constant number of copies of the maps, compositions, comparisons and label tests. With $G$ gates, input bits and output references in the two descriptions this takes $`O(G\log(G+2))`$ bits for a standard indexed binary basis with every wire of an oracle query charged. For an unbounded input oracle gate include its entire list of input references in $G$. Internal wires are evaluated deterministically.

Each derived predicate has one copy of the original circuit, an equality test on $m$ bits, the mask and the appended-bit logic. Allow

```math
B=K(L+m+1)\lceil\log_2(L+m+2)\rceil
```

bits with a fixed sufficiently large $K$ for a query description and its proposed word. This allows renumbering all gates. Let $T(B)$ bound the uniform time of a pick test on input length at most $B$, including all setup, reading the input and writing each oracle query. A conservative sequential bound per proposed tag, after printing the input predicate, is

```math
O\big((m+1)(B^2+T(B))\big).
```

Here quadratic time per description allows copying, indexing, explicit wire evaluation for candidate checks and straightforward handling of the masks. All tag lengths are constant beyond the given pair. All guesses of other words have been avoided. A decoded value is internal work and does not open another passing tag.

### The shared oracle

For the [square-padded blocks](https://github.com/amcnamara/research-complexity/blob/71b65a854ff34f9147bac7cc334655149b933218/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-small-tags/coupling.md), take the fixed circuit evaluation machine with a unary clock polynomial in $B$. Its block code length $d$ is polynomial in $B$ including the public predicate, clock, arity and machine. One pick-bit call writes a membership address of length $`(d+2)^2`$. This cost, as well as any verification of the proposed word, fits $T(B)$ for a fixed polynomial. Direct evaluations of original oracle circuits in the tag checker use the very same $O$. No equality oracle, advice, independent copy of the selector or randomized resource is available.

The stronger oracle requirement is coherent. For example, fix a function on sets at each arity in advance, picking the least word on triples and nothing elsewhere. Fill the blocks by increasing address length with the prescribed picks on their accepting sets. Each block depends only on shorter addresses. This gives a legal oracle even for predicates referring to earlier blocks. The transfer uses no order property of the given picks. Later predicate descriptions can resubmit earlier words at the same arity without changing any required response on the same set.

Under full extensionality one gets an additional invariance. Given the same accepting set and arity, each initial mask defines the same accepting set for the extended predicate across presentations. Equal responses thus give the same next masks, decoded and rechecked neighbours, tie breaks and scores. This applies on every input size. When only small sets enjoy consistency, the proof still gives the correct sums on one and three and the bound on every input. It does not assert this additional invariance. On graphs the old sign and label always come from the original input.

The [earlier separating construction](https://github.com/amcnamara/research-complexity/blob/71b65a854ff34f9147bac7cc334655149b933218/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-small-tags/separation.md) allowed unrelated picks on different codes. For instance, two codes for the same block of three words could each avoid the part probed by its own anchor. The complementary identity in [the discovery proof](discovery.md) would then fail. The new theorem holds for **every** oracle with the specified agreement. With the empty oracle it gives the same conditional statement for an ordinary polynomial time extensional test. It does not produce such a test from arbitrary signed normalization on triples or from an arbitrary description-dependent selector.
