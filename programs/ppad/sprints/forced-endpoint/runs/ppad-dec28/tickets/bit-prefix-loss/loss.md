# What an easy colour says about physical vertex prefixes

**Finding for sharing.** Already at locality two, the proposed implication for *every* easy-root family is equivalent to $`\mathrm{NP}\subseteq\mathrm{P}/\mathrm{poly}`$. The same equivalence holds on a single natural promise with a zero-gate root. The source goes directly to a sink. There may be **at most one** additional path, also a single edge. Cycles and isolates are harmless. The uncertainty about whether that pair is present matters. If it must be present, a different, two-sided unique certificate condition is exact.

This is an equivalence of nonuniform size bounds. It gives neither an unconditional expensive frontier nor a lower bound for the forced colour. It removes the arbitrary label order used in the [earlier comparison](../bit-reconvergence/sharing.md#what-changes-for-blocks-of-endpoint-labels). See the [construction and checks](blocks.md) and [comparison record](evidence.md).

## The price being tested

Use the [source, mutuality and agreement conditions](../../../../../../CONTROL.md). Fix $K$, width $m$, and the [complete fixed-width printout](blocks.md#exact-layout) of length $N$. Fix any set $D$ of promised rows. A family can select one such set at each width. The ordered tree starts at the single bit $1$ and appends the **next vertex bit** at every split. Prefix $u$ has column $`E_u`$ indicating some red endpoint with that prefix. The source is blue. Multiple endpoints may occupy different blocks of a row. The root is the forced colour.

For nodes $T$ let $`C_D(T)`$ be the least gate count for all their columns together. Use binary AND and OR and unary NOT, free constants and input bits, and unrestricted fan-out. The inputs are all $N$ bits, including every table, name and header. A gate costs one regardless of its uses. There is no free computation, randomness, or error on $D$. Each optimum may change the DAG and its behavior everywhere outside $D$. Write

```math
\begin{aligned}
H_D&=\max_u C_D(\{u\}),\\[0pt]
\delta_D(T)&=\min_{u\in T}
\bigl(C_D(T)-C_D(T\setminus\{u\})\bigr).
\end{aligned}
```

For any $`k\ge1`$, let $`\Delta_k`$ maximize this minimum over $k+1$ incomparable nodes on one or two consecutive levels. A frontier here need not cover all leaves. Let $`\Lambda_k`$ use a **single** level and allow any size from $k+1$ to $2k$. Empty maxima are zero. A duplicate output permits a zero-cost deletion. A singleton costs at most $`H_D`$.

**Quantitative comparison.** For either $`Z=\Delta_k`$ or $`Z=\Lambda_k`$,

```math
Z\le H_D\le kL+k(m-1)(1+Z),\qquad L=O_K(m^2).
\qquad (1)
```

For the left bound append a fresh copy of a missing column to an optimal circuit for the rest. For the right bound a fixed vertex test costs at most $L$. Decode each name against all coordinates by a shared binary tree of equality tests with $O(m)$ nodes. Each such decoder selects a bit of the vertex, then of the appropriate first-round result for the two compositions. These selections cost $O(m)$ gates per name. There are $`O_K(m)`$ names. Each table lookup costs a constant at fixed $K$. Compare both compositions to the vertex and take exclusive OR. No test of the global promise is charged.

Start at **any** node, including a maximizer of $`H_D`$. A split replaces a demand by its two children. In reverse one OR restores the parent, even if the two child events overlap. Bound the old joint cost by the new one plus one. The following two arguments charge decreases in the joint optimum. The [four-row check](evidence.md#adding-a-promised-row) illustrates why the row set stays fixed.

1. For $`\Delta_k`$, process one current-level demand at a time. Whenever the size becomes $k+1$, discard one demand attaining the minimum loss. It may be an unprocessed parent. At most $k$ parents are split per level, since every split removes a current-level parent. This is the [adjacent-level argument](../bit-reconvergence/sharing.md#a-deletion-test-on-one-tree) at `d717ca7da893cf804135af4d939a81f3362919b0`. The most recently created siblings are both present before each deletion. Hence the bound holds even if tested groups must contain a sibling pair on their deepest level.
2. For $`\Lambda_k`$, split the entire current level of demands before deleting. At most $2k$ outputs are requested. While there are more than $k$, discard one with minimum loss in the **current** group. At most $k$ such steps are needed, all at the same depth. [Level.lean](Level.lean) checks the cost accounting for this version.

Each round adds at most $k(1+Z)$. The final group of at most $k$ leaves costs at most $kL$ together. This proves (1). There is no assumption that savings from two deletions add in the original circuit. The argument requires only successive inequalities between optima on the **same** rows.

Consequently polynomial boundedness of either statistic for **one** polynomially bounded positive $k=k(N)$ implies a polynomial bound on *every* individual prefix and hence on every minimum deletion, uniformly in the group size. Conversely a failure of polynomial boundedness for $`H_D`$ forces a failure for both statistics for **every** such choice of $k$. For each exponent and arbitrarily large lengths one then has a group for which *each* deletion costs more than that power of $N$. This gives no efficient way to name a group.

## A sharp component test

Write $`\mathcal M_j`$ for all promised rows whose open paths are the source edge and exactly $j$ additional single edges. Write $`\mathcal M_{\le1}=\mathcal M_0\cup\mathcal M_1`$. No extra tag identifying the case is supplied. Allow cycles of any length and isolated vertices. On all three domains the root is the colour of $S(0)$, the first entry of its colour table, at a fixed printed position. Both colours are allowed.

Fix any $`K\ge2`$. The following are equivalent.

1. $`\mathrm{NP}\subseteq\mathrm{P}/\mathrm{poly}`$.
2. On **every family** $D$ with a polynomial-size root, every polynomial-size frontier has polynomial minimum deletion cost.
3. On $`\mathcal M_{\le1}`$ the deletion bound holds, even if required only for one polynomially bounded choice of $k$ in either test of (1).

**Upper bound.** Under item 1, one $`\mathrm{NP}`$ language gives small circuits on every family, with or without a hypothesis on the root. Its input is a description and a prefix padded to width $m$ with an explicit prefix length. Check syntax, and use one vertex as witness for agreement with the prefix, red colour and exclusive mutuality. The description and prefix together have length $O(N)$. Hardwiring a prefix gives a common polynomial bound on $`H_D`$ with no dependence on the number of possible prefixes. This proves item 2, which implies item 3 by the printed root.

**Lower comparison.** First ignore the bound on additional edges. For any polynomial-time verifier with polynomial witness length take a polynomial-size fan-in-two circuit family for the verifier. Use the [projection](blocks.md) with $b=1$. The prefix $110$ is its existential acceptance column while the root is constant. Every position in the printout is a constant or a bit of the verifier input. Thus the optimum for $110$ on any containing domain is at least the original acceptance price. This already gives the unrestricted-family implication back to item 1.

To prove it from item 3 alone, specialize the verifier to checking a proposed satisfying assignment of a **described circuit**. Use [the encoding on page 5 of Ben Daniel, v1](https://arxiv.org/pdf/2610.11432v1#page=5). At description length $n$ it has at most $n$ input variables. Use $h=n$, require unused witness bits to be zero, and use deterministic circuit evaluation with no guessed auxiliary trace. Reject malformed descriptions on every witness. This preserves the exact number of assignments. Restrict $x$ to the promise of zero or one assignment, with malformed strings in the zero case. The resulting rows have one or three other endpoints, all red. They belong to $`\mathcal M_{\le1}`$ at one width for this $n$, with $`n\le N\le\mathrm{poly}(n)`$. Pad with inert constant gates to a strictly increasing polynomial width in $n$ if needed. No test for whether $x$ meets that promise occurs in the printing.

By (1) on **the whole** $`\mathcal M_{\le1}`$, item 3 bounds its single prefix $110$ polynomially. Restrict that one output to the projected rows. The result is a polynomial-size promise circuit for distinguishing zero from one satisfying assignment. The known [nonuniform Valiant–Vazirani implication, Ben Daniel, Lemma 9.1](https://arxiv.org/pdf/2610.11432v1#page=15) gives item 1. Its premise permits arbitrary answers on multi-solution inputs. The polynomial loss in that implication uses fixed advice for each length and does not require recognizing the promise. This proves the claimed equivalence. The unrestricted family comparison requires no isolation theorem.

The same argument pins the obstruction even on a **fixed red subfamily with no cycles**, a fixed source edge per length, and only the input cells varying. On this projection family restrict attention to the subtree at $110$ and stop after $h$ witness bits. Its leaves check the original verifier at fixed witnesses and cost at most $B=O(g)$ for $g$ gate cells. Write $A$ for the optimum promise acceptance price on $x$. For the two tests confined to this truncated tree one has

```math
A\le kB+kh(1+Z). \qquad (2)
```

This follows by the same descent and the exact price-preserving substitutions. In the zero-or-one case the incomparable outputs here are mutually exclusive on every row. Even so, subject to $`\mathrm{NP}\not\subseteq\mathrm{P}/\mathrm{poly}`$, there must be frontiers inside this **one phase** with superpolynomial minimum deletion loss. The other phase is a perfect copy on these rows. Picking the two phases themselves would miss the obstruction. For larger domains including the full agreement promise we use (1) again after transferring the *single* prefix lower bound. No monotonicity of deletion losses in the row set is needed.

## Knowing the number of edges

With **no** extra edge, $`\mathcal M_0`$ has $`H_D=O(m)`$ unconditionally. A prefix only tests the corresponding bits of the one head $S(0)$, all available at fixed positions.

With **exactly one** extra edge the following condition is necessary and sufficient for the same polynomial deletion conclusion on $`\mathcal M_1`$, still for $`K\ge2`$.

> Every promise problem with a polynomial-time unambiguous verifier for each side admits polynomial-size exact promise circuits.

Here the two verifiers together have precisely one accepting witness with its side tag on each promised input, and the tag gives the correct side. They can misbehave elsewhere. This is the nonuniform containment for $`\mathrm{PromiseUP}\cap\mathrm{coPromiseUP}`$.

* For sufficiency, the padded prefix question has such verifiers. Guess the unique additional source, verify it, and test the prefix on that source, its successor and $S(0)$. These are the three eligible endpoints. Accept for the indicated side only. More generally, with exactly three other endpoints on paths of any lengths, the uniquely sorted triple itself certifies either side, as in the [multiplicity analysis](../bit-multiplicity/proof.md#what-the-verifier-counts). Apply the stated condition to this one promise problem and hardwire the prefix.
* For necessity, put the side bit first in the witness, followed by the accepting string for that side with a canonical length and padding. On promised inputs there is exactly one accepting tagged witness. [The construction](blocks.md) has exactly one extra edge. Now $1101$ is the original yes bit, because the fourth physical bit is the side tag. Apply (1) on $`\mathcal M_1`$ and substitute the projected rows.

Hence even the bound on the **full** exactly-three domain is equivalent to this condition. The same necessity uses its contained projection family. No separation between this condition and the one for an optional edge is assumed. Supplying the count as an input would change the comparison.

## Locality one

At $K=1$ every physical prefix has price $`O(m^3)`$ on the entire promise, unconditionally. The following direct count uses the unary composition observation from [Lee, Theorem 4.1(1a), pp. 10–11](https://zenodo.org/api/records/25293698/files/Main.pdf/content#page=10) and the [affine support observation](../bit-width/width.md#why-only-blue-here).

Use a variable $`v_i`$ per vertex coordinate and an anchor $`v_0=0`$. Each coordinate of each composition is a constant or one literal. Its equality to the corresponding coordinate has form $`v_i\oplus v_j=e`$, allowing the anchor and either sign $e$. Let $A$ and $B$ consist of the equations for $P(S(v))=v$ and $S(P(v))=v$, respectively, adding the fixed prefix equations to **both**. The prefix column asks whether their solution sets differ.

For each system take the undirected graph on signed copies $`(i,d)`$ representing $`v_i\oplus d`$. An equation links $`(i,d)`$ with $`(j,d\oplus e)`$ for both signs. Along a path the represented bits are equal. If opposite copies of some index are connected, the system is inconsistent. Otherwise connected components come in distinct complementary pairs. Assigning opposite values to each pair, respecting the anchor, gives all solutions. In this consistent case two copies are equal in all solutions exactly when connected. Distinct components are either forced opposite or their relative value can vary, even with the anchor. Thus the solution sets coincide just when both systems are inconsistent, or both are consistent and have identical connectivity matrices.

For the gate count, represent a unary output by flags for the $2(m+1)$ possible literals, using the anchor for constants. Name comparisons and table tests for both input maps cost $`O(m^2\log(m+1))`$. Composing flags by a disjunction over intermediate indices and two signs costs $`O(m^3)`$, including the rule that the anchor maps to itself. The two adjacency matrices then cost $`O(m^2)`$. Reflexive transitive closure on $2(m+1)$ vertices takes $`O(m^3)`$ binary gates by the recurrence allowing one further intermediate vertex at each stage. Testing conflicts and matrix equality costs $`O(m^2)`$. This argument also permits arbitrary unary wirings. The left bound of (1) finishes the claim.

## Scope of the obstruction

For $`K\ge2`$ even on the **full** forced-bit promise, polynomial deletion is equivalent to $`\mathrm{NP}\subseteq\mathrm{P}/\mathrm{poly}`$ by projection of a single prefix and (1). Thus a converse posed **only on that full domain** is equivalent to the open implication from polynomial circuits for that particular forced colour to $`\mathrm{NP}\subseteq\mathrm{P}/\mathrm{poly}`$. The matching family need not preserve the difficulty of the full root. On it the zero-gate answer ignores all optional endpoints. A proof of large physical-prefix losses alone would still need a reason that an optimal full-domain separator has to pay for those blocks. The descent runs in the other direction.

A distinct next test is the promise of exactly one other endpoint with an unrestricted source path. The sorted certificate gives the two-sided upper implication there. The extra pair used in the reverse comparison is forbidden. A converse would need a different way to put a two-sided witness tag into the one terminal without exposing it in the printout.
