# Combining internal gates across a shared guard

## Meaning of a state

Use one total increasing output on $N$ independent inputs, one shared NOT on a guard $G$, binary AND and OR, arbitrary depth and fan-out. Count all $s$ source gates including the NOT and the guard. Constants, input wires and copying wires are free. Freeze the single NOT at **all** its uses to zero and to one. This gives two positive cofactor circuits $`A\le B`$, each of size at most $`s-1`$. Put

```math
F=A\lor(B\land\neg G),\qquad
U=\{x:B(x)=1,\ G(x)=0\},\qquad
V=\{y:A(y)=0,\ G(y)=1\}.
```

As in [the separator formulation](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/proof.md#an-exact-remaining-task-for-dags), a positive bit $J$ equal to one on $U$ and zero on $V$ gives the exact answer $`A\lor(B\land J)`$. On low inputs this equals $B$, and on high inputs it equals $A$. The existence of such a $J$ also proves global monotonicity for a proposed construction, since the displayed implementation is positive.

Use as **taps** all inputs, constants, guard nodes and actual gates of the two positive cofactor DAGs at the original word. A shared gate can supply any number of uses. For example, a state may require a specified subcircuit of $B$ to pass and a specified guard subtree to be low on the left, and require a subcircuit of $A$ to fail and the subtree to be high on the right. More generally a state $`(X,Y)`$ uses two conjunctions of arbitrary tap-value tests, each restricted to its respective side $U$ or $V$. Its duty is to return one on $`X\subseteq U`$ and zero on $`Y\subseteq V`$. These domain tests are for the proof only. They can mention either value of a gate. No negative signal is supplied to the positive circuit.

Start at $`(U,V)`$. Use a finite acyclic system of states with child references, allowing any number of parents. Children can extend outside the parent. At a terminal use a tap meeting its duty, including constants for an empty side. Write $`(X_i,Y_i)`$, $`1\le i\le d`$, for the children at a nonterminal with both sides nonempty.

## The distribution test

For **every** probability measure $`\mu`$ on $X$ and $`\nu`$ on $Y$, require some child with

```math
\mu(X_i)+\nu(Y_i)>1. \qquad (1)
```

No lower bound on the strict excess is required. This test is equivalent to the existence of one nonnegative weighted threshold of child outputs that meets the parent duty even with **arbitrary** values off each child's specified sets. This equivalence is local to that rule. For actual circuits the unused values can carry additional information.

Indeed consider the payoff to column $i$ on a row $`(x,y)\in X\times Y`$

```math
[x\in X_i]-[y\notin Y_i].
```

Its expectation depends only on the two marginals. All marginal pairs occur. By finiteness and compactness, (1) says that the least, over row distributions, of the largest expected column payoff is strictly positive. Finite minimax gives nonnegative weights $`w_i`$ summing to one with

```math
\min_{x\in X}\sum_{i:x\in X_i}w_i
\ >\ \max_{y\in Y}\sum_{i:y\notin Y_i}w_i. \qquad (2)
```

Threshold between the two sides. The left bounds the forced vote from below, the right bounds the possible vote from above. Conversely a threshold robust to unspecified replies must pass the smallest allowed vector for each $x$ and reject the largest for each $y$. Its nonnegative weights thus satisfy (2), implying (1) by averaging.

Point masses in (1) demand a rectangle cover. For two children a cover already suffices. If children spanning the whole right side cover the left side with their left sets, take their OR. Otherwise some left word misses all such children. For this word both children must participate and each misses some right word. Testing those right words shows both left sides must be all of $X$. Take AND. This is the usual binary rectangle DAG rule. With many children mere coverage is insufficient for a robust weighted threshold.

## Cost with binary gates

An implementation keeping all the shared tap gates costs at most

```math
2(s-1)+2+\sum_v O\big(d_v^3\log(2d_v)\big), \qquad (3)
```

where the sum is over nonterminal states and counts each once, regardless of uses. Keep the guard subcircuit in the frozen copies even if it became dead. The extra two gates assemble the answer. Binary AND or OR states cost only one gate. The claim is existential and nonuniform. It does not charge for finding a proof or feasible weights.

Here are details for the general term of (3). Scale (2) to make every row difference at least one. Minimize the sum of the nonnegative weights subject to those inequalities. An optimum exists since a feasible sublevel set is compact. At an extreme optimum take $d$ independent tight constraints. The matrix and right side have entries in $`\{-1,0,1\}`$. Cramer's rule and the determinant expansion give, after clearing the common denominator, nonnegative integer weights at most $`d!`$ with all row differences still at least one. Use the smallest forced left sum as the threshold $t$. Thus the bit length needed for the total weight is $`O(d\log(2d))`$.

This is a special case of the [monotone weighted threshold construction of Beimel and Weinreb](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf). For a direct count use $L$ bits with $`2^L`$ above the total weight. Add the constant $`2^L-t`$ to the weighted sum. In each bit column take the child bits whose weights have that bit set, the constant bit and the unary incoming carry. Sort these bits by binary comparators, each an AND and an OR. In descending order keep every second output, starting with the second, as the next unary carry. A column with $b$ ones gives $`\lfloor b/2\rfloor`$ carry bits on. Inductively at most $`d+1`$ carry positions suffice. Insertion sorting costs $`O(d^2)`$ gates per column. After $L$ columns a nonzero carry is the required threshold result. This proves (3), even for very small separating margins.

For unit weights on $d$ bits one may instead use $`O(d\log^2(2d))`$ gates. Pad to the next power of two by zeros, sort the two halves in opposite directions, and compare corresponding entries of the two halves of the resulting bitonic sequence. On a circular string with one consecutive arc of ones, the larger half of the paired outputs is all ones or the smaller half all zeros. The residual ones in each half again form one arc, by projection modulo the half length. Recursively merge the halves in the same direction. The merge costs $`O(d\log(2d))`$ gates and the full sort the claimed bound. Take the output in the threshold position.

## A guard subtree criterion

Expose a cut in the formula tree, with remaining upper formula $H$ on subtree values $`g_i`$. For each cut node require a partial separator on

```math
X_i=U\cap\{g_i=0\},\qquad Y_i=V\cap\{g_i=1\}.
```

If $`S_i`$ meets this duty, combine the bits by $`H^*`$, the tree obtained by interchanging AND and OR. On $U$ the bits dominate $`(\neg g_i)_i`$ and on $V$ they are dominated by that vector. Thus the combination separates. In state language a low AND needs only one low child while a high AND has both children high, so use OR. For a guard OR use AND. The cut states may themselves be built from other states by (1), using **both** cofactor circuits and overlapping sets of input bits. The fixed tree is a source of domain tests. Its paths impose no copying requirement on the proof DAG.

In particular it suffices that at each cut node, for every pair of distributions on its two sides, some available positive gate has strictly larger mean on the left than on the right. Apply (1) with a terminal per gate, labeled by its one and zero sets. With polynomially many taps and a polynomial-size guard this costs polynomially many gates. It also allows treating a whole subcircuit as one vote without expanding its input proofs.

## First control

In [the linear-source menu obstruction, (18)](https://github.com/amcnamara/research-complexity/blob/e23916a23cecb8b0796afe7f01c464d26b33e0fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/linear.md#a-whole-role-vector-in-linear-size), the branches are $`A=G\land T_r`$ and $`B=G\lor T_r`$. The shared positive gate $`T_r`$ passes on $U$ and fails on $V$. A single terminal settles the root, with the original positive DAG paid once. This verifies the baseline but does not require composition. The actual test is whether local gates can succeed when **no** threshold of the whole tap library can do the job at the root.
