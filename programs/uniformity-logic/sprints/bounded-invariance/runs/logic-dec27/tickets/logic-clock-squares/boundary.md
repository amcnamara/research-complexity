# Which isolate counts can support an exact clock?

CLOCK · [prescribed and inclusive tests](inspection.md) · candidate

Group candidate graphs by their number of isolated vertices into four classes $0,1,2,3+$, where $3+$ means **all** counts of at least three together. Allow any fixed nonempty selection of the four classes. The input to a deterministic inspector is the sentence and a unary integer. Continue to use degree at most three, ordinary two-variable syntax and exact half on one graph.

| Allowed classes | Exact compilation of every blank time spectrum | Uniform prescribed-size criterion | Uniform inclusive criterion |
|---|---|---|---|
| Includes $1$ or $2$ | Yes, a quadratic map | $`\mathrm E=\mathrm{NE}`$ | p-optimality for tautologies |
| Only $0$, only $3+$, or both | Impossible for any strictly increasing maps | p-optimality for tautologies | p-optimality for tautologies |

Each criterion states an equivalence of **existence**, allowing an arbitrary polynomial per fixed sentence. In particular no strict separation of the two criteria is asserted. An external restriction to precisely three isolates is outside this table. The unrestricted question includes all four classes.

## Large disjoint unions

Let $q$ be the quantifier rank of the sentence. Put

```math
 B=\sum_{j=0}^{q+1}3^j,\qquad K=B+5,\qquad L=2K .
```

In a balanced graph all isolates agree by symmetry, so at least half the vertices are nonisolated. At size at least $L$ there are at least $K$ such vertices. Suppose $G,H$ both meet this size and balance requirement and both belong to class $0$, or both to class $3+$. Then $`G\sqcup H`$ preserves the answer at each first point, considering the summand containing it. The rooted ball of radius $q+1$ stays unchanged and the isolate counts agree after truncation at three.

This uses [SYNTH's one-root lemma](../logic-synth-degree/locality.md#a-useful-one-root-consequence), `19d696ed377e8dfcbc99e6f085cee1feb6da1e44`, extending the [disjoint-double test](../logic-symmetry-degree/doubling.md) at `65c92b2356fd6c203e4bb7815879cd642ee42c06`. For this application, with $s$ quantifiers remaining, match points within distance $s$ of the root identically in the retained summand. Match farther points by isolation status with distances still greater than $s$. When reusing one name only one other point remains. Equality and nearby moves copy directly. For a far adjacent move copy the actual neighbor if the retained point is near, and otherwise use any neighbor, which stays outside the smaller ball. For a far distinct nonneighbor of positive degree there is a reserve of at least five positive-degree points outside the ball, exceeding the size of a closed neighborhood. For a far isolate there are none in class $0$, and at least two besides any marked isolate in class $3+$. These replies work in both directions and preserve the atomic tests. Induct on the formula. This explains both the degree dependence and the role of the third isolate.

The sizes at least $L$ in **each** of these classes are closed under addition. In particular a single such witness gives every positive multiple of its size in that class. Each class has ultimately periodic spectrum for each fixed sentence. Indeed a nonempty additive tail with least member $p$ contains the entire progression from the least represented element of each represented residue modulo $p$. An empty tail leaves only a finite set. The union of the two spectra is ultimately periodic as well. This alone supplies individual algorithms with hardwired data. It does not provide these data uniformly.

## An obstruction for arbitrary size maps

Take one blank machine maintaining a nonempty block of marks, initially one. At the end of each stage it may accept by one transition or proceed to the next stage. To proceed copy the block to a fresh tape with two marks per old mark, clear the old block, rewind to delimiters and exchange the two tape roles. This uses finite control and finitely many one-sided tapes. The only choices are when to stop. If stage zero is the first, the exact accepting times form a strictly increasing sequence $`t_j\ge 2^j`$ because writing the new block alone takes that many transitions, and the initial setup and stop are charged.

Any strictly increasing map $F$ on nonnegative integers satisfies $`F(t)\ge t`$. Its image of this sequence cannot contain all multiples of even one positive size $n$. If the first $n+5$ multiples occurred, the last would have index at least $n+4$, giving

```math
 (n+5)n\ \ge\ 2^{n+4}\ \ge\ (n+4)^2\ \gt\ (n+5)n.
```

See [Multiples.lean](Multiples.lean). Thus for this fixed machine **every** sufficiently large balanced witness to its exact image must have one or two isolates. This argument even drops the time bound on $F$. For the unshifted square map one double already fails, as twice a positive square cannot be a square. The exact compiler avoids the hypothesis of duplication with the [marked-isolate test](corner.md#what-the-sentence-asks).

## Making the periodicity useful to one uniform algorithm

Assume full bounded order inspection. Treat class $0$ and class $3+$ separately. For each fixed sentence and class let $S$ be its set of balanced sizes at least $L$. Below $L$ use finite enumeration of graphs, charged as a constant depending on the sentence. At or above $L$ proceed as follows.

1. Ask whether some member of $S$ is at most $n$. If no, return no.
2. On yes, find the least member $p$ of $S$ by enumeration in increasing size from $L$. The truthful first answer guarantees termination. If $S$ is nonempty the cost is bounded by the one finite search through its fixed least member. If $S$ is empty this search is never called.
3. Ask whether some $`j\le n`$ belongs to $S$ with $`j\bmod p=n\bmod p`$. This is equivalent to $`n\in S`$. In one direction take $j=n$. In the other, add $p$ repeatedly from $j$. The [residue lemma](Multiples.lean) checks the implication from addition closure.

Both questions use the [reverse translation to full logic](inspection.md#through-a-bound) and negate the invariance answer. Conjoin order-independent guards for the chosen isolate class and the lower bound $L$ using ordinary extra variables of full logic. For step 3 compute $`r=(n-1)\bmod p`$. In the full auxiliary order, generate a unary positive least fixed point from the first position by jumps of exactly $p$ successors. Require the last element to be $r$ successors past some generated point, allowing distance zero. This expresses the requested residue on any positive size, independently of the order. The jumps are finite expansions.

The descriptions queried in step 3 vary with the residue, but there are at most $p$ possibilities **over all inputs for this one sentence and class**. Charge all computation, expansion and writing of the formulas and bounds. After the first positive answer $p$ is fixed for this description, so the maximum over these finitely many polynomials is a polynomial. It need not have a computable majorant in the description. This is a uniform adaptive use of the inspector. The exact compiler in (2) fixes its one target before the size and uses no such access.

When both classes are allowed, disjoin their exact answers. Do not add sizes from different classes in the residue argument. Likewise a small witness below the cutoff need not provide a period.

## Remaining directions of the table

For any selected classes the inclusive upper comparison uses the full order test with the corresponding graph guard. For the lower comparison start with exact positive-size disagreement of a given full sentence and the [effective unary test and timer](inspection.md#through-a-bound). It remains to transfer inclusive blank acceptance to balance. The following choices work without permitting other classes to give spurious yes answers.

* If class $1$ or $2$ is available use its [exact compiler](squares.md). The sentence forces the chosen count. The [fixed hard sentence argument](inspection.md#prescribed-sizes) works for either map by using the appropriate constant offset. The joint binary upper direction just checks the additional class guard on the guessed graph.
* Otherwise if class $0$ is available use the [original degree-three cells](../logic-symmetry-degree/result.md#what-the-bound-preserves). All balanced graphs in that construction are covered by cells and thus isolate-free. A sum at most the image bound has an individual summand at most the bound.
* For class $3+$ alone use the [surplus and failed-cell argument](failures.md). It guarantees one accepting square within the bound, even when the remaining components use part of its excess.

Each image bound has polynomial unary writing cost and strict increase. The empty size is handled by the unique empty order. An exact inspector gives the inclusive one by checking every positive size up to the bound. This supplies the needed lower direction for prescribed sizes when only the additive classes are allowed. The [published bounded semantics equivalence](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) then gives the stated p-optimality criterion.
