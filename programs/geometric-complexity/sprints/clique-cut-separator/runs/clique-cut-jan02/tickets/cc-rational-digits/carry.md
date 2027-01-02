# Which signed layer survives a binary carry?

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The observations here are **all digits** of the coefficients of the one quadratic on the common assignments. The physical problem of obtaining those coefficients without a supplied grouping is separate. No high-order sign library or decomposition into complementary spans is used.

## Output contract

On $h$ axes write $`t_i=0,1,-1`$ for an omitted, positive or complemented literal. Let $`s_t(x)`$ count true literals and $`P_t=g(s_t)`$ where $`g(j)=(j-1)(j-2)/2`$. For a quadratic $P$ given by ordinary multilinear coefficients, propose a list of terms. Covering one genuine explanation with **one set of weights for all coefficients** suffices. Additional terms are harmless. Let $M$ be the mixed array. Each atom contributes $`t_i t_j`$ to $`M_{ij}`$ for $`i\ne j`$. The diagonal is unobserved.

Suppose that after an allowed common positive scaling the mixed readings have an explanation
```math
             M_{ij}=\sum_{p=0}^{w-1} 2^p \sum_{t\in L_p}t_i t_j .          \qquad (1)
```
At a given level the supports are pairwise disjoint and each has at least three elements. A level can be empty. Initially consider either of the following.

* The terms all have the same support **size**, which may be unknown. They may be regrouped and reoriented independently at every level.
* There is at most one term per level. Sizes may change, except that the next support must never equal the current one with just one element deleted.

There is a polynomial readout giving both orientations of every term in (1). Only the signed integers and a bit-length cap enter the readout. A common scaling must be visible or included among the guesses, with its generation and bit work counted. For example use the exact integer denominator of the homogeneous reading, or clear a known power of two. The digits of the term weights are a **sufficient family for coverage**, not restrictions imposed on the final real allocations. In particular a feasible list may realize a different decomposition. To cover the whole polynomial we require that some positive explanation uses terms recovered this way and any extra paid positions, for example the empty term. The test on mixed coefficients alone cannot validate a polynomial.

## Two adjacent levels

At each step subtract the terms already read and divide by the power of two of the current level. Retain exact signed integers. The odd mixed positions are disjoint cliques whose nonisolated components identify the current supports. Call one such support $A$. Let $J$ be the parity of the floor quotient by two of the current mixed array, and $E$ the indicator of the union of the next cliques. On $A$ write $`a_i`$ for the bit encoding the current polarity. The identity
```math
      \left\lfloor\frac{(1-2a_i)(1-2a_j)+2z}{2}\right\rfloor
                        = z-(a_i-a_j)^2
```
holds also for negative $z$. Thus on $A$ we have $`J_{ij}=E_{ij}\oplus(a_i\oplus a_j)`$. Between different current blocks, or at an isolated endpoint, $`J=E`$. For each triple in $A$, the parity of its three $J$ bits equals that of $E$. This is the classical two-graph invariant of switching, compare [Evans, Hubička, Konečný and Nešetřil, p. 2](https://arxiv.org/pdf/1812.11157#page=2). We need to identify the next clique edges in its switching class.

If any member of $A$ has a $J$ neighbor outside $A$, a next clique crosses the boundary. For equal support sizes, no other next clique can fit wholly inside $A$, since the crossing clique uses up at least one element there. For one term per level the same conclusion is immediate. Consequently $`E_{ij}=1`$ inside $A$ exactly when $`i,j`$ have a common external $J$ neighbor. If no clique crosses and sizes are equal, the only choices inside are the whole clique or no edges. Any triangle distinguishes them.

For one term of varying size and no crossing, let $`B\subseteq A`$ be the internal next support or the empty set. Each triangle parity is the majority of the three membership bits of $B$. The only ambiguities are as follows.

1. All zeros means at most one member, giving the empty edge set.
2. All ones means at most one nonmember. Under the no-deletion condition this forces $`B=A`$.
3. Otherwise there are at least two members and two nonmembers. Guess one member and one nonmember, then read every other membership by the majority with those two. Check all triples. The answer is unique. Indeed two indices have different membership precisely if some other two indices give different majorities on substituting the first index for the second. For the forward implication use a further member and nonmember. Hence the two classes are determined, and complementing them reverses every majority.

Subtract the recovered $E$ by exclusive-or within $A$. The signs relative to any pivot in $A$ now follow from its incident cut bits. Include both orientations. Subtract its signed pair products in ordinary integer arithmetic and divide the remaining array by two. At an empty level just divide by two. Repeating proves the claim by induction, without charging a choice of orientation at each step. On arbitrary inputs cap the loop, check the stated clique and cut identities, and allow failed guesses to emit empty positions. Soundness comes from checking the **original** coefficients or physical pair array.

## How much ambiguity can be paid for?

In the second case permit up to $q$ one-element deletions. At any all-one triangle table permit each of the $`|A|`$ deletions as well as the full support. Guess in advance the levels of the actual deletions and the omitted labels. Thus
```math
                  \sum_{j=0}^{\min(q,w)}\binom wj h^j
```
runs suffice. This is polynomial for bounded $q$ and quasipolynomial for polylogarithmic $q$. A potentially ambiguous table itself costs no extra branch if the next support is actually full. In particular an arbitrarily long repeated equal support is free of this branching cost.

The ambiguity can persist in the **entire** mixed array. Let $S$ count the hits on all but one of the current positive literals, and let $x$ be the remaining bit. The two explanations
```math
                g(S+1-x)+2g(S+x),\qquad g(S+x)+2g(S)
```
have the same mixed data. Their difference is $`S-1`$. On each edge at $x$ the first explanation has the signed carry $`-1+2=1`$, and the second uses $`1`$ at the low level only. Thus declaring the next support from the mixed array alone can choose the wrong terms. This example is **not** indistinguishability on the complete words.

There is a second exact readout when a single generator per level is present in **all** coefficients. It permits unlimited deletions provided the length is three or is not congruent to three modulo four. A positive literal at a term with $a$ complements has linear coefficient $`a-1`$, a negative one has $`2-a`$, of opposite parities. This determines relative signs. For length $k$, reversing all signs changes the polynomial by
```math
                  g(j)-g(k-j)=(k-3)(j-k/2).
```
At even $k$ the change has odd slopes on the support, and at $`k\equiv1\bmod4`$ an odd constant. At three it vanishes identically. Match the full low bits, subtract the term and continue. At an empty mixed level only a constant atom or zero is permitted in this variant, distinguished by the constant bit. If up to $q$ longer terms have length congruent to three, try both reversals there, with at most $`2^q`$ runs. Unlike (1), this second readout cannot ignore an unknown additive affine part.

## Price and evidence

For one mixed run there are at most $`2hw`$ proposals. The tests of components, crossing pairs, majorities and signs take at most $`O(wh^6)`$ Boolean operations plus signed arithmetic with $`O(w+\log(h+2))`$ bits, at polynomial bit cost. Use this width also after clearing denominators by enlarging $w$ first. A bounded fan-in circuit implementing the loops with conditional selection has polynomial size per run, constructible in polynomial time in the stated bound. Combine the paid lists across guesses. [The signed lift price](../cc-rational-overlap/slice.md#lift-price) at `9e3983e47149ebcb1f23c48878231af3604f2ef2` includes the cube, a constant number of rows per gate, a bounded nonnegative mass per position and $`O(h^2\log(h+2))`$ four-inequality bit products per position. Its coefficient length is $`O(w+\log(h+2))`$. The mixed readout works equally as a source of candidate masks, with the physical equations then checked on all fields. Positions found from a special branch cannot license acceptance of a negative reading.

Run `python3 -B carry.py`. The [integer checks](carry.py) cover 471 majority families through eight labels including 39 ambiguous cases, 4,912 collision readings and 828 regrouped equal-size terms across 220 levels plus 140 varying-size terms. [Carry.lean](Carry.lean) checks signed floor division, triangle parity, majority and the deletion identity at trust zero. Only `propext` and `Quot.sound` occur. Recovery, the second readout and cost are author arguments. This comparison with classical switching concerns a particular digit calculation. Priority and independent verification remain open.
