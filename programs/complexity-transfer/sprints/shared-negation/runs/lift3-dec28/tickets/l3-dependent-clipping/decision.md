# Reusing one count across dependent local tests

**MERGE · reuse · candidate.** A late bank can vary by a linear amount at one fixed comparison. Its local tests can still share that comparison if the joint overlap below is small. There is also a necessary condition on what the circuit observes when the early stage has **already forced rejection**. The necessity and the matching example concern the actual final decision.

Use the [fixed ordered split experiment](closed.md#experiment-and-claim) with both full closures, the singleton charge, physical AND, OR and NOT gates and the literal $`P^8`$ budget. Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and $`h=\Theta(P/\ell)`$. No new independent review is claimed.

## What survives a change of comparison

1. [Two traversals](closed.md) use the original induced packing, Index lifting and rational Tseitin degree premises. On one residual installation two linear banks of permissions have decision $`A(u)\land B(z)`$. If $A=0$, a propagated version of the second bank is all zero. Nevertheless for any correct decision with $k$ physical NOTs, at least half the failed early settings under one fixed law need $`R(u)=\Omega(h^2/2^k)`$ distinct NOT-input words as $z$ varies. All raw inputs remain available. This also lower bounds one plus the number of adaptive late-block reads needed to predict the word in the worst case. In particular $`R=O(P/\ell^2)`$ forces $`\ell-O(1)`$ NOTs in that class, even without any requirement to output either bank count.
2. [The matching selector](selector.md#one-selector-with-a-coarser-comparison-on-failure) keeps a coarse late count on suppression. It needs $`K=\lceil\log_2(Da+s_*+m_0+2Q)\rceil`$ NOTs for the full application, with $`a,s_*=O(h)`$ bounding the early and late bin indices, $`m_0\le2^{k_0}`$ regional levels, $D$ the rounding multiple and $`Q=2^{k_G}`$ settings of a fallback. With the reviewed all-order fallback and $`D=\lceil\ell\rceil`$ it is exact on the full closures with $`O(P^7)`$ gates, $`\Theta(P)`$ levels and $`O(P/\ell^2)`$ closed settings. The product bound is sharp in order here. Omitting the fallback permits the match down to $`\Theta(h)`$ levels on the supported restriction. No improvement of the known full-host NOT count follows.

## What can be constructed at the two targets

[Compensation](padding.md) charges an initial bank bit by the maximum number of arguments it reaches **within one** later local predicate, with a floor of one. For a late bit $y$ with support weight $a$, positive thresholds of $a+1-y$ supply the missing count for a single weighted rank. Let $W$ be the sum of these charges. Positive bridges and support sizes may be large. [Signed controls](control.md) can switch the supports before measuring overlap. They use count partitions with a sum $`b_0`$ of maximum cell indices. For any fixed $`w=\Theta(\ell)`$ sufficiently small for local clipping, take

```math
 B=b_0+\lfloor W/w\rfloor .
```

A correct residual of this form gives a full decision using both regional outputs with $`\lceil\log_2(m_0+B)\rceil`$ NOTs and $`O(P^6)`$ total gates at the specified input prices. [Truncating the largest local compensation lists](mixed.md) reduces the fixed-score cost to $`O(P^5(1+B))`$. Summing all score bins as one trial then costs $`O(P^5(1+B)^2)`$. The mixed receiver allows a different signed network for each residual law pair with absolute acceptance gap at least $`(1+B)/M`$. It yields $`\lceil\log_2(m_0+8M)\rceil`$ NOTs and $o(P^8)$ gates at $M=o(P)$. The midpoint needs $`M=O(P/\sqrt\ell)`$, the endpoint $`M=O(P/\ell)`$ for this transfer. Intermediate unbounded savings, other fixed degrees and their scope are given in [the trial calculation](mixed.md#make-one-trial).

On the [switched installation](control.md#a-law-that-defeats-global-positive-coverage), taking supports after the controls are known changes the charge for this representation from $`\Theta(P\ell)`$ to $O(P)$. The endpoint holds for arbitrary small-task settings and any $`O(P/\ell)`$ selected weights of a linear task, even across gaps. A linear change in the later bank at fixed counts is tested [on actual residual negatives](padding.md#test-on-a-genuine-two-stage-residual). These are all-order restricted results. No subsequence gain on the full family is asserted.

## First missing implication

Global positive coverage is ruled out by [GUARD's positive expansion obstruction](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/computed.md#an-obstruction-even-on-computed-inputs) under the same three premises. The signed example accepts a whole law on which that hypothesis fails. It leaves open whether **every** pair of residual laws admits a sufficient absolute gap at the stated cost. On the lower side, raw comparisons with many distinct settings even after failure are still possible. Thus neither unrestricted midpoint is proved.

The next decision is whether a small collection of signed count partitions can capture a sufficient gap when large-task weights are diffuse and control-dependent overlap remains small. Any negative test must survive both the switched masks and the coarse comparison on failed rows. [Sources, priority limits, Lean coverage and reproduction](checks.md) are separate from the mathematical claims.
