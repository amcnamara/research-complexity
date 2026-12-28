# Reading addresses with more than one witness

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Earlier entry condition (22)](https://github.com/amcnamara/research-complexity/blob/76e00e69ac62c920e52badf9cff96e41f357bd50/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-high/addresses.md#a-paid-positive-transfer-with-changed-questions) · candidate

**Result.** Several certified values can create a false high even on a clean position. Two more Boolean tests allow empty slots and arbitrarily many values in other slots. It suffices that each high occur alone somewhere. There is a literal source test giving this guarantee on a subclass with unknown locations and a dense middle approaching the high threshold arbitrarily closely. The separate question of generating such slots for every source is essential.

## Quantifiers

Keep the [literal model (7)](https://github.com/amcnamara/research-complexity/blob/76e00e69ac62c920e52badf9cff96e41f357bd50/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-high/shield.md#literal-question-and-layout). Write $`N=2^n`$, $`X=\{0,\ldots,N-1\}`$, $`r_i=N+i`$. Given $`1^N`$ and a valid printed CLOCK source $e$ of length at most $`n/32`$, set

```math
 D_\zeta(r)=2^{\lfloor(1+\zeta)\log_2(r+1)\rfloor},\quad
 p_i=2^{-r_i}|\{w\in\{0,1\}^{r_i}:e\text{ accepts }w\text{ by }D_{1/8}(r_i)\}|,\quad
 H=\{i:p_i\ge2/3\},\quad U=\{i:p_i\gt1/3\}.
 \qquad (1)
```

Count each word once if it has any legal accepting path through the inclusive deadline. The desired output $O$ obeys $`H\subseteq O\subseteq U`$ whenever $`|H|\le N^\kappa`$, $`9/16\lt\kappa\lt3519/6250`$. No bound on $`|U|`$ is available. One deterministic algorithm must work for all sufficiently large blocks and all qualifying sources, including sources varying with the block.

Only the recovery implication uses $`G^{\rm all}_{1/2,\gamma}`$ at $`12/25\lt\gamma\lt1/2`$. This is [one deterministic procedure](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#machine-quantifiers) on separated $`1^\ell,v`$ in common time $`2^{O(\ell+1)}`$. In each large dyadic block $`W\le\ell\lt2W`$, outside at most $`CW^{1-\gamma}`$ lengths common to all valid tables $v$ of length at most $`(\log_2 W)/2`$, it returns zero at fractions at most $`1/3`$ and one at fractions at least $`2/3`$, under $`D_{1/2}(\ell)`$. Other replies are arbitrary.

## A false name without any errors

For $`L=2^{\lceil 3n/5\rceil}`$, let a fixed nondeterministic entry routine on binary $`N,e,t`$ have set $`V_t\subseteq X`$ of distinct labels it can return, $`0\le t\lt L`$. Ignore padding, rejection and invalid results. The choices use no bit of the external word. Suppose we ask each bit separately for existence of a return with that bit set. A separate test asks for a return whose original source accepts the corresponding prefix of the external word.

Use slot zero with labels 1 and 2, given in binary with final bits $01$ and $10$. Use no other nonempty slot. Let $`F_r=\lfloor 2^r(2/3)\rfloor`$, the integer written by $r$ alternating bits starting at one. Accept exactly the words less than $`F_r`$ in unsigned order, with two exceptions.

* At label 1 include equality.
* At label 3 accept nothing.

For large blocks only label 1 is high. All but two labels are a rounding step below $`2/3`$. The bit answers spell 3. The membership test has probability at least $`2/3`$ because it can always use label 1 on that label's accepting prefixes. This produces a low name and misses the high. All the displayed replies are forced on clean positions. Even the same name and membership bits arise with slot zero returning only 3, label 3 high by adding equality, label 1 empty and the other labels at the floor. One fixed entry routine can distinguish these two fixed descriptions and return the indicated alternatives. Each source uses a length scan, the alternating comparison and binary counters, hence fits $`D_{1/8}`$ eventually with constant description length. This refutes the direct bit reconstruction rule. A readout inspecting $e$ can distinguish these examples.

## A sufficient weaker relation

For the general transfer assume the following property for all sufficiently large qualifying inputs.

```math
 \forall i\in H\ \exists t\lt L\quad V_t=\{i\}.
 \qquad (2)
```

The routine can read the whole description. It may have any number of returning paths per label, no output in some slots and the entire block in others. Require uniform time $`o(N^{3/2})`$ on every branch for every slot of a qualifying input. Equivalently **for the construction**, one may define the sets using a specified truncation implemented within that cost, with (2) required for the truncated sets. A fast intended witness alone does not prevent a conflicting output on another path from affecting a question.

In addition to the $n$ name bits and membership, report existence of a value and existence of two **distinct** values. Use two independent runs on fresh tapes for the latter and compare the outputs. Both tests and all name bits have fractions zero or one, since the routine ignores the external word. Retain a slot only on positive existence and negative pair. For every retained slot, every successful history then gives the same address. Use the original membership answer only for that address. The independent existential tests need share no history. A high has at least one such slot. At a retained label $i$ the membership experiment has probability exactly $`p_i`$ by equal suffix multiplicities, so a low cannot pass. Crowded slots may have completely arbitrary membership replies.

A finite number of fixed or uniformly indexed partitions also works. For instance, to require just one slot with at most a fixed $k$ values containing each high, refine each slot by all patterns on up to $`k-1`$ selected bit positions. To isolate one value, choose one separating position against each other value. The number of subslots is polynomial in $n$ for fixed $k$. Apply the same four kinds of tests to the refined relation. A growing number of refinements must be charged separately.

## Exact expenses

Use $`W=8N`$, $`m=2^{\lceil n/8\rceil}`$ tables and $`T=2^{\lfloor13n/25\rfloor}`$ positions in one table per question. With $`J=L(n+1)^{O(1)}`$ slots after any indicated refinement,

```math
 T\mid W,\qquad T\gt 2CW^{1-\gamma},\qquad
 (n+3)JT=O\big(N^{28/25}(n+1)^{O(1)}\big)=o(mW).
 \qquad (3)
```

The strict estimates hold eventually. In column $c$ and at length $\ell$ use question number $`c(W/T)+\lfloor(\ell-W)/T\rfloor`$. Integer quotient and remainder determine slot and test. Reject unused positions. Direct enumeration of the fixed-size bit subsets takes polynomial time in $n$. Take the majority in each group of $T$. Every forced answer is recovered, independently of the replies in the free range.

Use [the same blank loader and fixed interpreter (18)](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#paying-for-descriptions-paths-and-readout). The raw source and column require at most $`(5/32)n+O(\log(n+2))`$ bits including framing. The full joint listing has length at most that quantity divided by $`\nu\gt2/5`$, plus lower order cost, eventually below $`(\log_2 W)/2`$. Fixed subroutines may increase the constant in the listing. The loader restores the external word. Compute its length and block and keep it separate from initialized entry tapes.

For membership run one returning path and use exactly the first $`r_i`$ bits. Apply the [joint-row check](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length) of a single history, replaying that list on every tape. Check the zero-time case, every movement including the last, and the inclusive ceiling with exponent the integer quotient by eight of the bit length of $`(r_i+1)^9`$ minus one, subtracting **before** division. Including tape travel, the additional time is $`O(N^{9/8}(n+1)^{O(1)})`$. Two entry runs, separation and resets, when needed, still cost $`o(N^{3/2})`$. Thus all intended computations fit the pooled deadline. Every listed table remains subject to that deadline even outside the promise.

List all $m$ descriptions, make all $mW$ calls in one round, and scan the answers and names. Costs besides the calls are polynomial in $N$. The common total time is $`2^{O(N)}`$ even for inputs outside the promise, with a bounded source scan and ordinary defaults at malformed inputs and early setup failures. The readout never searches over entry paths.

## A generation test on actual sources

Here is a uniform relation with no supplied list. Put $`i\in V_t`$ just when $`i\bmod L=t`$ and $e$ has a legal accepting history on the **single word** $`F_{r_i}`$ through $`D_{1/8}(r_i)`$. Guess $i$, write the alternating word and use the same joint-row check. Even two runs cost $`O(N^{9/8}(n+1)^{O(1)})`$. This establishes the full paid implication for sources where every high accepts this probe and no other probe succeeds in its residue. Arbitrarily many other residues may be crowded. The membership question remains necessary since a singleton probe may be the only word accepted at its label.

For example use any fixed nondeterministic computation on $`N,i`$ in time $`O(N^{1+\delta})`$ on all paths, $`0\le\delta\lt1/8`$. At ordinary labels accept the strict floor and add equality exactly on a successful computation. Require its successful indices to meet the cap and have distinct residues. They can lie anywhere. In reserved residues disjoint from them one can instead accept only equality, at one or all offsets there. Reserving two residues costs $`O(N/L)`$ labels. All other unsuccessful labels remain immediately below the threshold. The source can implement these operations directly on fixed tapes. The hypotheses concern the semantic behavior of the source, with no advice to the generator or the readout.

The cap alone does not imply this probe condition. One can delete equality from a high and replace it by the next word, or add equality to a competing floor and remove one smaller word. Each edit preserves the fraction and can destroy the needed singleton. In the latter case the two probes and all their Boolean flags can be perfectly clean. This distinguishes finding a usable address from protecting its bits once it is isolated.
