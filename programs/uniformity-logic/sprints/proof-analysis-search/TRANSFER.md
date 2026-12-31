# How much of a satisfying assignment would suffice?

**Proposed elementary control for independent review.** We ask about one fixed uniform reduction. Its proof system, existence and novelty are separate questions. This control works for *any* polynomial-time preprocessing and supplies no extraction algorithm by itself.

## A. A budget that allows recursion

Use CNFs with clauses of at most three literals. On entry remove duplicates and tautologies, preserve a detected empty clause, and relabel the remaining variables consecutively. Count actual remaining variables. This takes polynomial time in the input length and makes the normalized length polynomial in the variable count plus one. A restriction of the original CNF stays in the same class. Keep the variable map when needed.

Let $R$ be fixed deterministic polynomial-time preprocessing, run afresh on every normalized formula $F$. The analyzer has access to $F$ and the whole printed $R(F)$. It must have a polynomial clock on all inputs of this form. It returns a list of partial assignments of the **source** variables. If $F$ is satisfiable, at least one must extend to a satisfying assignment. There is no correctness duty on unsatisfiable inputs. Malformed candidates can be discarded.

For some fixed $`n_0\ge2`$ require that for $`n\gt n_0`$ all retained assignments leave $`m_i\lt n`$ variables unset, and that for some fixed positive integer $c$,

```math
 \sum_i (m_i+1)^c\le (n+1)^c. \qquad (1)
```

Use a fixed cap and reject a violating list. The bound must hold at least on satisfiable instances. This check is syntactic and makes the budget unconditional during the decision algorithm.

**Proposed equivalence.** For any fixed $R$, existence of such an analyzer is equivalent to P = NP.

For the forward direction, recurse on the normalized restricted formulas for retained assignments. Check bounded sizes by brute force and accept precisely when some leaf accepts. A true assignment extends one branch at every satisfiable node. An unsatisfiable formula has no satisfiable restriction. No behavior of $R$ on negative instances can cause a false acceptance. Variable count decreases at each step. The sum of the potentials $`(n'+1)^c`$ at any depth is at most the root potential by (1), even if different histories give the same subproblem. The total number of nodes is at most $`(n+1)^{c+1}`$. At each node generating $R$, analyzing, checking and restricting cost polynomial time in the original length, with one fixed exponent. This decides 3-SAT.

Conversely if P = NP, use a polynomial SAT decider with successive variable restrictions to find one complete satisfying assignment, returning the empty list on failure. This proves existence and illustrates why an argument using a SAT oracle would be circular.

## B. An explicit sufficient target

Suppose a fixed algorithm gives at most $`n^b`$ candidates for fixed integer $`b\ge1`$, each leaving at most $`\lfloor\sqrt n\rfloor`$ source variables. Assume the preceding clock and coverage conditions. Take $`c=2b+2`$. The sum in (1) is at most

```math
 n^b(2\sqrt n)^c=2^c n^{c-1}\le (n+1)^c
```

for $`n\ge2^c`$. The other sizes have a constant brute force bound. Merely leaving half the variables with the same polynomial list bound can permit a quasipolynomial recursion tree. A polynomial conclusion needs a stronger accounting argument in that case.

## C. What a fixed proof template cannot supply alone

Consider the $`2^n`$ CNFs giving one unit clause per variable, with the polarities prescribing the unique solution. Suppose on this family there are at most $`2^h`$ possible final lists after **all** access to the input, including any source-dependent decoding or relabeling. If each list has at most $`n^b`$ partial assignments leaving at most $r$ bits unset, then success on every member requires

```math
 h+b\log_2 n+r\ge n.
```

A fixed partial assignment covers at most $`2^r`$ of the prescribed words. Count the union over lists. The test rules out a list determined solely by a common proof template. It does not bound algorithms reading the source or the input-dependent portion of the proof. Unit clauses themselves are easy to solve.

## Why use proof analysis?

[Corollaries 6.8 and 6.9 of the December preprint](https://arxiv.org/pdf/2612.22676#page=52) report a uniform source of threshold-Frege proofs and NP-completeness of the corresponding proof analysis problem at fixed depth. [Theorem 8.4 of the November preprint](https://arxiv.org/pdf/2611.08305#page=57) describes a disjunction construction. In a disjunction with an unsatisfiable auxiliary formula, every satisfying assignment selects the source branch. The lower-bound proof can instead reason about a restriction to the auxiliary branch. Inspect whether the proof uses enough of the original instance to extract source assignments. A solution to the auxiliary branch, a list of proof variables or a reduction that prints quasipolynomially many symbols supplies no such conclusion by itself. The exact source encoding and any published updates need a separate audit.
