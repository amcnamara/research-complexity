# Counting certificates when two children share a bottom key

**Necessary test for [promise](../../../../../../OBLIGATIONS.md).** The distinct consistent certificates have odd cardinality. More precisely, the signed sum is one when a bottom sign is counted **once per key over the whole verification**. Counting once per child can give seven even with one possible outer sink. This test precedes the construction of any new graph.

## What counts as one answer

There are three tiers. The outer circuit calls child instances. A child circuit can call ordinary bottom instances. A key is the entire input string at the corresponding tier. It determines one explicitly wired instance and reply format. Distinct keys can denote the same graph. Equal keys always have the same width and semantics. All relevant key spaces are finite, even when they have exponentially many elements. Work with canonical formats. A malformed key with a prescribed unique answer can be represented by a fixed one-edge graph and a fixed decoder.

Every circuit evaluation returns both proposals $`(S(x),P(x))`$ and runs all gates in a fixed topological order. At every tier require the [strict source](../../../../../../CONTROL.md) $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$ for every consistent choice of replies. This applies also at names off the source path. A nonzero $x$ is an answer exactly when one of $`P(S(x))=x`$ and $`S(P(x))=x`$ holds. A verifier evaluates the three rows at $`x,S(x),P(x)`$ in that order, retaining repeated visits. Each occurrence is checked.

* A bottom reply is its endpoint name. The full answer for a fixed bottom key must be identical everywhere in this outer verification, including inside different children.
* A child reply is its endpoint name and its full verification record, including every bottom reply in schedule order. Equal child keys must have identical full replies.
* An outer certificate consists of its endpoint name and all child replies in schedule order, including repeated occurrences. Keys are reconstructible from earlier replies. There is no free padding, unused table entry, first-discovery order or extra proof data in a certificate. Its final label may read the whole record. Only this final label is promised to agree on all certificates.

This strengthens the per-child rule in [the earlier construction at 24cf9a1ed](https://github.com/amcnamara/research-complexity/blob/24cf9a1ede039aa24c772ec8edbef9878ee994f7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-consistent-histories/histories.md#all-outputs-multiplicities-and-the-bit). [Hajiaghayi v1, Section 2, p. 2](https://hexagonmath.org/pdf/2612.06984v1#page=2) explicitly allows distinct child verifications to use separate tables. The condition here concerns one proposed outer certificate. Two different certificates need not extend to the same choice function.

## Marginalizing unused choices

Take a full assignment $f$ of one endpoint to each bottom key $b$. At this fixed $f$, each child key $q$ gives an ordinary graph $`J_q^f`$. Take an assignment $g$ of one endpoint name in each $`J_q^f`$. The three evaluations determine its entire reply. Then the outer graph $`U^{f,g}`$ is ordinary too. All choices range over admissible key types with the above guarantees. Equivalently complete unreachable keys by singleton choices of weight one. For this latter convention, reachability must include every query possible in any local evaluation under valid earlier replies. The construction need never decide reachability.

For any such ordinary graph $J$ write $`E(J)`$ for the nonzero endpoints. Let $`\epsilon_J`$ take value $`+1`$ on sinks and $`-1`$ on sources. By counting incoming minus outgoing edges, including all components, $`\sum_{x\in E(J)}\epsilon_J(x)=1`$. Isolates have no sign. Let $`B_b`$ be the graph of bottom key $b$. Define

```math
u(f)=\prod_b\epsilon_{B_b}(f(b)),\qquad v_f(g)=\prod_q\epsilon_{J_q^f}(g(q)).
```

The sum of $u$ is one, and at each $f$ the sum of $`v_f`$ is one. The child answer sets and their sizes can depend on $f$. Consequently

```math
\sum_f u(f)\sum_g v_f(g)\sum_{x\in E(U^{f,g})}\epsilon_{U^{f,g}}(x)=1.
```

Group the terms by the **actual** outer certificate $c$. Let $`Q(c)`$ and $`B(c)`$ be the sets of child and bottom keys used anywhere in it. Fixing the recorded replies on $`B(c)`$ and the child names on $`Q(c)`$ forces every gate input and every row of the recorded verification. First replay each recorded child with those bottom values. Induction in gate order recovers its three evaluations, including each conditional key. Thus its name is legal with the same sign for every extension $f$. Next replay the outer rows under the recorded child replies. All other choices are free. Conversely, producing that certificate forces precisely these recorded values. Each consistent record has an extension, since unused graphs have a nonempty answer set.

Write $`\epsilon_0(c)`$ for the outer sign and $`\epsilon_q(c),\epsilon_b(c)`$ for the signs seen at the used keys, with the tiers distinguished. For a fixed extending $f$, summing over the unused child keys contributes a product of ones. Only then sum over the unused bottom keys, again obtaining one. This gives

```math
\sum_{c}\epsilon_0(c)\prod_{q\in Q(c)}\epsilon_q(c)\prod_{b\in B(c)}\epsilon_b(c)=1.
```

Each summand is a unit sign, so the number of certificates is odd. This identity requires no colour agreement. With agreement the signed mass on the common side is one. It does not provide an efficient representation of the certificates on its own.

## Opposite orders with a conditional overlap

Use three bottom keys $`\alpha,\beta,\gamma`$ with identical three-bit graphs. Each has the edges $`0\to4`$, $`5\to6`$ and loops on the remaining names. Use self proposals on missing sides throughout. Their possible replies are $`4,5,6`$ with signs $`+,-,+`$. Denote the chosen values by $`a,b,z`$ respectively.

Two distinct children $`A,B`$ both have the sole nonloop edge $`0\to1`$ on two-bit names. Each row runs two gates even though their values do not affect those child pointers.

* $A$ asks $`\alpha`$, then $`\gamma`$ if $`a=5`$ and $`\beta`$ otherwise.
* $B$ asks $`\beta`$, then $`\alpha`$.

The outer row visits both children, $`A,B`$ at zero and $`B,A`$ elsewhere. Use the sole nonloop edge $`0\to1`$ if the two copies of the reply to $`\alpha`$ agree, and $`0\to2`$ otherwise. Each choice of full child replies defines a graph with a strict source. All consistent certificates are blue. With separate child tables, $54$ of the $81$ certificates instead give a red endpoint. The children even have unique endpoint **names**. Their full replies vary.

There are $27$ global bottom completions. For $`a\ne5`$ there are six actual records, each with three completions because $`\gamma`$ is unobserved. For $`a=5`$ there are nine, each with one completion. The fifteen records have eight positive and seven negative signs. If one keeps only consistent records but multiplies signs separately within each child, the six in the first case all have sign $`+1`$ since the same two factors occur twice. In the second case the $`\alpha`$ factors cancel and summing the other two signs gives one. The incorrect total is seven. In particular, just deleting inconsistent endpoint records from the per-child construction cannot preserve all surviving orientations and remove every other endpoint.

[The finite check](count.py) enumerates both full completions and the independent child records and compares their images. Run `python3 -B count.py` in this directory. [Mass.lean](Mass.lean) checks the two successive finite sums and the oddness deduction in Lean 4.19.0. Run `lean` on the file by relative path from the repository's `lean/` directory. Its printed declarations use `propext` and `Quot.sound`. The masks in `collapse` specify agreement with the recorded bottom replies and child names. The proof takes as premises the unit sums, the two marginal identities for these masks, and the outer signed count at each completion. The graph argument, factorization and adaptive replay establishing those premises are given above.
