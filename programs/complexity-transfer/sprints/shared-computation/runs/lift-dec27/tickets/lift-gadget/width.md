# Choosing the width in the index lower bound

**Known bound · independent derivation with a checked restriction lemma.** At the full product with $`m=\lceil(\log_2 n)^3\rceil`$ and linear Boolean subcube width, every binary rectangle DAG has at least $`2^{\Omega((\log n)^2)}`$ nodes. This follows from the printed exact-width theorem by passing to a face. The argument also works for triangle DAGs. It does not recover the full linear exponent.

**Prior statement identified by SYNTH.** The [authors' 30-page full version, Theorem 2.1, equation (5)](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6) explicitly permits any positive integer $`t\le w(S)`$ for triangle DAGs. Thus (1) and its squared-logarithm exponent already follow by choosing the parameter. The face proof below independently derives the same Boolean statement from the conference wording. The Lean file checks the face step only.

**Equality check.** The [full proof in Appendix A.2, after (41)](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=27) ends with a simulated width **at most** $t$. Taken literally this contradicts $`w(S)\gt t`$, and gives no contradiction at $`w(S)=t`$. For equality here we invoke the published conference Theorem 11 on a face of exact width $t$, as detailed below. The full version receives credit for the statement. This note does not claim an independent audit of the conference theorem.

## Model and input to the argument

Let $S$ be a total search relation on $n$ Boolean letters. A subcube fixes some letters, and its width counts those letters. A rooted binary DAG covers the full cube at its root. Each parent is contained in the union of its children. A sink names one valid answer on its entire set. Write $w$ for the minimum over subcube DAGs of their maximum width, counting sinks too. For an unsatisfiable CNF the answers are all falsified original clauses. In particular a width lower bound used here must apply to this minimum, even if one given refutation is wide.

In the lift, Alice gets $`a\in[m]^n`$, Bob gets $`b\in(\{0,1\}^m)^n`$, and letter $i$ is $`b_i[a_i]`$. Both inputs are unrestricted. All pairs require correct answers with zero error. Write $D$ for the number of distinct nodes, including sinks, in any binary rectangle DAG on these pairs. Children may overlap or extend beyond their parent. No cost is charged per incoming edge. A triangle is specified by a comparison between a row weight and a column weight and includes the special case of a rectangle.

The external input is [de Rezende and Vinyals, CCC 2025, Theorem 11, equation (5)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6), peer-reviewed proceedings, July 29, 2025, **EXTERNAL-PUBLISHED**. We use only the statement for $`w\gt 0`$, $`m\ge2`$, with alphabet size two and absolute constant $A$, absorbing log bases in $A$. It gives

```math
D\ge\left(\frac{m}{2Aw\log_2(mn)}\right)^w .
```

The expression is not monotone in $w$. Replacing the actual minimum by a lower bound needs justification.

## Every intermediate width occurs on a face

For any integer $`1\le t\le w`$ there is a restriction of $S$ to some $q$ free letters with width **exactly** $t$. To see this, fix one letter and consider the two resulting relations. The original width is at most one plus the larger child width. Indeed, take disjoint copies of the children's optimal DAGs, append the chosen bit value to every subcube in each copy and put a full root above the two. Every old cover and sink is still valid. If the current width exceeds $t$, at least one child therefore has width at least $t$. Descend into such a child. The process cannot run past width $t$ because a total relation on zero letters has a constant valid answer. In particular $`t\le q\le n`$.

Extend the free inputs of the lift separately on the two sides. At every removed position set Alice's address to the first location and Bob's whole table to the chosen constant. No information crosses between the parties. The lifted restricted relation has exactly the same valid labels as the original relation on these extended pairs. Pull back every rectangle by the two maps, or compose both weight functions for a triangle. This preserves the full root, each covering inclusion and every sink predicate. Empty nodes can be discarded and unary covers bypassed. Each remaining node has one preimage set shared across **all** incoming edges.

Applying the external theorem to the restricted relation, and using $`q\le n`$, proves the following bound on the original protocol.

```math
D\ge\max_{1\le t\le w}\left(\frac{m}{2At\log_2(mn)}\right)^t . \qquad (1)
```

The proof uses no change to the sunflower estimate. Address restrictions in which the unpinned letters do not support the full product need their own argument.

## Cost and loss

Write $`L=\log_2 n`$, $`B=m/(2A\log_2(mn))`$. The exact input costs with separate fixed-width addresses are $`n\lceil\log_2 m\rceil`$ and $nm$ bits. For $`m=\lceil L^3\rceil`$ these are $`3n\log_2 L+O(n)`$ and $`nL^3+O(n)`$. Here $`B=\Theta(L^2)`$.

* At $`w=\Theta(L)`$, taking $t=w$ already gives base $`\Theta(L)`$, hence at least $`2^{\Omega(L\log L)}`$ nodes.
* At $`w=\Theta(n)`$, direct substitution gives base $`\Theta(L^2/n)`$. Instead choose $`t=\lfloor B/2\rfloor`$, positive and at most $w$ for large $n$. The base is at least two, giving $`D\ge2^{\Omega(L^2)}=n^{\Omega(\log n)}`$. In the total input length $N$ this is also $`2^{\Omega((\log N)^2)}`$.
* The continuous maximum of $`t\ln(B/t)`$ is $B/e$ at $t=B/e$. Thus (1) alone cannot give a larger order of exponent here. This is a limit on the estimate, with no matching upper bound claimed on the DAGs. A fixed positive base advantage at the **full** linear width becomes available directly for $`m=Cn\log_2 n`$ with sufficiently large $C$. Bob then pays $`\Theta(n^2\log n)`$ bits.

## Two and one addresses

At $m=2$ Alice pays $n$ bits and Bob $2n$. Even $t=1$ gives a base tending to zero in (1). Shrinking $q$ cannot repair this for a growing $t$ since $`q\ge t`$. The first obstruction in [Lemma 16 and Claim 14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=8) is concrete. On $q$ free letters, even full Alice has spread at most $m$ by the one-letter marginal, while the sufficient condition asks for $`r\ge 2K\log(q/\epsilon)`$.

The following is the one-block, bit-complemented special case of [Beame and Koroth, §3, Observation 3.1](https://arxiv.org/pdf/2211.17211v2#page=9). Take every Alice row and precisely those Bob tables having at least one all-zero block. Their fraction is $`1-(1-2^{-m})^q`$, which tends to one for each fixed $m$. No pair realizes the all-ones word. For $m=2$ already $q=3$ gives $`37/64\gt 1/2`$. Thus even the weaker conclusion that the rectangle jointly realizes every word can fail at fixed positive density if the spread requirement is dropped. This example concerns the lemma, not an upper bound on a lifted relation.

At $m=1$ the costs are zero and $n$. For any total relation with $s$ available labels Bob can choose one per word and partition his inputs by that choice. A binary tree grouping nonempty classes, with all of Alice at every node, costs at most $2s-1$ nodes. In particular this is polynomial for a bounded-arity CNF with polynomially many clauses.

## Scope and checks

[Face.lean](Face.lean) proves `LiftFace.interpolate` for every positive $m$. Taking $k=t-1$ gives the exact width and two local maps preserving the entire output predicate. The inductive derivations represent the finite unfoldings of covering subcube DAGs. Unfolding preserves maximum width, and conversely a tree is a DAG. No node count is inferred from an unfolding. The DAG pullback, asymptotics and external theorem are outside the formalization. Replay from the repository root with Lean 4.19.0.

```sh
cd lean
"$HOME/.elan/bin/lean" ../programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-gadget/Face.lean
```

The axiom report lists `propext`, `Classical.choice` and `Quot.sound`. No independent review is asserted.

An important comparison is [Cavalar, de Rezende, Gray and Santhanam, CCC 2026, Theorem 2.4(2)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/LIPIcs.CCC.2026.40/LIPIcs.CCC.2026.40.pdf#page=11). They explicitly tune $`\ell\le\mathrm{ResWidth}(F)`$ with exponent $`\ell-1`$ for monotone circuits on a CNF-derived partial function and a specified advantage. The face argument here applies to arbitrary total Boolean relations and works directly with exact DAGs. It establishes no average-case result. The full version cited above already states the precise tunable inequality. No novelty is claimed for it.
