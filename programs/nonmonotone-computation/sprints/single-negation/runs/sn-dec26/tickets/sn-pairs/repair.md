# A sufficient test for redesign after identifying inputs

**Candidate for reuse.** A missed product can be repaired by testing individual pairs on selected prime columns, even when the enabled columns come from different proofs. The bound depends on how many more selected columns can occur together in a rejecting rectangle than in a single detected pair. The tests may use different columns and need only cover the accepted pairs between them.

In particular put $`N=B+w+1`$. Suppose at most $N$ tests suffice for the one missed product, each using at most $`O(N^2)`$ ordinary gates, with the gap defined below at most two for each test. **One positive circuit of size $`O(N^5)`$ works before tying any wires.** For every choice of disjoint raw pairs, tying those wires in this answer gives size $`O(N^5)`$ and at most one rectangle per matrix in the resulting circuit. No dependence on the number of pairs enters the exponent. The hypotheses are finite tests on the supplied source and proposed local data. They do not involve any positive circuit for the target. Finding the data efficiently is a separate problem.

## Input and the one missing bit

Use the [single-negation model](../../../../SPRINT.md) for a total increasing Boolean output. Charge $B$ binary gates including the guard and at most one unary NOT. Constants, inputs, fan-out and depth are free. Replace the NOT everywhere by one to obtain the positive producer $D$, and everywhere by zero to obtain $A$. Use a constant zero guard for a positive source. Accept a complete unfolded proof of $D$ if the positive guard $G$ is zero on its set of raw labels. Subproofs at a physical gate are tested against all its single-hole contexts. Other occurrences, including repeated reads of the same gate, can use independent proofs.

Use the [mixed tables, (6)–(9)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) and [miss convention, (14)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md). Choose rows or columns once per gate, with rows requiring row children, and at most $`w\ge1`$ distinct nonempty primes of the chosen type. A prime cannot be written as a union of strictly smaller members of its type. Every member is a union of primes by finite descent. A column table reports existence of an enabled proof in each prime column. A row table marks prime rows whose union is the union of enabled rows.

For clarity, at a passing column AND with two column children, a prime parent query is a union of products of prime child columns. Take the OR of the corresponding ANDs of table bits. With a row child, fixing an active representative on that side gives an actual context on the other child, hence its answer is an OR of table bits. The representative need not itself be enabled because the row union agrees in each context, in particular with the opposite proof fixed. The same replacement twice handles a row AND. At an OR restrict to the two tagged child contexts. This is the shared induction of the cited transfer, costing at most $`B(w^2+w^3)`$ binary gates apart from missing answers.

Fix one missed prime query at a column AND with two column children $L,R$. Fix its outside support $T$. For child proofs $p,q$ with supports $`s(p),s(q)`$ let

```math
K(p,q)=[G(T\cup s(p)\cup s(q))=0].
```

Write $`U,V`$ for the two sets of enabled proofs on the same raw word. The required bit is $`[\exists(p,q)\in U\times V:\ K(p,q)]`$. The outside context need not be enabled. Return zero if either set is empty, using the two positive child wires. For the remaining analysis assume both are nonempty. The two children may coincide.

## A local test with an ordinary circuit

Let $`I(p),J(q)`$ be the sets of prime column positions containing the respective proofs. A test selects any positions on the two sides, tagging them by side. Write $m$ for their total, at most $`2w`$, and write $`a(p,q)`$ for the restriction of $`I(p)\sqcup J(q)`$ to these positions. The test receives the following word directly from the shared child tables.

```math
y(U,V)=\bigcup_{p\in U,\ q\in V}a(p,q).
```

Call $`U\times V`$ rejecting if every pair in it has $`K=0`$. One may consider all nonempty rejecting rectangles, or just those arising as the full enabled families on some input. Let $b$ be the maximum size of $`y(U,V)`$ among those considered. If none exists, returning $`L\land R`$ suffices.

A test gives an integer $`1\le r\le m`$ and an **ordinary** Boolean circuit $W$ on these $m$ bits. Count its size $s$ including all negative literals and internal NOTs. Impose two conditions.

1. Each pair with $`K=1`$ is detected by some test, meaning $`|a(p,q)|\ge r`$ and $`W(a(p,q))=1`$ for that test.
2. For every considered rejecting rectangle, $`W(z)=0`$ on every $`z\subseteq y(U,V)`$ of size at least $r$. Each test uses its own selected coordinates.

The gap of this test is $`b-r`$. The crucial check in condition 2 includes words that are not single-pair patterns. If the gap is at most two, it requires only zero, one or two deletions from each rejecting union. There can still be many such unions. Clip $W$ to zero below $r$ using a threshold. If $`b\lt r`$, use just that threshold for the repair.

**Why the test is structural.** A useful special case takes a relation $`K_i\subseteq K`$ per test, covering $K$ by their union. After fixing either proof, require the slice of $`K_i`$ to be a union of the selected prime columns on the varying side. For $`K_i=K`$ with all columns selected this always holds. A slice is an actual child context. Choose $r$ no larger than the smallest pattern size for that relation. Require $W$ to recognize the patterns of individual $`K_i`$-pairs, with no other accepting patterns. This can for example be checked by cardinality constraints for valid patterns and evaluating the supplied guard on a rewiring of that pattern with constants elsewhere. It suffices to have an ordinary classifier on individual patterns plus a validity test. Both are charged. Neither must handle unions of many proofs.

Indeed suppose $`K_i(p,q)=1`$ and $`a(p,q)\subseteq y(U,V)`$. In the slice at $q$, a selected column containing $p$ lies entirely in that slice. Its active bit supplies $`p'\in U`$ with $`K_i(p',q)=1`$. Now take the slice at **this** $`p'`$. Some selected column containing $q$ supplies $`q'\in V`$ with $`K_i(p',q')=1`$. Thus $`U\times V`$ cannot be rejecting. This proves condition 2. The second column may depend on the substituted proof. A single all-one product of the original prime columns need not exist.

## Turning the point test into positive gates

Push complements to the inputs by computing both polarities once per gate, using at most two binary gates per original binary gate. Denote the clipped circuit by $`C(z,\bar z)`$, where $C$ is positive in the two lists separately. Cost including clipping is $`O(s+m^2)`$. Define positive gates recursively by

```math
F_0(z)=[|z|\ge r],\qquad
F_{h+1}(z)=C\left(z,\big(F_h(z\setminus\{j\})\big)_{j=1}^m\right).
\qquad (1)
```

Here deletion means forcing an input low by wiring. No NOT is used. The following properties give the exact two directions needed.

* For every $h$, $`F_h`$ is increasing and accepts every detected individual word $a$. The base is the size bound. For an absent position $j$ the child call is on $a$ itself, so by induction the second list dominates $`\bar a`$. Positive dependence proves acceptance. This also gives acceptance on every enabled union containing that word.
* If $`|y|\lt r+h`$ and the clipped circuit rejects the whole down-set of $y$, then $`F_h(y)=0`$. For $`h=0`$ use the threshold. At the next step, deleting a present position lowers the weight by one and retains the down-set hypothesis. By induction that child's answer is zero, so the second list is bounded above by $`\bar y`$. Positive dependence proves rejection.

For $`d=b-r\ge0`$ use $`F_{d+1}`$ per test. Take the OR over tests and AND with $L,R$. This computes the exact missing answer. In particular no decision about truth on arbitrary inputs outside the two tested families has been assumed.

At a fixed remaining depth share calls indexed by the **set** of coordinates already forced low, including across repeated deletions. Stop expansion at $`F_1`$. For an argument $z'$ there, all $m$ tests $`[|z'\setminus\{j\}|\ge r]`$ cost $`O(m^2)`$ total. Compute all prefix and suffix thresholds by the usual take-or-skip recurrence, then OR the at most $`r+1`$ splits around each omitted position. This works also at a position already zero. Thus with $`d_i=\max(0,b_i-r_i)`$ a bound on the full positive answer is

```math
2B+1+B(w^2+w^3)+O\left(1+
\sum_i (s_i+m_i^2+1)(d_i+1)
\sum_{j=0}^{d_i}\binom{m_i}{j}\right).
\qquad (2)
```

The first $`2B+1`$ pays for $A$, a copy of $D$ including both positive child wires, and a final OR. The table induction computes the existence of an enabled accepted complete proof. Each such support is true and the answer is increasing. At a low guard all enabled proofs pass. At a high guard $A$ supplies exactly the answer. This proves correctness on the full cube. The same derivation adds the repair terms for multiple misses when **each** has the data above, by ordinary topological induction.

For the stated bounds $`m_i\le2w`$, $`s_i=O(N^2)`$, at most $N$ tests and $`d_i\le2`$, (2) is $`O(N^5)`$. More generally any fixed gap cap and polynomial total description size suffice. The ordinary classifier is only an ingredient of (1). All its negative inputs have been replaced in the positive result.

## One pair, all pairs and the scope of the conclusion

For one pair $`u,v`$ feed a fresh bit to every use of either label **in the positive result**. Evaluation at any new word equals old evaluation at its expansion, so the answer is exact. For any collection of disjoint pairs define one expansion simultaneously, with a distinct fresh bit for each pair. The same argument and gate count apply once. With zero guard, every complete proof passes. At every physical gate or leaf the matrix is full or empty, hence covered by at most one rectangle. The same argument even permits larger equivalence classes. This changes both producer and guard and imposes no read or depth restriction.

This proves a sufficient condition in the direction of [the input-pair criterion, (21)–(24)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md). It does not invoke the converse. The trivial bounds from width allow a gap linear in $w$ for the full list and an exponential truth table for recognizing valid projected patterns. There is no assertion that every one-miss source has a polynomial collection of suitable tests.

**Verification.** [ProbeRepair.lean](ProbeRepair.lean) checks both inductions of (1), monotonicity and the two successive substitutions for slices. It assumes an order-preserving weight that drops on erasing a present coordinate, and a circuit semantics positive in its two arguments. Lean 4.19.0 with `--trust=0 -DwarningAsError=true` reports no axioms for `increasing` and `splice`, and `propext` and `Quot.sound` for `point` and `reject`. The instantiation, DAG size, table induction and wire substitution are hand arguments. Independent review remains open.

**Comparison.** The recursion uses the pseudo-complement idea of [Kardeş, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10), which there clips a total monotone function to a weight interval, and the project's [deletion recursion (7)](https://github.com/amcnamara/research-complexity/blob/9401024dc145c8eca7328190b2ed31e306896355/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md). Here the signed predicate can be nonmonotone even on its full interval. It is tested only on individual positives and below unions of incompatible choices. The substantive step is the use of separate prime-column slices to make that separation sufficient under sharing. No external circuit theorem is needed for (1)–(2).
