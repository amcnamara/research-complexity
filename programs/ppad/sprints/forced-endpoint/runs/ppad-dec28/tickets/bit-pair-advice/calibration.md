# Calibrating a menu for canonical End-of-Line

**UNIFORM · [uniform obligation](../../../../../../OBLIGATIONS.md) · candidate.** For two uniform tests, constants and complementation leave at most **one advice bit per length**. For $q$ uniform tests, any polynomial block of jointly forced labels has a uniform list of at most $q$ possible answers, even on different instances. These are ordinary implications for the explicit canonical pair. The common profile data alone need not identify the right item. With oracle gates even a machine that can see every description and inspect the underlying oracle can fail, as shown in [the single-oracle proof](oracle.md).

## One menu, one length, all descriptions

Take the [canonical pair](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md) of the total End-of-Line relation $R$ with padded witnesses. An input $`u=(I,C)`$ is on side $b$ when **every** witness for $I$ gives $`C(w)=b`$. Use the failed-forward or nonzero failed-reverse convention and a fixed dummy on malformed relation instances. An ill-typed pair has no requirement. A mixed predicate can receive either bit without a consistency requirement across distinct inputs. The procedure need not decide whether an input is promised.

Let $`F=(F_1,\ldots,F_q)`$ for fixed $`q\ge1`$, with one deterministic program and one polynomial clock per test on the full input. Use the [same-width criterion](https://github.com/amcnamara/research-complexity/blob/c61f6d16c518006dcc4c057cbeedf36e08f12df4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-large-rank/canonical.md#finite-menus-have-different-quantifiers) here at a fixed **encoded length** $m$. No two opposite promised inputs at $m$ have the same profile. Equivalently,

```math
\forall m\ \exists D_m:\{0,1\}^q\longrightarrow\{0,1\}\ \space
\forall u\in A_b,\ |u|=m,\qquad D_m(F(u))=b\quad (b=0,1).
```

Allow finite initial exceptions throughout by a fixed lookup. Each $`D_m`$ must work on every instance, predicate and representation of that length. It need not be constructible. This is stronger than merely requiring some decoder separately for each input or instance. A length-dependent list of programs with unbounded descriptions is outside the hypothesis.

Use an explicit circuit syntax with room to pad. For example, frame an encoding by a unary bit length, delimiter, payload and trailing ignored zeros. For any fixed polynomial payload bound $p(N)$, length $`h(N)=2p(N)+1`$ then suffices for all payloads together. Another option is a layout with fixed field capacities and ignored gates, including the fields for the instance, the predicate and wire names. The capacities, gate count and index widths then depend only on $N$. A polynomial-time decoder of any other explicit input syntax can first print this supported syntax, with the cost included. The assumption on all encodings suffices. For an assumption on just **one** syntax, we require padding or a promise-preserving printer to a single eligible length per source length. An unrestricted variable-length reduction by itself gives no such transfer of advice.

In each use $N$ is the total original length, including every supplied witness predicate, index, gate, list entry and padding bit. All printers below run in fixed polynomial time. Increase $p$ to cover their output, take $h$ increasing and pad all requests of that application to $h(N)$. If the original width is specified by a fixed layout, replace $h$ by its full printed length. Given test exponents $`e_i`$, use timeouts $`(h(N)+2)^{e_i}`$ with default zero. An exponent can absorb clock constants, and the fixed programs can be run directly or simulated with polynomial overhead. A call to the whole vector thus takes polynomial time with exponent depending on the actual programs. No uniform upper limit on those exponents is used.

## What constants and complements determine

At $`m=h(N)`$ obtain two distinct anchor profiles $`a_0,a_1`$ by queries with the two constant predicates on an obvious fixed valid instance. The entire printed anchors depend only on $N$. On input $`(I,C)`$ additionally obtain $u,v$, the profiles for $C$ and $`1-C`$ on **the same** $I$. On either promise side these have opposite labels, hence $`u\ne v`$. If either hits an anchor, the answer follows. On a mixed input ignore any tie or inconsistency by a fixed convention.

* If the four observations span at most three distinct profiles on every promised input, this already gives one uniform separator. The same local rule works with constant predicates on $I$ itself under the analogous bound.
* Suppose the profile alphabet is a known ordered set of $s$ names containing every profile, with $`s\ge 2`$. Remove the two global anchors. Supply the labels of all remaining names except the last as advice, in the resulting order. When both $u,v$ are unanchored and distinct, one is labelled by this advice, so infer the answer. This uses at most $`\max(0,s-3)`$ bits per original length. The list of unlabelled names depends only on length because the anchors do. Arbitrary $q$ tests permit $`s=2^q`$.
* Thus one test needs no advice and **two tests are equivalent to one advice bit**. The converse runs a single advised program twice with the two possible advice strings, under its fixed clock. One coordinate is correct for the entire length. More generally, $a$ advice bits give $`2^a`$ tests, so existence of some finite menu is equivalent to existence of some constant advice bound.

In the four-profile exceptional case for two tests, the two remaining labels must be opposite. Both orientations are consistent with these local observations. A uniform polynomial-time rule identifying their orientation at the relevant lengths would finish the two-test argument. A fresh choice of orientation per length cannot be built into a finite program without a further reason.

## A product for all the predicates at once

A block may give many predicates on a common witness, or a joint circuit on several independent witnesses. Here is an explicit way to reduce the latter to the former. It also specifies which witnesses can be shared. For each valid component of width $n$ take the [signed matching](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md#removing-the-supplied-circuit). Use $`+x`$ for every name and $`-y`$ for every nonzero name. Match them just when $`S(x)=y`$ and $`P(y)=x`$. A free positive is exactly a forward failure, including $`S(x)=0`$ since $`P(0)=0\ne S(0)`$. A free negative is exactly a nonzero reverse failure. If both failures occur, both decode the same unsigned answer. For a malformed component use a single free positive with dummy decoding.

Take tuples of these signed vertices, with sign the product of signs. If some component is matched, change the **first matched component** to its partner. That component stays first matched, so this is a fixed-point-free involution on these tuples, reversing sign. The unmatched tuples decode onto exactly the Cartesian product of witness sets. Each component has positive count minus negative count one, so the tuple imbalance is also one.

Number positive and negative tuples separately from zero. The number of each sign on any suffix follows by multiplying total counts and using imbalance one, or by two-state dynamic programming. The bit lengths are linear in the sum of the component widths and the list length. To rank or unrank lexicographically within a sign, group by first sign and unsigned name. The size per name is the suffix count for the needed sign. Skip empty groups, then use integer arithmetic on those counts and continue on the suffix. This takes polynomial bit complexity and uses no iteration over all names.

If there are $M$ positives, call them $`P_0,\ldots,P_{M-1}`$ and the negatives $`H_1,\ldots,H_{M-1}`$ after a shift of their indices. Add the new source $`H_0`$. Print edges $`H_i\to P_i`$ for every $i$ and edges from positives to their matched negatives. Use self proposals on missing sides and loops on unused bit strings in a width sufficient for $`2M`$ names. Encode $`H_0`$ as zero. Every designated tuple vertex participates in the first set of edges, and unused names are balanced. Thus the permissible answers are exactly the free tuples. Circuits for ranking, partner tests and decoding have uniform polynomial size by unrolling the displayed polynomial operations, including the original proposal evaluations. Canonical witness padding can be restored in the decoder. Malformed components can be recognized by syntax and the two source tests. In the oracle variant one can instead use the [direct tuple interface](oracle.md#1-the-interface-and-the-clocks).

Consequently any Boolean predicate of the tuple can be applied to the decoded witness. To share a witness between tests, reference the same component in the joint circuit. To allow independent copies, include that component separately. No cross-query consistency of mixed answers is used.

## A sharp list for a block of forced bits

Let a polynomial-size joint circuit $V$ have $r$ output bits, each constant on all valid tuples, giving an unknown word $`v_*`$. This includes a list of unrelated promised pair inputs, with one output per input. There is a **uniform**, unadvised polynomial-time list of at most $q$ words containing $`v_*`$. Its entries can depend on the input.

Start with the empty prefix. At step $t$, extend each retained prefix by both bits to make a set $H$ of at most $`2q`$ distinct words of length $t$. For every map $`g:H\to\{0,1\}`$ ask the menu for the predicate applying $g$ to the first $t$ bits of $V$, with default zero outside $H$. The predicate uses at most $`2q`$ equality tests on $t$ bits and a disjunction. Let $`p_g`$ be the profile. Retain $`v\in H`$ exactly when

```math
\forall g,g',\qquad p_g=p_{g'}\ \Longrightarrow\ g(v)=g'(v).
```

The true prefix passes by induction since all those questions are forced. If $k$ words pass, every assignment of bits on those $k$ words occurs as a restriction of some $g$. Two distinct restrictions must have distinct profiles by the test for a retained word on which they differ. Thus $`2^k\le 2^q`$, proving the bound and maintaining the induction. For an alphabet of size $s$ the bound is $`\lfloor\log_2 s\rfloor`$. One may require consistency with earlier profiles at the same padded length too. It is unnecessary for this count.

Use at most $`r\,4^q`$ evaluations of the vector and $`r\,16^q`$ pairwise comparisons of profiles and restrictions. A single payload bound covers the product, $V$, decoder, the extra $`O(qr+1)`$ gates with explicit wire indices, and all possible retained words. Thus one $h(N)$ works even across the adaptive steps. For fixed $q$ the total time is polynomial, including all $q$ clocks. For off-promise inputs one may truncate at $q$ in each round and use a fixed fallback for an empty list.

This eliminates advice whenever a polynomial-time consistency test accepts the correct block and rejects every incorrect candidate, or when all surviving candidates agree on the bit of interest. For example, if all witnesses map to the same efficiently checkable label and no other label passes the check, verification selects it. An arbitrary list index could depend on the **input**, so the list bound alone gives no $`\lceil\log_2 q\rceil`$-bit advice bound **per length**. And a block with mixed coordinates need not have a common word compatible with a choice of answers to those coordinates. The promise on the entire block matters.

## A local failure already on nonempty sets

Consider a model hiding the valid witness set. World $`i\in\{0,\ldots,q-1\}`$ permits exactly the two witnesses $`(i,0),(i,1)`$ for every component. For every predicate $C$, including a joint predicate on any requested product, return the **same** profile in all worlds,

```math
F(C)_j=C\big((j,0),\ldots,(j,0)\big),\qquad 0\le j\lt q .
```

Use the requested number of arguments. The $i$-th coordinate is correct everywhere in world $i$, using the very same projection at every length. Mixed predicates within each world pose no problem. Constants, complements, arbitrary joint predicates, repeated queries, padding and adaptivity all give identical observations across worlds. In particular for two worlds the constants give $00,11$ and the first tag bit and its complement give $01,10$. All four profiles are needed. For general $q$, the binary tag word has $q$ distinct possible forced values, so a list guaranteed to contain the correct word in every compatible world must have at least $q$ entries. Every Boolean function of the tag is available, so $`2^q`$ distinct profiles are necessary by the same counting argument.

This is a counterexample to calibration from profiles **alone**. It hides the verifier. An ordinary explicit instance has a fixed verifier, and an algorithm could inspect it. Even a verifying test on the two named representatives would distinguish the two local worlds. The [oracle argument](oracle.md) and its [fixed-size hierarchy](hierarchy.md) address this objection with an entire explicit oracle circuit, one common recursive oracle and arbitrary polynomial-time computations, without resolving the original unrelativized question.

## What remains for one machine

The relevant positive target is a single program and some fixed polynomial exponent that work on all explicit promised inputs, at every length up to finite patching. The menu, the list, or an implementation correct only on a fixed restricted family does not supply that program. The [cross-width profile criterion](https://github.com/amcnamara/research-complexity/blob/c61f6d16c518006dcc4c057cbeedf36e08f12df4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-large-rank/canonical.md#finite-menus-have-different-quantifiers) still suffices if one fixed decoder works across all sufficiently large lengths. A possible next test for ordinary advice removal is to use the explicit implementations of both the verifier and the two tests to orient the remaining two names in the four-profile case. Such an argument must exploit a property lost when gates can read a shared oracle, or narrow its premise.
