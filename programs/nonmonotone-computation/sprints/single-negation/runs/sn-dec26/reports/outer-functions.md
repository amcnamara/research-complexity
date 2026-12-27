# Extracting a positive circuit from a composition of copies

**Supervisor candidate for saving.** The short-proof comparison for alternating rows extends to every increasing outer function except a conjunction, a disjunction or a constant, allowing unused variables. In particular it works for **majority of three**. The extra cost in the new case is at most a factor linear in the original bit length. There is no bound here supplying the proof system from a single negation.

The starting observation is COMPOSITION's [alternating-copy statement](../tickets/sn-alternating-copies/statement.md) at `236844a584885c07eb9e7f31fd8dbfd7bc6794f2`. I use its [two endpoint errors and interval decoder](../tickets/sn-alternating-copies/interval.md) at `c410afa6b8d11e5b53e279782820b1873d01b8cf`. The new step handles the case where each endpoint depends on the other endpoint's input. It selects a single list of positive circuits from a table of all false and true inputs.

## Hypothesis and cost

Let $f$ be nonconstant increasing on $n$ bits. Let $`\Phi`$ be an increasing bit on $r$ positions with at least two distinct minimal true sets, one of size at least two. Consider the total function

```math
 F(X)=\Phi(f(x_1),\ldots,f(x_r))
```

on $r$ independent blocks. Assume the [short-proof model](../tickets/sn-growing-copies/statement.md) with $F$ as target. Precisely, positive banks $P,Q$ on all the raw bits each give $m$ labels and positive predicates $U,V$ take $m$ inputs each. Count their joint binary AND and OR gates in $c$. Inputs, wires, constants and fan-out are free. Allow arbitrary nonuniform choices, depth, sharing and mixed tests.

* For all $X$, $`Q(\bar X)\subseteq\overline{P(X)}`$. Bars denote bitwise complement and we identify words with sets of ones.
* Fix nonnegative integers $a,b,d$ with $a+b+1+d=m$. A short left proof is a set $I$ of at most $a$ labels with $U(I)=1$. A short right proof is a set $J$ of at most $b$ labels with $V(J)=1$. Every such $I$ intersects every such $J$, also off the images.
* At a true $X$ some short left proof lies in $P(X)$. At a false $X$ some short right proof lies in $`Q(\bar X)`$. The latter bank is evaluated on a separate abstract input. No raw complement is available to the circuit to be constructed.

Write $S_0(f)$ for minimum exact positive size on the original cube. Let $L$ and $R$ be the numbers of maximal false and minimal true words of $f$, respectively. Then

```math
 h=\left\lceil\log_2(1+\max(L,R))\right\rceil\le n,\qquad
 S_0(f)\le\max\{h(2c+1)-1,\ c+2^d\}.                           \qquad (1)
```

In particular logarithmic deficit gives polynomial cost. The bound needs no extra circuit for $f$. The direct alternating argument gives the sharper $`2c+2^d`$ in its own case.

## Three sections of one bank

Choose distinct minimal true sets $S,T$ of $`\Phi`$, with $`|S|\ge2`$. Pick $`i\in S\setminus T`$. On positions in $`T\setminus S`$ put the same input block $x$, on position $i$ put $y$, and on $`S\setminus\{i\}`$ put the same block $z$. Set all remaining positions to the zero word. Denote this restricted target by $g(x,y,z)$, and continue to write $P$ for its restricted bank. These substitutions use only wires and constants, and the original coverage and disjointness conditions apply on every substituted word.

For each false $w$ and true $t$ of $f$ the following identities hold on whole sections. Here zero and one in block positions are the constant words.

```math
 g(x,0,t)=f(x),\qquad g(w,y,t)=f(y),\qquad g(w,1,z)=f(z).        \qquad (2)
```

For the first identity the zero case has precisely $`S\setminus\{i\}`$ true, and the one case contains $T$. The middle identity switches from the same proper subset to $S$. The last switches from $`\{i\}`$ to $S$. Both proper subsets reject by minimality. The same three identities hold directly for majority of three. In this case there is no ternary restriction to an OR of a singleton and a two-input AND. To keep all three variables essential under identifications and pins would require a permutation, which preserves symmetry.

## When one pair of errors suffices

Set $`V^*(Z)=1-V(\bar Z)`$, a positive circuit by interchanging AND and OR and flipping constants. Form the two restricted tests

```math
 B_t(x)=U(P(x,0,t)),\qquad A_w(z)=V^*(P(w,1,z)).
```

Each costs at most $2c$. By (2) and proof coverage, $`A_w\le f\le B_t`$ everywhere. If there is a pair $(w,t)$ with $`B_t(w)=1`$ and $`A_w(t)=0`$, put $`D=P(w,0,t)`$ and $`E=P(w,1,t)`$. Then

```math
 a+1\le |D|\le |E|\le m-b-1=a+d .
```

Indeed $D$ itself would be a short left proof if smaller, disjoint from a short right proof at a false input. At the top, the complement of $E$ would be a short right proof if $E$ were larger, contradicting the short left proof there. By positivity $`D\subseteq P(w,y,t)\subseteq E`$ for every $y$. At most $d-1$ coordinates can change.

Use the earlier interval decoder. On the image, containing a short left proof exactly recognizes truth by intersection and coverage. For every subset $J$ of $`E\setminus D`$ such that $`D\cup J`$ contains a short left proof, include the conjunction of the corresponding varying coordinates. Their OR computes $f(y)$ by (2). A constant image is impossible. Computing every subset conjunction once, by adding the last coordinate to a smaller conjunction, then OR-ing the chosen terms costs at most $`2^{|E\setminus D|+1}\le2^d`$ beyond the restricted bank. Only this winning circuit is built.

## When no pair of errors coincides

Index rows by the $L$ maximal false words $w$ and columns by the $R$ minimal true words $t$. Color the entry one if $`B_t(w)=1`$, zero otherwise. At every one entry $`A_w(t)=1`$ by the absence of coincident errors. The color table is used only to choose the wiring.

Start with all rows and columns. If any remaining column has at least half zeros on the remaining rows, keep its $`B_t`$ and delete those zero rows. Otherwise some remaining row has at least half ones on the remaining columns by counting entries. Keep its $`A_w`$ and delete those one columns. Stop when either side is empty.

* If rows run out, AND the retained $`B_t`$ tests. They all accept every true word. Every maximal false word was rejected by at least one of them, so positivity rejects every false word.
* If columns run out, OR the retained $`A_w`$ tests. They all reject every false word. Each minimal true word was accepted by at least one of them, so positivity accepts every true word.

A step deleting columns never deletes rows, and conversely. Thus the successful list alone covers its entire original side. Each step taken on that side at least halves its remaining size, so at most $h$ circuits and $h-1$ combining gates suffice. This proves (1). The other list costs nothing in the final circuit.

## Scope and checks

A nonconstant increasing outer function with just one minimal true set is an AND on that set. If all its minimal true sets are singletons it is an OR. Those cases do not supply the three sections in (2). The [deficit per copy estimate](../tickets/sn-growing-copies/axes.md) remains relevant to the OR case. No lower bound for a pure AND or OR follows from this distinction.

For a fixed eligible outer function, polynomial positive size of $f$ is also sufficient to supply these systems. Compute $F$ positively by copying $f$ and using a fixed positive expression for the outer function. Put $F$ on label one of $P$ and its positive dual on label one of $Q$. Use two unused labels, $a=b=1$, $d=0$, and ask for label one in both predicates. This reverse implication pays for the outer circuit when the outer function varies.

[Lean](OuterFunctions.lean) proves the halving and list alternatives for arbitrary Boolean tables, and the interval arithmetic given the two size inequalities. [Python](outer_functions.py) enumerates all 65,536 four-by-four colorings and all eligible outer functions of arities three to five, with counts 7, 140 and 7,522. It also checks the absence of nested opposite errors for the indicated four-label budgets and 1,408 larger endpoint examples, 336 attaining the bound on varying labels. The reductions from the proof hypotheses and physical circuit prices are hand arguments. Independent review and priority remain open.
