# An equivalent test with signed access off a small set

**SUPPORT · circuit · constructive reduction.** This removes the pure erasure restriction in [the residue argument](residues.md). The new criterion permits all raw bits, including those inside the uncertain blocks. It is equivalent to the requested condition **both** at the strict eighth-power test price and at some fixed polynomial price. The block tests need not work for a common law or have a common design.

## Statement

Use $`P,g,d,H,q`$ and admissible matrices as in [the paired experiment](exposure.md#experiment), with $`\lg=\log_2`$. For sufficiently large $P$ take

```math
 b=\lfloor 2^{(\lg P)/g^2}\rfloor,\qquad g=\lceil\lg\lg P\rceil .
```

Partition the $q$ variables into $b$ blocks as evenly as possible. For $J$ a union of $g$ blocks, consider a binary AND/OR test which can also use unary input complements at positions **outside** $J$. Each distinct physical complement counts once. No negative occurrence of a position in $J$ is allowed. Thus the cost is on a single circuit, which may use the outside bits with both signs to make arbitrary choices of its internal computations. A signed circuit entirely on the outside can be put in this form with at most a factor of two on its gates plus any needed input complements. Each designated set has size at most

```math
 g\lceil q/b\rceil=O(Pg\,2^{-(\lg P)/g^2})=o(P/(\lg P)^c)
```

for every fixed $c$.

**Criterion.** For every matrix there is a partition as above for which, separately for each $J$ and **every** law on the positive bases, there is such a test of size $`s=O(P^\sigma)`$ and paired advantage $`\gamma=\Omega(P^{-\eta})`$, with common nonnegative exponents. The partition can depend on the matrix and order. The law can depend on the chosen set. The test can depend on all of these.

* The original fully monotone weak-test condition implies this criterion with the same bounds, even on any prescribed balanced partition.
* Conversely this criterion gives, for every original matrix and every law, a fully monotone test with advantage at least one half and size
  $`P^{\max(3,\sigma+2\eta)+o(1)}`$.

Thus existence for **some** exponents with $`\sigma+2\eta\lt6`$ is equivalent in the two versions. The analogous equivalence holds without the strict inequality, requiring fixed finite exponents. Neither quantifier over laws can be replaced by one convenient distribution. The proof also works for any larger or smaller prescribed $`b\ge g`$ with $`g\lg(b+g)=o(\lg P)`$. Taking the displayed $b$ makes the designated fraction vanish faster than any inverse polylogarithm.

## A small table for all count differences

Write $`C=\binom{b}{g}`$ and $`D=\binom{b+g-1}{g}`$. There are exactly $D$ possible block counts for a set of $g$ omissions, allowing repeated blocks. Choose integer weights $`w_i\in[1,D^2+1]`$ on blocks so that all those count vectors have distinct weighted sums. Indeed choose the weights independently and uniformly. For a fixed pair of vectors, conditioning on all but one differing coordinate leaves at most one weight causing equality, so the total failure probability is below one. Reduce sums modulo

```math
 M=g(D^2+1)+1 .
```

Every count vector in question still has its own residue since its ordinary sum of weights is smaller than $M$. We only have to distinguish these **differences**, not the much larger family of entire positive count vectors.

For each residue $r$, let $`R_r(x)`$ assert that some enabled $H$-subset has weighted sum $r$ modulo $M$. Produce every $`R_r`$ and every $`R_r(x\text{ with bit }i\text{ cleared})`$. Run the [subset recurrence](masks.md#price-of-the-shared-computation) once on all variables and once per omitted input, keeping every count from zero through $H$ and all residues in one run. Specifically each entry takes the OR of its old value and the AND of the current bit with the old entry at one smaller count and residue reduced by the current block weight, starting from the empty set. A missing position is hardwired low. This takes at most

```math
 2(q+1)q(H+1)M
```

binary gates in all. No modular arithmetic is required of a gate.

On an $H$-word exactly its residue passes. The deletion values are then all exact complements. On an $`(H+g)`$-word $y$, for a passing residue $r$ every such subset omits a $g$-set of weighted sum equal to the total of $y$ minus $r$ modulo $M$. The omitted **block counts** are therefore identical across all these subsets. Choose $J$ containing all the at most $g$ blocks with a nonzero omission count. For every position outside $J$, every enabled bit is indispensable to that profile. Its deletion value is zero. An absent bit already has deletion value one. So all signs outside this one $J$ are exact. The circuit never computes the identity of $J$.

## Combine independently designed tests

For a fixed matrix and fixed $J$ the class of tests in the criterion is closed under $`T^*(x)=1-T(\bar x)`$ at unchanged cost. Swap AND and OR and constants, leaving both kinds of input literal unchanged. Finite minimax as in [the parent reduction](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#exact-equivalence-and-one-sided-weak-testing) supplies a mixture with paired advantage at least $`\gamma`$ at every positive. Mixing equally with its dual gives acceptance at least $`(1+\gamma)/2`$ on positives and at most $`(1-\gamma)/2`$ on their complements. Use a majority of

```math
 m=2\lceil8\ln(4C)/\gamma^2\rceil+1,\qquad
 j=\lceil\lg m\rceil,\qquad W=ms+2^j j(j+1)/2
```

trials for this $J$. The same comparator price as in [the fixed-gap transfer](transfer.md#weak-test-through-to-zero-final-error) gives cost at most $W$ and error at most $`e^{-m\gamma^2/16}\le1/(4C)`$ on any fixed required word.

Build an OR over residues. In branch $r$ require $`R_r`$ and the AND of those majorities over **all** $J$, supplying the deletion values at $r$ for their complemented inputs. Positive inputs are always raw wires, including the inputs in $J$. Use the same chosen majority for each $J$ across all branches, instantiated as separate paid copies with their own complement wires. The resulting circuit uses only binary AND and OR. Its total size is at most

```math
 2(q+1)q(H+1)M + M C(W+1)+ M-1 . \qquad (1)
```

On a fixed positive, all majorities evaluated on their true signs accept together with probability at least $`3/4`$. This suffices in its passing branch. On a fixed negative, all majorities evaluated on their true signs reject together with probability at least $`3/4`$. In that event every passing branch has a corresponding $J$ with all required signs correct and therefore rejects. These probabilities use a union bound over $C$ events on the fixed word. Even if copies on inexact signs give arbitrary answers the conclusion holds. For any final paired law the expected advantage of the composed test is at least one half. Fix the choices for that law by averaging. There is no inner factor $P$ for making these majorities correct on all inputs simultaneously. The eventual host construction still enforces zero final error through [the outer price](transfer.md#weak-test-through-to-zero-final-error).

Finally $`C,D,M=P^{o(1)}`$ since $`g\lg(b+g)=o(\lg P)`$. Also $`m=P^{2\eta+o(1)}`$ as an upper bound and the comparator overhead is at most $`O(m\lg^2(2m))`$. This proves (1) has the announced exponent. Substituting this constant-advantage result into the [zero-error bound](transfer.md#weak-test-through-to-zero-final-error) gives sufficient fixed host exponents $`a\gt 2+\max(3,\sigma+2\eta)`$, preserving the strict test at eight.

## Which information is still missing?

One can use the same circuit with a more direct hypothesis. For each $J$, from the signed outside bits alone produce a list of candidate expressions. For a candidate vector $z$, verify $`Az=t`$ by signed XORs and require $`\bigwedge_i(\neg z_i\vee x_i)`$. The list bits and their signs are computed outside $J$, so only **positive** occurrences of $`x_i`$ are needed for $`i\in J`$. On true signs every negative rejects regardless of the list. A positive accepts exactly when its unique expression is listed. If these lists succeed simultaneously for all $J$ on a fraction $p$ of a given law, the compiled test has advantage at least $p$. One list entry costs $`O(q(H+d))`$ binary verification gates in addition to generating its two signs. Replace $W$ in (1) by the full list generation, verification and OR price per $J$. This version needs no amplification if the given simultaneous fraction suffices.

The [coupling obstruction](coupling.md) does not reject this more general access. It only controls predictors which ignore **all** positions of $J$. In the new criterion, a test can read those positions directly. Conversely fixing the outside signs gives a genuine remaining problem. Contract the span of the enabled outside columns. On a positive the remaining enabled columns are independent and contain the contracted target in their span. On a negative they are independent and miss it. For the same fixed outside word the counts still differ by $g$. An algorithm on each fixed outside assignment separately would require a shared implementation over all assignments, charged once including the signed choices. This is the first missing step. No bound here supplies such tests for every law on a suitable partition.
