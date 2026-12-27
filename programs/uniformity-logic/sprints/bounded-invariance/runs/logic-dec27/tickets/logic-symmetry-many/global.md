# Eliminate counting with one more independent successor

**Size-preserving translation.** Let $`\Phi`$ be any two-variable counting sentence of the stipulated signature with $k$ designated successors. Effectively construct an **ordinary two-variable** sentence $`\Psi`$ using unary predicates and $`k+1`$ designated successors. There is no need for any further binary symbols in $`\Psi`$. For each nonempty finite carrier and each fixed tuple of $k$ genuine successors, the following are equivalent.

1. There are interpretations of the remaining predicates satisfying $`\Phi`$ with that tuple.
2. There is an expansion by the unary predicates of $`\Psi`$ and one more linear successor $Z$ satisfying $`\Psi`$, with the original $k$ successors unchanged.

In particular this preserves each positive finite size. It allows existential choice of ordinary binary facts. It is not a pointwise elimination for a prescribed binary input table.

## Encode the local feasibility condition

Take the finite alphabet $`\mathcal P`$ and the semilinear set $L$ of [admissible multiplicities](profiles.md) for $`\Phi`$. Use one unary predicate per profile, and require a partition into these predicates. Every vertex therefore carries exactly one profile. Write $L$ effectively as a finite union of sets

```math
b+\mathbb N v_1+\cdots+\mathbb N v_h .
```

For a vector $w$ write $`B(w)`$ for the word listing the corresponding numbers of profile letters in fixed alphabet order. Take the union, over the pieces, of the regular languages

```math
 B(b) B(v_1)^* \cdots B(v_h)^* .
```

A vector belongs to $L$ exactly when it is the vector of letter counts of some word in the union. In particular the blocks in the regular expression consume **existing vertices**, with no delimiters or padding. Zero periods may be discarded. The empty language gives a contradiction.

Require the profile word read along $Z$ to belong to this language. Use unary bits for transitions of a finite automaton without empty moves recognizing the union. At each vertex require exactly one transition bit by a disjunction and pairwise exclusions and require the proper letter. Require initial state at the vertex with no $Z$ predecessor and accepting state after the vertex with no $Z$ successor. Check consecutive states across $Z$ edges. Everything uses at most two names and no counting. A singleton performs both boundary tests. Conversely whenever a given assignment has a vector in $L$, list its vertices in the order of any accepting word with those counts by pairing equal letters. This gives a genuine $Z$ and valid unary bits. The independence of $Z$ from the $k$ successors is essential.

## Realize the slots along the given successors

For each class $e$, write $`L_e(x)`$ and $`H_e(x)`$ for disjunctions of profiles bearing its low or high slot respectively. Let $`B_e(x,y)`$ be the conjunction specifying **all** $2k$ directed successor bits on this pair in low-to-high reading, including every absence. At least one bit is positive. Put

```math
J_e(x,y)=(x\ne y)\land L_e(x)\land H_e(y)\land B_e(x,y).
```

For every class include

```math
\begin{aligned}
 \forall x\,(L_e(x)\Rightarrow\exists y\,J_e(x,y)),\\[0pt]
 \forall y\,(H_e(y)\Rightarrow\exists x\,J_e(x,y)).
\end{aligned}
```

Finally, for every $`x,y`$ adjacent in one of the original $k$ successors in either direction, require $`\bigvee_e(J_e(x,y)\lor J_e(y,x))`$. None of these tests refers to $Z$. Ordinary pair data of class $e$ are part of the index and need not be materialized as predicates of $`\Psi`$.

For a profile vector in $L$, a slot of either side can have at most one compatible partner in these tests. A positive bit in $`B_e`$ requests either the unique successor or the unique predecessor for one of the original paths. The two existence requirements make $`J_e`$ a bijection. Two classes cannot use the same unordered pair by the disjoint rectangle property. In particular it is insufficient to find a different partner for each positive bit. The whole bundle must hold on one pair. The last universal requirement accounts for every designated adjacency.

## Both directions and scope

Starting with a model of $`\Phi`$, choose the local witness bits and colours. Its actual slots fulfill all these clauses, and the vector in $L$ supplies $Z$. Conversely, start with a model of $`\Psi`$. Forget the auxiliary transition bits. The regular word supplies a vector in $L$, so there is a local counting model on those same vertices with the specified profile assignment. Obtain it by a profile-preserving relabelling of any model witnessing membership in $L$. The bijections read from $`J_e`$ are now requests to the [independent replacement lemma](profiles.md#independent-replacement-in-every-class). Completing them gives exactly the fixed tuple of successors because all their bits were specified and every adjacency was covered. The completed structure satisfies the counting tests. These successors already span, so forgetting the bookkeeping gives a model of $`\Phi`$.

This also preserves any unary facts explicitly retained in the profiles, including the adjacent exchange markers used in [the disagreement reduction](result.md). A model of the translated exchange test has marked vertices in the required order. Exchanging those very vertices in the first successor, leaving **all** other predicates and $Z$ fixed, makes the translated test false. Indeed any satisfying expansion with those profiles must obey the marked adjacency. Thus the translated test itself realizes the same disagreement sizes, including the absence of a disagreement on a singleton.

## Global existence

The regular language has a finite automaton. The output sentence and its list of independent successors are finite and computable from the input. Apply [Jeż, Michaliszyn and Witkowski, arXiv:2610.19943v1, Theorem 1](https://arxiv.org/pdf/2610.19943v1#page=2) to the resulting ordinary sentence. This yields global finite satisfiability for the counting input and therefore global existence of a disagreement. The cited theorem is used here as a preprint result for the **translated** signature. Its bounds are in the length of that expanded sentence. No corresponding complexity bound in the original length is claimed.

[The exact-size calculation](exact.md) uses the cancellation argument directly with the local vector test. It needs neither a recurrence for its sums nor a global decision. Effective semilinearity applies to the *local* vector set. No semilinearity or ultimate periodicity for the final cycle-free sizes is inferred.

## A limit on removing the extra successor

There is a small obstruction for the stronger translation preserving **both** all given successors and a given unary predicate $P$, while eliminating all ordinary binary predicates and permitting new unary ones. The construction above has this stronger guarantee by retaining $P$ as the disjunction of its profiles.

For a counting input, require an ordinary binary predicate to be a bijection from $P$ to its complement. Require each edge to run from $P$ to the complement, exactly one outgoing edge at every $P$ vertex and exactly one incoming edge at every other vertex. This uses only two names. Let the $k$ given successors all coincide, as independence permits. Reading membership in $P$ along their common order, the extendible words have equally many zeros and ones.

An output with only those given successors and unary predicates could define only a regular language of such words after existential choice of the extra unary bits. Indeed use marked positions for variable assignments. The atomic tests of equality, unary letters and immediate succession on the common word are finite-state. Boolean operations use finite automaton closure on valid assignments, and an existential quantifier guesses and projects away one position marker. Finally project the extra letter bits. But two distinct positive lengths of initial zero blocks must reach the same state of any proposed deterministic automaton. Appending the number of ones matching the shorter length separates them. Thus the extra independent successor cannot in general be omitted **for this stronger guarantee in that output vocabulary**. This argument gives no lower bound for preserving only sizes. The example itself has all positive even sizes.
