# A larger width when only one outside literal is negative

**HOST · family · candidate class obstruction.** Keep the [seed, prescribed region partitions, price and promises](reserve.md#target-and-model). Write $`L=\log_2 n`$, $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$. For each fixed exponent $A$ there are constants $`\epsilon_A,\tau_A\gt0`$ for which a polynomial cover of price at most $`n^A`$ is impossible with all the following clause types allowed in each term.

1. An arbitrary constraint on a whole region and at most $`\epsilon_A k/L`$ further positions, as in [the signed estimate](rate.md).
2. An arbitrary regional predicate in disjunction with any number of positive input literals anywhere.
3. A disjunction of signed input literals of any width.
4. **New.** An arbitrary regional predicate in disjunction with outside literals of total width at most

```math
 u=\lfloor\tau_A(k/L)\nu\rfloor
```

with **at most one negative outside literal**. There is no limit on how many different negative positions occur across clauses. Relative to the first type this gains a factor of order $`\log_2\log_2 m`$ for this sign pattern. On fixing the inside word, the new exterior conjunction is dual Horn, meaning at most one negative literal per clause. The long clauses, extra negative positions per group and larger groups of [the signed bound](rate.md) can still be used with its stated restrictions and conclusion. All grouping and assignments of clauses to groups are fixed before the draw. Absorb any newly internal literals into the inside predicate.

[The control below](#a-limit-using-only-one-negative-literal) reaches the same order in the uniform estimate on extensions. That control accepts required losers.

## Count changes by their failed clauses

Write a clause with a negative literal as $`x_i\Rightarrow\bigvee_{j\in P_i}x_j`$, referring to $i$ as its negative position. Several clauses can use the same $i$. Delete tautologies. Let $g$ be a conjunction of such clauses and positive clauses, each of width at most $u$. Given a passing word $Y$, let $`B_Y`$ be the set of zero positions that make $g$ false on changing just that bit to one.

* If adding a set of ones causes failure, some failed clause has its negative position among the additions, and all its positive positions are still zero. Adding just this negative position already sufficed. Hence the minimal bad extensions are **exactly** the singletons in $`B_Y`$.
* If $`Y'\subseteq Y`$ also passes, every member of $`B_Y`$ is in $`B_{Y'}`$. The same witnessing clause works, since decreasing the word cannot turn on a positive literal.

On independent input bits with both values of probability at least $`1/64`$, take $`b\ge 10u`$ an integer and $`s=\lfloor b/(10u)\rfloor`$. Then

```math
 \Pr[g(Y)=1,\ |B_Y|\ge b]\le(26/u)^s .
 \qquad (1)
```

For each such $Y$ take $b$ of these positions and choose one witnessing clause for each. Join two chosen positions by an edge if either occurs positively in the other's witness. Every induced subgraph has at most $u$ times as many edges as vertices, by counting directed occurrences. We can pick an independent $s$-set in at least $`(b/4)^s/s!`$ ways. Each time choose a remaining vertex of degree at most $4u$ and remove it and its neighbors. At least half the remaining vertices have this degree bound, and at least half the original vertices remain before each choice because $`s(4u+1)\le b/2`$.

Add all positions of the chosen independent set to $Y$. Every selected clause fails, and every failed clause has a newly added negative position. Thus the resulting word identifies the entire set by reading the negative positions of **all** failed clauses, and determines $Y$. Each result has probability at least $`63^{-s}`$ times the original probability. Summing over distinct results gives (1) by $`s!\le s^s`$ and $`252s/b\le 26/u`$. With two negative positions the failed clauses need no longer specify which ones were added.

## Passing exterior completions

Use [the draw and constants of the signed proof](rate.md#test-every-completion-of-the-exterior-image-at-once). In particular $`\rho=k/m`$, $`\theta=R_0\rho`$, $`c_0=\lceil2^{32}(A+1)L\rceil`$ for the enlarged price exponent and $`H_0`$ is fixed. Fix a group $U$, the padding $C$ with its order, a size guess, the inside background and thinned mask, and an inside pivot guess $T$ of size $`t\le c_0/8`$. For one trial inside word the activated conjunction $g$ of type 4 outside $U$ is fixed. Substitute all positions of $C$, remove fixed literals and regard the outside background $`Y_0`$ off $`U,C`$ as independent bits at the original bias. Even if a clause becomes empty, the estimates hold since $g$ can then never pass.

Take

```math
 b=\lfloor1/(4H_0\rho)\rfloor .
```

For an arbitrarily large fixed $`M_0`$ we can choose $`\tau_A`$ small enough that

```math
 \Pr\left[
 T\subseteq S,\quad
 \exists D\subseteq S\setminus(U\cup C),\quad
 g(Y_0\cup D)=1,\quad |B_{Y_0\cup D}|\ge b
 \right]
 \le \rho^t2^{-M_0 c_0}.
 \qquad (2)
```

Here $S$ is the unconditioned image. The quantifier is over **additions** to the background. These include every provisional exterior needed for the [tree that guesses pivots](extension.md#correct-a-false-pass-by-guessing-some-new-pivots). We do not require (2) after arbitrary deletions from the background.

To prove (2) set $`j_*=\lceil K_1 c_0/\lambda\rceil`$ with $`K_1`$ large enough depending on $`M_0`$. If $`Y_0\cup D`$ passes, start at $`Y_0`$ and stop on first passing or after $`j_*`$ additions. Whenever the current word fails, take its first failed clause in a fixed order. A negative literal false there stays false on the larger word, so some positive position of this clause must belong to $D$ and still be zero. Choose such a position and add it. There are at most $u$ possibilities per step.

For a given background the list of all possible prefixes without insisting on compatibility with $D$ is independent of $S$. A path of length $`j_*`$ compatible with $D$ requires $`j_*`$ new image positions disjoint from $T$. The joint probability of this and $`T\subseteq S`$ is at most

```math
 \rho^t (u\rho)^{j_*}\le\rho^t 2^{-K_1 c_0/3},
```

by interpolation since $`t+j_*\le c`$ eventually and $`\log_2(u\rho)\le-\lambda/3`$. Choose $`K_1\gt 3(M_0+1)`$.

In the other case there exists a passing word $`Y_0\cup D'`$ with $`D'\subseteq D`$ and $`|D'|\lt j_*`$. It has at least as many dangerous zeros as the proposed completion. For each **fixed** $`D'`$ set its bits to one, simplify the formula and apply (1) on the remaining independent bits. This does not condition on which positions the prefix chose. The fixed positions are ones and cannot themselves be among the dangerous zeros. Requiring $`T\cup D'\subseteq S`$ independently and summing gives at most

```math
 \rho^t\sum_{j\lt j_*}\binom mj\rho^j (26/u)^s
 \le \rho^t\,2^{O(K_1 c_0)}(26/u)^s .
```

Now $`b=\Theta_{H_0}(k)`$ and $`\log_2(u/26)\ge\nu`$ eventually for any fixed $`\tau_A\gt0`$, since $`k/L=\Theta(\lambda^{3/2})`$. Hence $`s\log_2(u/26)`$ is at least a positive constant depending only on the seed and $`H_0`$ times $`L/\tau_A`$, eventually. Choosing $`\tau_A`$ sufficiently small after the other constants proves (2).

## Use in the signed bound

The new clauses enter the initial activated CNFs exactly like the original ones. Their widths are $`o(c_0)`$ and their number is charged in the description. Thus the [initial path estimates, eligible groups and records](rate.md#costs-with-a-reserve-of-constant-multiple-of-the-witness-length) remain valid. Choose $`R_0,H_0`$ as there and then $`M_0`$ large enough that (2) pays for the trial words and all groups, terms and numerical guesses. As before the trial words cost at most $`2^{3R_0c_0}`$ and the sum of the inside inclusion weights is at most $`\exp(c_0/4096)`$ per group. The error can be made at most $`2^{-c_0}`$.

For the first type use the [uniform cheap covers](rate.md#test-every-completion-of-the-exterior-image-at-once) at price $`2H_0\rho`$, decreasing $`\epsilon_A`$ if necessary. The cost at price $`H_0\rho`$ is at most $`1/4`$, since every member is nonempty. For the fourth type take the singletons from (2), of total cost at most $`1/4`$ at price $`H_0\rho`$. Use the union of these two covers. On a wrong provisional pass, restoring the actual outside pivots must violate one of these two types, because all remaining conditions were protected and the replacement is a stipulated loser. The union consequently gives a child of the guessing tree containing only new actual pivots. The combined cost is at most $`1/2`$, with overshoot $`o(c_0)`$, as required for the original tree sum. The constants $`R_0,H_0`$ in that sum are unaffected by how small the two width constants must subsequently be. This proves the bound.

## A limit using only one negative literal

At $`u=\lceil(k/L)\nu\rceil`$ use a fixed allowed main region in group $U$. The following menu has polynomial price with a fixed exponent. On every word in the strip some term passes with an activated exterior of width at most $u$ and just **one negative per clause**, with so many dangerous zeros that even a cover at price $`\rho`$ fails the required cost test.

Form disjoint batches outside $U$ of $`q=\lceil8(k+m/k)/u\rceil`$ blocks of length $u$, leaving a remainder of less than one batch. Each batch has $`o(m)`$ bits. Some batch has at least half its positions zero, since the exterior has $`(1-o(1))m`$ positions and the whole word has at most $`m/16`$ ones. Include every batch as a separate choice.

On a block label each word by its weight $w$ and its sum of occupied indices modulo $u$, numbering positions from zero. This uses [Graham and Sloane's constant-weight coloring, p. 37](https://fanchunggraham.ucsd.edu/ron/papers/80_05_constant_weight.pdf#page=1). Fix a label. For every $`(w+1)`$-set $`A'`$ of positions, at most one of its $w$-subsets has the assigned label, since deleting different indices gives distinct sums. Let $i$ be the omitted index of that subset, or any element of $`A'`$ if no such subset exists. Use the clause

```math
 \neg x_i\ \lor\ \bigvee_{j\text{ in the block outside }A'}x_j .
```

Every word of the assigned label passes. Whenever its support is contained in $`A'`$, it omits $i$. Otherwise it has a positive literal outside $`A'`$. Adding **any** one of its zero positions makes it fail the clause for the resulting support. The checksum only specifies which clauses to include. It is never supplied to the circuit.

Enumerate the label tuple for a batch. Add the same allowed parity predicate of the main region as a further alternative of every clause, with two choices of target parity as separate terms. At the given input use the batch above and its actual tuple and choose the parity predicate false. The block clauses are all activated. The number of terms is at most $`2m(u(u+1))^q=2^{O(L)}`$, since $`q\log_2 u=O(L)`$. Each term has at most $`q2^u`$ clauses with $`u=o(L)`$. A polynomial in $m$ per clause suffices for the literal occurrences, parity coefficients, membership data and wiring. The parity test uses a single regional count modulo $m$ with the indicated membership set. Including partitions and all weights fits one polynomial bound.

There are at least $`qu/2`$ dangerous zeros. Substituting the actual bits of $C$ forbids at most $k$ of these additions. Every **passing** smaller exterior, with the bits of $C$ still fixed, retains the remaining dangerous zeros by the second observation before (1). In particular this holds for the actual inside trial and the smaller passing exterior obtained by keeping the actual activated path in [the initial restriction](outside.md#test-new-inside-words-on-one-smaller-exterior). For the exterior equal to the original word it holds without any restriction argument. The required singleton cost is at least $`(qu/2-k)\rho\gt1/2`$. The example rules out a uniform bound such as (2) at this order without regard to price exponent. The OR accepts every word of weight $p$, including the specified losers.

## Checks

[Heads.lean](Heads.lean) verifies persistence under decrease, origin of a failed negative position, identification of the added set and the positive-position step for an implication. Pure positive clauses need only the monotonicity observation. Its four trust-zero reports use at most `propext` and `Quot.sound`. Run `python3 -B heads.py` here. [The script](heads.py) checks 15,826 extensions, 2,893 injective encodings, 19,307 passing completions with 10,411 positive steps, and independent-set counts in 27 directed graphs. The block test checks 1,020 words over lengths two through nine, 59,278 clauses and 7,806 passing subsets. The counting, probability bounds and application to the seed are hand proofs. No independent review or priority claim.
