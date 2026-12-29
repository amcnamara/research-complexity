# A shared oracle defeats the polynomial tag bound

**Claim.** There is a bit oracle $O$ with $`\mathsf{NP}^O\subseteq\mathsf{SPP}^O`$ such that every uniform deterministic polynomial time tag verifier of polynomial tag length normalizing even on **exactly three** common pairs, respecting genuine projection, incurs the following cost. At infinitely many raw arities $n$, there is a doubly mixed instance with more than

```math
\frac{(2^n-1)(2^n-2)}{2000 q(n)^2}
```

passing tags over one actual pair. Here $`q(n)\ge1`$ is a polynomial clock bounding membership reads in one tag computation on the family. The full printed input is available to the verifier. All oracle gates in the descriptions, both verification and counting machines and any preprocessing use the **same** oracle. The new instance has $`O(n\log(n+1))`$ printed bits for $`n\ge2`$. Nothing is required of the signed totals on mixed inputs. No multiplicity bound is assumed even on the triple inputs.

The [earlier oracle](https://github.com/amcnamara/research-complexity/blob/8b7d656993c896c8d80432f3e6fb098ab4c6d5d4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bounded-tags/oracle.md) obtained a lower bound using a fixed net **on mixed inputs** above a known word. That inference is unavailable here. The proof below truncates at hidden addresses to produce the decision trees of [the three-pair bound](three.md). The mixed cost itself controls how much this can spoil the triple answers.

## Legal oracle prefixes

Reserve raw addresses $0z$. Reserve separate coding addresses $1cj$ where $`\lvert c\rvert=d\ge1`$ and $`\lvert j\rvert=3d`$. This choice prices longer index strings than in the earlier construction. Set unused addresses to zero. A code $c$ describes a nondeterministic oracle machine, input and a unary clock of at most $d$ steps, with length-delimited fields. Let $`b_c`$ be its bounded acceptance bit, zero for malformed codes. Writing each query bit takes a step, so $`b_c`$ depends only on oracle lengths through $d$. Require the block with prefix $1c$ to have precisely

```math
m_c+b_c\ \text{ ones},\qquad m_c=2^{3d-1}.
```

This prescription at length $4d+1$ can always be met in increasing length order. Raw bits are unrestricted. Every oracle obeying it has the claimed containment. For each NP machine with fixed polynomial clock, print $c$ in polynomial time, count the passing $j$ by membership, and subtract the count of all $3d$-bit indices whose first bit is zero. This difference of two oracle witness counts is the desired indicator. No machine needs to compute the whole block or know its ordering.

## A stage against one verifier

Enumerate polynomially clocked verifiers with polynomial tag length bounds, repeating every candidate infinitely often. Include any preliminary computation on the printed input in the clock. Work after a legal prefix through whole lengths. Pick $n$ larger than the frozen lengths. In the [three-pair family](three.md) fix the colour and port, take $`N=2^n`$, and implement $U(z)$ by the single query $0z$ with every input wire explicitly named. All other operations, including the right quadruple test, have ordinary printed circuits. Thus, for each $n$, exactly the same printed string is used in all worlds. In particular inspecting the syntax reveals no information distinguishing their raw rows. This statement uses oracle gates. It would fail if the truth table of the hidden row were also supplied.

Put $q=q(n)$, $D=(N-1)(N-2)$ and $`B=\lfloor(N-1)/(2q)\rfloor`$. Choose $n$ large enough that $`N-1\ge8q`$. Bound all oracle address lengths in every tag computation, including rejection and evaluation of the maps, by a common finite $`H\ge n+1`$ from the syntax and clocks. Fill legally through $n$, leaving the row of $N$ raw bits at length $n+1$ active. Fill other fresh raw entries through $H$ with zeros. In every new coding block choose a uniform random order of its addresses, independently. For each possible active row use the same orders and assign the ones to the first $`m_c+b_c`$ positions, recomputing each $`b_c`$ in increasing length order in that world. This randomness is only finite averaging in the proof.

Call a block relevant if $`d\ge n+1`$. Others cannot depend on the active row because all their clocked queries are shorter. Across worlds the only possible disagreement in each relevant block is at its pivot, the address occupying position $`m_c+1`$. The minimum relevant half size is

```math
M=2^{3(n+1)-1}=4N^3.
```

Even where some relevant blocks do not exist below $H$, the same bound applies to every possible hit.

For each fixed order sample, **reject** a tag immediately if its computation reads any relevant pivot. Apart from the active raw row all remaining answers are fixed. The truncated computation above each known anchor $`w_i`$ is therefore a decision tree using at most $q$ other raw reads. A passing tag still passes with the original sign in the untruncated world. Reading the known mark itself has a fixed answer. This is an analysis device, with no assumption that the verifier can identify pivots.

If some admissible extension fails the triple specification, freeze that failure. Assume henceforth correctness on every triple for all orders. For each order sample let $`p_i`$ be the truncated mean above anchor $i$ on rows with $B$ additional marks, and let $p$ be the average of $`p_i`$ over anchors and orders. Write $`\delta`$ for the probability over orders and a uniform triple that its truncated total differs from one. By averaging [inequality (1)](three.md),

```math
D\le10\delta D+1920 q^2p.
\qquad (2)
```

## Bounding lost tags without a triple cap

Let $A$ be the expected number of original passing tags **summed over all three anchors** on a uniform triple, and $J$ the expected number of these tags lost to a pivot. No size limit on $A$ is imposed. Since only deletion changes the sum, $`\delta\le J`$.

Fix the triple independently of the orders. Condition on the entire completed membership prefix of **that one world** through $H$. The original accepting paths are now fixed, including every adaptive choice and every rejection. Within a relevant block, the pivot is uniform over the $`m_c`$ excluded addresses if $`b_c=0`$, and over the $`m_c+1`$ included addresses if $`b_c=1`$. Indeed, the prefix fixes the required initial set in every block. Conversely, all orders with these initial sets give that prefix by induction on length. The higher codes use only membership, so they reveal no internal permutation of the included or excluded addresses. This conditioning would not be justified if the prefixes for several raw rows were exposed jointly.

Thus each of the fixed accepting paths hits a pivot with conditional probability at most $q/M$ by a union bound. Summing over original passing tags and then averaging gives $`MJ\le qA`$. This is a relative loss estimate. An absolute union bound using the full tag universe would depend on its possibly very large size.

For every fixed order sample, each of the three anchors in a triple has at most $`32 q^2p_i`$ surviving tags by the pointwise leaf estimate in [the mixed-row proof](three.md). That estimate uses only two other positive addresses in the triple, and charges the whole surviving set of accepting paths at that anchor. In a uniform triple each anchor occurs with probability $3/N$. Consequently

```math
A-J\le96q^2p,\qquad
(M-q)\delta\le (M-q)J\le q(A-J)\le96q^3p.
```

Since $`24qD\le M-q`$ in the stated range, this implies $`\delta D\le4q^2p`$. Inserting it in (2) gives

```math
D\le1960q^2p.
```

The [Lean arithmetic](Weight.lean) verifies these loss and combination steps. The conditional counting and decision-tree instantiation are mathematical arguments above.

## One oracle

Some sample, mixed row and marked address attain at least the mean $p$. The untruncated passing count there is at least as large. Freeze that extension through length $H$. The strict threshold in the claim uses the slightly larger denominator $2000$. If instead the stage froze a failure, the same clock bound preserves that failure, since the entire tag computation for every word, including rejected tags, sees no longer addresses. The source, pair counts and free or promised status depend only on the active row. Iterating on strictly increasing lengths gives a single legal oracle. A verifier correct in the final oracle cannot have been frozen in failure, so every one of its infinitely many stages witnesses the large **mixed** passing count.

The negative result includes the one-or-three promise, a cap of three and the unrestricted singleton problem, since each demands the triple totals tested here. Giving the verifier the triple promise as its sole obligation does not change the lower bound. The graph descriptions are fully visible, with the oracle data external. This rules out a relativizing implication from SPP containment to the stated polynomial tag bound. It yields no such separation for ordinary printed circuits.
