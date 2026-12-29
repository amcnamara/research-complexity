# The additive degree for a list chosen separately at each length

Use the [parent claim](../bit-linear-exponent/evidence.md#exact-claim) and [printer](../bit-linear-exponent/printer.md) at `c94d1d29d58a161ce69153e3285e8b2dbebc9902`. All references here to the parent use this version. Fix $`0\lt\epsilon\lt1`$, integers $`d\gt1/\epsilon,\ a\ge0,\ w\ge1,\ h\ge3`$ and $`n=2^b,\ m=n^d,\ k=m-n,\ M=m^a`$. Carry over the full ordered product, positive certificates, printed measure and error bound. The following argument is conditional on the parent's estimates, including its completion supply.

**Claim.** At every sufficiently large scheduled length there exists a sublist of distinct parent backgrounds of size

```math
J=m^{\max(h,w+1)+a+1}
```

simultaneously giving at least three quarters clean at every qualifying core against every permitted marking. The sublist can be sampled with high probability in polynomial time at fixed arity. The direct deterministic selection by enumerating all the tests below has an excessive clock.

The important count is a count of supersets of the errors attributable to a term. A term may involve every possible name tuple and every affine predicate. Counting all such descriptions directly can cost order $`m^{2h}`$ in the logarithm even for the name part alone.

## Name data

Work with a specialized term at a single core. Each forbidden name tuple is a pattern of at most $h$ literals from at most $`6km`$ slot-value pairs. Ignore impossibilities and handle a forbidden empty pattern by discarding the term. Write $`\kappa=m z^{1000}`$ as in [the parent tight-set proof](../bit-linear-exponent/tight.md). For each size $r$ select a maximal subfamily $`\mathcal A_r`$ of the original patterns with all link counts capped by $`\kappa^{r-j}`$ at $j$ prescribed literals, including $j=0$. The total number selected is at most

```math
\sum_{r=1}^h\kappa^r\le 2\kappa^h\le 2m^{h+1/(4d)}.
```

Indeed $`z^{4d(H_1+10)}\le m`$ and $`H_1=1100h+3(h-1)`$. Record just these selected patterns. Their tight subsets determine a family $`\mathcal G`$ of stronger prohibitions. Every original pattern contains one by maximality. Retain the inclusion-minimal members of $`\mathcal G`$. For each size, every $j$-literal link among the size-$`r`$ centers has at most $`O_h(\kappa^{r-j})`$ members, by the parent's restricted incidence count. Each proper tight center has a spread residual law from its **selected** extensions.

Use as the first exceptional set those parent indices avoiding the selected patterns while hitting some center, together with all indices whose partial agreement sum for $`\mathcal G`$ exceeds $`z^{1100h}`$. The sum at a print $Y$ is

```math
\sum_{e\in\mathcal G}\sum_{S\subseteq e}m^{-|e\setminus S|}\mathbf 1_{\{S\subseteq Y\}} .
```

This set depends only on the recorded data. Its relative size is $`o(1/M)`$ by [the parent's witnessed charge](../bit-linear-exponent/centers.md#simultaneous-charge). For clarity, a center that is itself selected cannot be hit by an avoider of the selected patterns. For any other center, hitting it while avoiding the selected patterns forces missing all the indicated residuals. Thus the same simultaneous charge applies without remembering the unselected patterns. The partial agreement estimate uses only the link caps, allowing the fixed factor depending on $h$. This also handles a tight empty center.

At an original avoider outside this exception, stripping all literals agreeing with $Y$ from the centers leaves nonempty patterns of the requisite total weight. Avoiding these remainders implies the **whole original** name condition. In particular a later completion preserves every omitted name restriction.

## Affine data

There are $`D=O(m\log m)`$ relevant background bit coordinates after substituting core constants. Keep the full name and truth cube at this step, even illegal names. The failure indicator of one predicate on at most $w$ binary affine forms is a multilinear polynomial in these bits over the binary field, of degree at most $w$. Expand the truth function of its arguments, substitute the forms and reduce powers of a bit to that bit. A basis drawn from the failure indicators has size at most

```math
\sum_{i=0}^w\binom Di=O_w(D^w).
```

Record those **original predicates**, including their specialized affine forms and truth functions. Simultaneous satisfaction is unchanged everywhere since all other failures are linear combinations. This preserves the accepting implication even on the larger domains of the rank partition. Each predicate takes $`O_w(D)`$ bits to specify.

Fix deterministic choices in [the parent partition](../bit-linear-exponent/rank.md) using only these recorded predicates and the public printer. Include as the second exceptional set all indices with any exceptional selector path, and all indices in surviving regions at depth $L$. No test of error membership, no pins and no choice of a core are used to define this set. The estimated relative size, averaged over retained catalog tuples, is

```math
o(1/M)+(1-2^{-w})^L+w^L\beta_*
\le 1/(16M)+o(1/M).
```

Here we use the actual small selector and bias estimates before rounding each charge up to $`1/(16M)`$ in the parent. On an early acceptance outside the first exception a certified error would have the full collection of [parent completions](../bit-linear-exponent/transfer.md#no-early-accepting-hit). These preserve all omitted tests and the pins. They contradict the global budget $`2^{-\gamma m-m^\epsilon}`$ already at this one core.

## One family covering all certificates

The union of the two exceptional sets therefore covers every listed error certified by this term. The implication only uses certificates at the errors being covered. In particular if certificates are assumed only at errors of the final sublist, the same argument applies at those indices.

Let $N$ count parent indices. The family of these unions has members of size at most $`N/(8M)`$ eventually, with its cardinality $F$ satisfying

```math
\log F=O_{a,w,d,h}\big(m^{h+1/(4d)}\log m+(m\log m)^{w+1}\big)=o(J/M).
```

Indeed a selected name pattern costs $`O_h(\log m)`$ bits. Every recorded tuple of name and affine data defines a single union. Core dependence has disappeared through specialization. This step explains why one need not count all error sets, all choices of the pins or all subcollections of errors supported by the same certificate.

Choose $J$ indices uniformly without replacement, possible since the parent count is larger eventually. For one fixed union let $X$ count the chosen indices it contains. Each specified subset of $i$ draws has probability at most $`(1/(8M))^i`$ of lying in the union, by multiplying the successive conditional fractions. Expanding $`2^X`$ as the number of subsets of hits gives

```math
\mathbb E 2^X\le (1+1/(8M))^J,\qquad
\Pr[X\ge J/(4M)]\le
\exp\left(-\frac{(2\ln 2-1)J}{8M}\right).
```

Union over the $F$ sets. With failure probability $`\exp(-\Omega(J/M))`$ or smaller, every union contains fewer than $`J/(4M)`$ indices. Now allow any core, any admissible marking and its choice of at most $M$ terms. At most $J/4$ indices can be marked in total. The witnesses and terms may be selected after the sample. This proves the claim.

## What is paid

The polynomial clock of the parent at fixed arity already pays every discarded tuple, all inner field trials and the enumeration of the $N$ candidate backgrounds. One may store all of them in polynomial space. To sample in a bounded bit clock, generate independent keys for all $N$ indices, each of length $`\lceil 3\log_2 N+J\rceil`$. If any tie occurs return a fixed size-$`J`$ sublist. Its probability is at most $`2^{-J}`$ by a union bound. Otherwise sort by key and take the first $J$ indices. Exhaustive pairwise comparisons, repeated tape scans, writing the keys and retrieving the chosen prints are polynomial in $N$ and the full print length. Thus the probabilistic assertion survives a worst-case polynomial clock.

With advice one can give the $J$ ordered indices in $`J\lceil\log_2 N\rceil`$ bits. Each product still requires all $`m+1+2m(2+3(\log_2 m+1)+8)`$ printed bits including the widened core with the supplied readout. The proof also gives a finite deterministic choice by checking every sublist against every recorded union. Neither advice nor this search implements the requested deterministic polynomial-time selection. In particular an obstruction for every list, even granting advice, cannot refute the requested degree under the parent premises.

[Sample.lean](Sample.lean) verifies the exponential moment estimate from the subset inclusion bounds. [sample.py](sample.py) checks those bounds and moments in 14,909 finite cases and the span of 16,384 descriptions of predicates on two affine forms of four bits.
