# From a rule to an effective bound for the sentence

**Theorem.** It is decidable from the input sentence whether both signs can occur arbitrarily often on one finite graph per count. Equivalently, there is a total computable bound on the first impossible count whenever that count exists.

Here and below the input is the ordinary two-name graph syntax and the functions $P,U,G_R$ are those of [the finite test](finite.md). In particular the graph for $k$ may differ from the graph for $`k+1`$.

## Choosing the rule

There are effectively finitely many homogeneous rules $R$ per sentence. By [the two searches](certificate.md#a-computable-extension-test), for each such rule we can decide whether $`G_R(k)`$ holds at all positive counts. For a negative rule find its first failing count $`b_R`$. Let
```math
 b=\max\big(\{1\}\cup\{b_R:R\text{ negative}\}\big).
```
If the actual table of a graph on $b$ paired positions has rule $R$, that same rule is realizable at every length. Indeed genuineness is hereditary under keeping fewer positions, so no negative rule can be realized at $b$. Here extension means existence of a realization at each larger length. The very same graph need not be extendible.

For any $m$ one can compute a number $`J_\theta(m)`$ such that every graph with at least that many starts of each sign has an actual table on $m$ paired positions given by a homogeneous rule. Choose the large list of pairs in any order. For each $`j=1,2,3,4`$, color its $j$-subsets by all lookup answers using exactly those positions, with arguments written in rank order and finite sign and letter tags. Do not include vertex identities. Equality of named points is recorded as a bit. The number of possible records is effectively bounded from the syntax. Finite Ramsey successively gives a subset of size $`\max(m,4)`$ homogeneous at all four arities. Take $m$ positions from it and keep every vertex of the graph. The cell counts, identifications, letters and adjacencies are unchanged on retained arguments, hence this is a genuine rule at length $m$. For unused argument patterns choose any values. This is [the parent selection](../logic-proof-shorter/ramsey.md#completeness-on-every-unbounded-sentence) at `3702f8f6fa4a9dbdc78269bd2ec6a2ff80d6db9c`. Its finite parameters here are computable, even by testing all colorings at successive candidate sizes once the output size and color bounds are specified.

Consequently with $`B_\theta=J_\theta(b)`$,
```math
 P_\theta(B_\theta)
 \quad\Longleftrightarrow\quad
 \exists R\ \forall k\ge1\ G_R(k)
 \quad\Longleftrightarrow\quad
 \forall k\ge1\ P_\theta(k).
```
The forward implication selects a rule at $b$ and applies the extension test. A rule working everywhere supplies the required graphs. The remaining implication is immediate. In particular a single rule suffices in the positive case. There is no assumption that rules which merely pass the **weaker** local checks of the parent reproduce themselves under restriction. If even such a test succeeds at $`B_\theta`$, it gives a real graph there, which suffices for selection of a possibly different, genuine rule.

This proves the computable bound. More generally, given any total decider of the all-count property, return one in the unbounded case, and otherwise search $`P_\theta(1),P_\theta(2),\ldots`$ by finite tests to the first no. This computes a bound with the stated conditional guarantee. Conversely a total bound with that guarantee decides the all-count question by the finite tests up to the bound, by monotonicity even just the last one for a positive bound. The bound is only required to cover the first failure **if there is a failure**.

## Exact size and effective startup

For
```math
 k(n)=\left\lceil\sqrt{\left\lceil\log_2(n+1)\right\rceil}\right\rceil ,
 \qquad K=\max(10q+8,B_\theta),\qquad N=2^{(K-1)^2},
```
there is a computable finite prefix and **one constant tail bit** for the exact-size language. Indeed the block for a given positive $k$ starts at $`2^{(k-1)^2}`$. For every $`n\ge N`$ we have $`k(n)\ge K`$ and
```math
 H_\theta(k(n))\le 2^{(10q+6)k(n)}
 \lt 2^{(k(n)-1)^2}\le n .
```
Here $q$ counts existential occurrences after eliminating universals, rounded up to one. The [parent bounds](../logic-proof-shorter/ramsey.md#an-explicit-transition-for-the-assigned-count) follow by substituting $`u=2kq`$, $`g=2^{q+1}`$ into $H$ and using $`k-2\ge10q+6`$. In the unbounded case every $`U_\theta(k)`$ is true and stabilization gives yes. In the bounded case $`P_\theta(B_\theta)`$ is false and no such count is possible. Thus the tail bit equals the decision just proved. There can still be earlier exceptions.

A compiler can run the decision and the bound computation, evaluate all smaller positive sizes by finite graph enumeration at their own thresholds, and output the table of answers followed by the tail bit. A unary input scan can advance along this table once per symbol and then remain at the terminal bit. This gives a deterministic time bound $`C(\theta)+O(n+1)`$ on a multitape machine, with $C$ total computable, including all setup and table writing. Run the terminating compiler and count its steps to obtain such a startup bound. Equivalently there is an effective construction of a unary finite automaton for each slice. No small or elementary bound on compilation is claimed.

For the original [increasing fallback](../logic-proof-shorter/ramsey.md#turning-a-sufficient-test-into-a-uniform-decision), the implicit cap on slow iterations can now be replaced by $`B_\theta`$. In the bounded case the first false $U$ occurs no later than the first false $P$, and in the unbounded case the fallback is never needed. The fast search and all finite work through this cap have computable bounds. The direct compiler above avoids even the fast search at evaluation time.

More generally, for **any** supplied count $k$ the bit $`U_\theta(k)`$ can be obtained from a computable finite table with a constant tail in $k$. In the unbounded case the table is all yes. In the bounded case compute the finitely many entries before $`B_\theta`$ and return no thereafter. This does not identify $`P_\theta(k)`$ with $`U_\theta(k)`$ at small counts. For a general fixed polynomial-time unary $`f(n)=o(\log(n+1))`$, the parent still compares $n$ with $`H_\theta(f(n))`$. Given an effective rate of convergence, one can compute a threshold beyond which this comparison always succeeds, for instance by eventually imposing $`(10q+6)f(n)\le\frac12\log_2(n+1)`$. Then finite preprocessing and a call to $f$ suffice even when $f$ oscillates. Without a supplied or derivable rate, the mere asymptotic promise does not give that last threshold by the same argument.
