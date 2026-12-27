# Exact disagreement sizes with two names and a successor

**SYNTH · [symmetry](../../../../../../OBLIGATIONS.md) · candidate for independent review**

**Yes for all three input classes.** Given a two-variable sentence $`\theta(E,S)`$ with equality and ordinary counting quantifiers, one can compute an ultimately periodic description of **exactly** the sizes where the answer can change. Only the directed immediate successor $S$ of a linear order on the whole finite carrier is available as auxiliary information. There is no closing edge, access to the order itself, or arithmetical predicate. The input relation $E$ is also binary.

For a class $`\mathcal C`$ let

```math
D_{\mathcal C}(\theta)=\{n:\exists E\in\mathcal C_n\space
 \exists S_0,S_1\text{ spanning successors on }[n],\space
 \theta(E,S_0)\ne\theta(E,S_1)\}.
```

Here truth values are compared on **one fixed table** $E$ at each witness size. Write $A,P,M$ for the sets in the three rows.

| Allowed inputs | Exact restriction | Genuine successors needed in the test |
|---|---|---|
| Arbitrary digraphs, including loops | $`A\subseteq\{2,3,\ldots\}`$ | Just $S$ |
| Directed spanning paths | $`P\subseteq A`$ | Both $S$ and $E$ |
| Simple undirected perfect matchings | $`M\subseteq A\cap\{4,6,8,\ldots\}`$ | Just $S$ |

These inclusions and ultimate periodicity characterize the possible triples completely. The [converse construction](supports.md) realizes any such triple by one ordinary two-variable sentence **without counting**, over the same two symbols. The construction preserves spectra. Individual graph evaluations can change. On paths or matchings there is only one input up to isomorphism at each admissible positive size. In the unrestricted case the existential quantifier over $E$ matters. Given instead an external sequence of graphs, take a path at squares and an empty edge table elsewhere. The sentence asserting $E=S$ changes answer precisely at squares from four on that sequence. On unrestricted inputs its disagreement set is all sizes from two.

## Same-size reduction in both directions

The [assigned control](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/control.md) already gives an exact adjacent-exchange reduction. It subsequently computes the **first** failure from a global decision. Keep the first step and replace the second.

At a fixed $E$, every two traversals are connected by exchanges of adjacent positions. From a true traversal to a false one some step goes from true to false. In the external test mark its two adjacent elements by unary singletons $B,C$ in that order in $S$, require the adjacency, and define unary predicates

```math
L(x)\leftrightarrow\exists y\,(S(x,y)\land B(y)),\qquad
R(x)\leftrightarrow\exists y\,(C(y)\land S(y,x)).
```

With $U=B\cup C$ use the following quantifier-free substitution in the second copy of the sentence.

```math
\begin{aligned}
S'(x,y)\ \leftrightarrow\ &
 (S(x,y)\land\neg U(x)\land\neg U(y))\\[0pt]
 &{}\lor(L(x)\land C(y))\lor(C(x)\land B(y))\lor(B(x)\land R(y)).
\end{aligned}
```

A missing outside neighbour gives an empty mark. The substitution keeps precisely the edges outside the exchanged positions, reverses their mutual edge and reconnects their outside neighbours. It also works on the diagonal and under counting. The [pinned Lean lemma](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/Swap.lean) checks the atomic identity. Thus the marker requirements together with

```math
\theta(E,S)\land\neg\theta(E,S')
```

have a model at size $n$ exactly when the required disagreement exists there. The forward construction uses a true-to-false exchange. In reverse, reading the two traversals gives a legal witness on the same $E$. There is no separate existential choice of $E$ for the second evaluation.

* Leave $E$ unconstrained for digraphs.
* For a matching, require symmetry, irreflexivity and $`\forall x\,\exists^{=1}y\, E(x,y)`$.
* For paths, designate $E$ too as a genuine spanning successor. The exchange avoids a third distinguished relation in this case.

Now apply the [size-preserving elimination](paths.md) to this **single combined sentence**. In one direction a genuine model expands by truth bits, bounded witnesses, colours and marks on the same vertices. In the other direction the marked model can be repaired by splicing cycles into paths using equal pair types. There are two safeguards. A shared cycle needs one edge occurrence on the root paths of **all** relations it carries. A partially shared cycle must be cut at a private edge. Ordinary graph edges may change during repair. Both copies and the input-class restriction hold together in the final model, so both use the same resulting table. This proves the size equivalence without a fixed-reduct assumption. Below size two there are no disagreements. At size two the transposition preserves the unique matching and exchanges the two traversals.

## One effective exact-size inspector

Apply [Kopczyński and Tan, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) to the resulting ordinary counting sentence. It supplies an effective Presburger predicate $F(n)$ for its finite sizes. Exclude zero. A semilinear subset of the natural numbers is ultimately periodic. To obtain explicit data, enumerate pairs $`h\ge 2,p\ge1`$ fairly and use Presburger decision to test

```math
\forall n\ge h\quad (F(n)\leftrightarrow F(n+p)).
```

A pair must succeed. Evaluate $F$ below $h$ and through one period starting at $h$. This gives a finite prefix and a repeating list. In particular there is a single deterministic algorithm taking the class, sentence and unary size. It computes these tables and scans the size once with a position counter that wraps after the period. For each description $d$ its total cost, **including** table construction, is bounded by $`c_d(n+1)`$ on a multitape machine. The table can be stored as a finite list with a return scan of at most its length at wraparound. The constant may be very large. No efficiency in description length is asserted.

The output bit decides disagreement **at** $n$. Negate for invariance there. Accumulate a disjunction while scanning for failure **through** $n$. With and without a hole at six, the even sizes from four have identical through-bound answers. [Both patterns occur](supports.md), so a first failure alone cannot recover the answer at six.

## Consequence for the three-name comparison

The [direct path result](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/result.md) and its [independent check](https://github.com/amcnamara/research-complexity/blob/10da02e94861998767383813165a5bb36897c43b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-next/review.md) give exact sizes $`K_M(t+1)(2t+1)`$ for accepting times $t$ of a fixed blank nondeterministic machine. Take a machine which, at every step before halt, can stay in its initial state or enter the accepting halt. It realizes exactly the positive times. The resulting disagreement set is infinite with consecutive gaps $`K_M(4t+5)`$ tending to infinity, on paths and also on all digraphs by path support. An infinite ultimately periodic set has bounded eventual gaps because a nonempty residue recurs every period. Consequently **no** two-variable counting sentence has that exact spectrum on either class, even without requiring an effective translation.

The same conclusion on perfect matchings follows **conditional on** the [three-name matching construction](https://github.com/amcnamara/research-complexity/blob/911a1e1ff0c9640f8239acb429b5418b8a3f4843/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-matching/result.md). Its sizes $`2K_M(t+1)(t+2)`$ have gaps $`4K_M(t+2)`$ for this machine. The constants belong to their respective constructions. The directed-path check does not certify the matching construction.

Even sampling a fixed two-name spectrum at one fixed integer-valued polynomial of the input size preserves ultimate periodicity. For a nonconstant polynomial with nonnegative integer values, clear denominators by $d$. Beyond the target threshold a shift of the input by $dp$ changes the value by a multiple of the target period $p$, by the binomial theorem. A constant polynomial gives a constant answer. This additional restriction concerns polynomial **values** as size maps. It gives no lower bound on arbitrary algorithms computing a size or deciding membership. In particular a sparse quadratic sequence by itself is easy to inspect. A uniform exact inspector for the three-name descriptions would yield a through-bound inspector by at most $n+1$ calls, still polynomial per description. Its existence remains open.

See the [source audit](forests.md) and [verification and prior work](evidence.md). This is a structural comparison. No new three-name encoding enters it.
