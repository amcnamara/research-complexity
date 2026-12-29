# One common label already encodes the exclusive satisfiability promise

**Consequence for [promise](../../../../../../OBLIGATIONS.md).** A deterministic uniform polynomial-time map forcing the unique common bit at every other endpoint would imply both

```math
\mathsf{NP}=\mathsf{coNP},\qquad \mathsf{NP}\subseteq\mathsf{SPP}.
```

This holds even on a pair of identical fixed matchings with variable label circuits. The writer may inspect both entire descriptions, introduce arbitrary components and have no correctness requirement off promise. The conclusion already applies to ordinary circuit outputs before restricting locality. It is a necessary condition, with no separation of those classes assumed.

There is a sharp converse **at the level of certificates**. If the target need only supply polynomially verifiable bit witnesses on every input, the exact condition is the first equality. If those witnesses must also carry signs of total weight one, the exact condition is the conjunction above. In both cases **every actual witness** has to give the right bit on the promise. The converse leaves open the construction of a graph.

## The two descriptions

Use [mutual edges](../../../../../../CONTROL.md), source zero, and binary circuits $`S_i,P_i,L_i`$ for each input. An answer $x$ is nonzero and satisfies just one of $`P_i(S_i(x))=x`$ and $`S_i(P_i(x))=x`$. Write $`C_i`$ for the labels attained at answers. Given circuits $U,V$ with Boolean outputs, define a matching for each. For $U$ take words $(z,t,p)$ with $z$ an input of $U$ and $t,p$ bits. Set

```math
S(z,t,p)=(z,t,1),\qquad P(z,t,p)=(z,t,0),\qquad L_1(z,t,p)=t\land U(z).
```

For the second matching use the same rules and $`L_2(z,t,p)=\neg(t\land V(z))`$. Pad input arities if necessary. Both sources satisfy $P(0)=0$, $`S(0)\ne0`$, $P(S(0))=0$. The only edges join each port zero to the corresponding port one. Every nonzero word is an answer. Both ends of a disconnected edge have the same label. Only the root edge contributes to the signed label counts after excluding zero.

Write $`u=[\exists z:U(z)=1]`$ and $`v=[\exists z:V(z)=1]`$. A red label is common exactly when $u=1$, and a blue one exactly when $v=1$.

| $u$ | $v$ | $`C_1`$ | $`C_2`$ | Common labels |
|---|---|---|---|---|
| 0 | 0 | $`\{0\}`$ | $`\{1\}`$ | None |
| 1 | 0 | $`\{0,1\}`$ | $`\{1\}`$ | $`\{1\}`$ |
| 0 | 1 | $`\{0\}`$ | $`\{0,1\}`$ | $`\{0\}`$ |
| 1 | 1 | $`\{0,1\}`$ | $`\{0,1\}`$ | Both |

The other two promised support pairs in the general problem are two equal singletons. They force their common value. The matching subfamily alone already suffices for the lower implications. Its two root neighbours always present the same words, labels $(0,1)$ and sink orientations. Even a list of repetitions of that observation is compatible with either forced bit. The signed red counts in the two factors are always $0,1$ as well. This rules out any fixed relabelling of the [independent tuple product](https://github.com/amcnamara/research-complexity/blob/0eb6bbbcb294ec30b0b4eff356935c8220f2d589/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-labels/product.md) using just the observed words, labels and orientations. The argument below allows inspection of the circuits too.

Conversely, on **any** source pair, make $U$ check two proposed answers of colour one, one from each graph, and $V$ check the analogous pair for zero. Each checks the full endpoint predicate and both labels. The two circuits have exactly the above feasibility flags. Thus the common-bit problem and the circuit form of xSAT reduce to each other with both free cases preserved. For the CNF form, a variable per gate and the at most four clauses excluding its locally wrong outputs, together with a true output clause, preserve feasibility. Any promise with separate polynomial witnesses for yes and no reduces to the same two-circuit test by fixing the public input in the two verifiers. There is no assertion that the two witness languages are disjoint outside the promise.

**Price.** Let $R$ be total vertex or predicate input width plus total binary gates, including the labels, in the source of either comparison. Each gate uses two names and a four-bit table with padding, and each circuit output uses a name. The two added bits and a constant number of extra gates per factor suffice in the matching direction. In the other direction, two copies per map for the compositions, linear equality tests, output tests and the labels cost $O(R)$ gates and output references. Constantly many circuits and headers therefore take $`O(R\log(R+1))`$ printed bits in either direction. All constructions are deterministic and polynomial in the explicit input bits. The varying labels can also be placed first on actual locality-two inputs by the [label encoding](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md), with its [pinned review](https://github.com/amcnamara/research-complexity/blob/aa590aa95730184a9e502180db0488ef9d6131aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-two/review.md). This optional transfer has the same asymptotic price and preserves both mixed cases. The fixed matching claim uses the original separate labels.

## Why off-promise inputs matter

A total polynomial witness relation here means a deterministic polynomial-time check on $(x,b,w)$ with polynomial witness length, where $x$ is the full description pair, $b$ is a bit and $w$ is the rest of the witness. It satisfies two conditions.

1. On **every** input at least one pair $(b,w)$ passes.
2. With a unique common bit, all passing pairs give that bit.

This is a TFNP relation with a bit readout. In the signed version each passing pair has a polynomial-time sign in $`\{-1,1\}`$. Sum the signs of all passing pairs **once each**, using a unique padding convention. Require total one on every input.

A proposed graph writer gives the signed version. On a well-formed source-valid output, use exactly one witness per other endpoint, with its first bit, sign $+1$ for a sink and $-1$ for a source. Each mutual edge, including a loop, contributes equally to total indegree and outdegree. Removing the source of divergence $-1$ leaves weight one. Isolates are never counted. This proof needs no agreement. On malformed or source-invalid output use just one dummy witness of bit zero and sign $+1$. Detect these failures by syntax and the three source checks. A polynomial clock can handle failure to produce an output. No dummy is admitted on a valid output, even when mixed. In particular there is no test for the common-bit promise.

For fixed $K$ and output width $m$, a padded record costs $`K\lceil\log_2(m+1)\rceil+2^K`$ bits per coordinate of each map, plus a width header for the graph. The witness needs $m$ endpoint bits plus a tag and the reported bit. Recompute the writer and the necessary proposals directly from these records in polynomial time. This charges the complete output and its wiring. The same checks on acyclic circuit outputs take polynomial time in their full gate lists. Uniformity is used here. Merely promising small nonuniform output circuits would not give this uniform verifier.

## Certificate argument for necessity

Take any polynomially balanced Boolean verifier with a fixed public input and $n$ witness bits, padded canonically. Its restriction tree has one node for each witness prefix. Call a node live when its predicate accepts some remaining suffix. The two child predicates are obtained by fixing the next bit to one for $U$ and zero for $V$. They are ordinary circuits of polynomial size. Form the two matching descriptions at that node. There is no need to print the tree.

A rejection certificate consists of a root-to-leaf word, one accepted bit witness for each of its $n$ steps, and a rejecting leaf. Require the reported bit at each step to be that step of the word. The verifier reconstructs only the indicated restrictions. If one child is live, every allowed step from the parent leads to a live child. This uses the promise when exactly one child is live, and holds automatically when both are live. Thus a live root has no rejection certificate. At a dead parent both children are dead, and totality provides at least one step witness. Induction to depth zero gives a rejection certificate for every dead root.

Only $n$ polynomial-size records are used. For example, with at most $B$ bits in each matching pair and witness bound $p(B)$, the certificate needs $O(n(1+p(B)))$ bits after fixed padding and $n$ polynomial checks, apart from evaluating the final leaf. The restrictions can be made by unrolling the verifier for its polynomial clock once per indicated node and fixing the prefix inputs. Hence every NP language has complement in NP. **Totality on the two-empty case is essential.** A witness of membership in the common support by itself can disappear there.

For the signed version let $`w_b`$ be the sum of weights of the allowed steps with bit $b$ at a given node. These are integers of either sign and $`w_0+w_1=1`$. Count rejection certificates with weight equal to the product of their step signs. Write $D$ for the resulting sum at the node and $`D_b`$ for the child sums. Expanding over the first step gives

```math
D=w_0D_0+w_1D_1,\qquad D_{\rm leaf}=[\text{leaf rejects}].
```

A live node has no rejecting transcript, so $D=0$. At a dead node both child sums are one by induction, giving $D=1$. Neither off-promise case requires a consistent answer across copies. The signed count is a GapP function, namely the difference of the two counts of polynomially verifiable transcripts with positive and negative sign. Its complement $1-D$ is also a GapP function and equals the original membership indicator. This proves the SPP containment without any assumption on the number or lengths of detached paths.

## Exact converses for the two relaxations

Suppose $`\mathsf{NP}=\mathsf{coNP}`$. Complete the decision by the predicate that red is common, defined as false on syntactically invalid inputs. This predicate has NP witnesses by checking the two red endpoints. Its complement then has NP witnesses too. Use the verifier for the asserted bit, with a fixed polynomial length for $w$. At least one witness exists on every description and only one bit ever passes. This proves the unsigned converse.

Suppose also $`\mathsf{NP}\subseteq\mathsf{SPP}`$. For this completed verifier $R$, the predicate

```math
E(x,b,w)=[\exists w'\lt_{\rm lex} w:\ R(x,b,w')=1]
```

is in NP, considering only the prescribed witness length. Its indicator is therefore a difference of two polynomial witness counts. For **each** actual witness $R(x,b,w)=1$, give one tagged positive copy and the terms of that difference with their signs reversed, using disjoint tags and unique padding. The weight of the group is $1-E(x,b,w)$. The first witness has weight one and each later group has weight zero. All terms, even those that cancel, are attached to actual witnesses for the same correct bit. No witness has to be recognized as first by the verifier. Every term can be checked in polynomial time. This proves the signed converse.

The missing implication is a uniform realization of signed certificates by polynomial circuits for two mutually checked directions. Equality of the totals does not specify how to route cancelled terms or exclude extra endpoints. This argument supplies neither that construction nor a separation of the complexity classes.

## Checks and prior scope

[Support.lean](Support.lean) checks the source, all nonzero words, common-label equivalence, rejection-certificate equivalence and signed recurrence on arbitrary finite depths. `reject_iff` reports no axioms. `valid`, `all_but_root` and `common` report `propext`. `exact_mass` reports `propext`, `Classical.choice` and `Quot.sound`. Expanding the signed transcript count, compiling predicates, time bounds and the two complexity-class converses are written arguments.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Support.lean")
node graph/github_math.cjs "$D/support.md"
```

[Goldreich, TR05-018, Section 5.1, Theorem 5.1](https://eccc.weizmann.ac.il/report/2005/018/download/#page=19) attributes the xSAT comparison to [Even, Selman and Yacobi (1984), Theorem 4](https://doi.org/10.1016/S0019-9958(84)80056-X). The subsequent discussion of Theorems 5.2–5.3 distinguishes certificates on promised queries from stronger guarantees elsewhere. [Megiddo and Papadimitriou (1991), Theorem 2.1](https://theory.stanford.edu/~megiddo/pdf/papadimX.pdf#page=6) give the classical total-search obstruction. A [previous comparison of public histories](https://github.com/amcnamara/research-complexity/blob/8f6a41d96025003ef52238d91fa0380d313a00d8/branches/testing-the-public-access-transfer-against-exact-forced-decisions.md) also applies xSAT and distinguishes polynomial refutations. [Fenner, Fortnow and Kurtz (1994), Definition 5.1](https://www.cse.sc.edu/~fenner/papers/gaps.pdf) give the exact gap convention for SPP. These sources motivate the comparisons. The fixed matching, signed count and characterization above are derived directly. No priority or independent review is claimed.
