# Consequences for converting the two outputs

Keep $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and the [fixed comparison and revised targets](https://github.com/amcnamara/research-complexity/blob/483da1b1141c73d59476211223d7516fd7637ba3/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#remaining-work-in-lift3-dec28). A raw residual circuit $G$ need only be correct on $`U\cap Z`$ and $`V\cap Z`$. Then $`F_-\lor(F_+\land G)`$ is correct on all of $U,V$. On a positive, the upper answer passes and a failed lower answer places the input in $Z$. On a negative, the lower answer fails and a passing upper answer likewise places the input in $Z$.

The [reviewed pair](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) costs $`O(P^{7/2})`$ physical gates with $`k_0=\ell-L+O(1)`$ NOTs. For the [reviewed merge](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md), put $`h=\max(k,k_0)`$ and $`d=\lceil\log_2(h+1)\rceil`$. Under its hypotheses, including $`k\le\lceil\ell\rceil`$ for the raw $G$ of size $`s\le P^8`$, the combined computation costs at most

```math
 h+3\ \text{NOTs},\qquad
 (2d+3)(s-k)+O(P^{7/2})\ \text{total gates}.
```

The price includes obtaining the rank and both answers and the two final gates. In particular $`s=o(P^8/L)`$ suffices for the literal cap. This is an upper reduction conditional on having the residual circuit. It does not require an upper argument to use this reduction.

## A restriction on every qualifying residual circuit

Take any fixed $`a\ge1`$ and physical size at most $`P^a`$. Use a configuration per Hamming weight on the required residual inputs. Under each configuration the actual decision is a positive computation on raw ports, with the [permitted checks and observations](residual.md#additional-conjuncts). The union of all gates is priced, even if configurations use different branches or the same intermediate gates. Suppose that whenever two central weights use one configuration the [total-read premise](splice.md#claim-and-parameters) holds for that computation on the corresponding placement at the lower weight. In particular this follows from qualifying proofs on the contained minimal true sets with total at most $Rn$ uses of the designated ordinary parity rows. Proofs need not be fixed across weights, placements or words.

With at least $`P^{-b}`$ coverage for fixed $`b\ge0`$ and $`1\le R\le(\log_2 n)/128`$, each configuration covers central weights of diameter $`O_{a,b}(R^2)`$. This is a bound on a pair of weights even if no correctness is requested between them. There are $8v+1$ central weights. Thus the number of configurations required is $`\Omega_{a,b}(P/R^2)`$. If $k$ actual NOT outputs determine the configurations, their number is at most $`2^k`$, giving

```math
 k\ge\ell-2\log_2 R-O_{a,b}(1).
 \qquad (1)
```

This applies to the residual itself. It also applies to a full separator in this class because it must satisfy the residual promises. Reusing a physical gate at many proof occurrences involves no extra charge to the gate budget.

For a direct construction using $J$ consecutive intervals, one [threshold and flag implementation](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/receivers.md#selector-consequence) costs at most $P(P+1)+6Q+k$ extra gates, including $`k=\lceil\log_2 J\rceil`$ NOTs where $`Q=2^k`$. Add the physical size of the union of the interval circuits. A positive common decision across those windows still has to pass the lower test if its proofs meet the total bound.

### What if the selector of the pair is already present?

All regional output bits can be given to the continuation, as can their conjunctions and vertex ORs. They have identical values throughout [the experiment](residual.md#what-the-regional-tests-see). Their physical producers still count when used. The internal gates of their implementations can vary. Any other raw or internal positive signal consumed by the continuation must be expanded to its evidence for the read hypothesis or separately justified. A count of formal permission names alone leaves the [earlier one-signal escape](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/signals.md#paying-for-other-information) intact.

There is a further allowance when the pair's rank selector and a raw $k$-NOT selector are computed independently from the mask. Suppose the raw selector's full NOT output word is fixed by Hamming weight on the required residual inputs. Give the continuation **both** configurations. They have at most

```math
 2^k+1+\lfloor P/\lfloor c\ell\rfloor\rfloor
 \qquad (2)
```

common intervals on central weights, for the fixed positive constant $c$ of the pair. Indeed take one coherent placed mask and grow its exterior padding one port at a time through the whole central range. This chain stays in $`U\cap Z`$. In topological order the word of raw NOT outputs is lexicographically nonincreasing on it. At the first differing output all earlier NOTs have the same values, so this gate's input can only have risen. The word therefore changes at most $`2^k-1`$ times. The pair's independent rank changes at most $`\lfloor P/\lfloor c\ell\rfloor\rfloor`$ times. Sum the changes. Weight determinism on the residual extends these intervals from the chain to the test masks.

Apply the diameter bound on their common intervals. If $`R^2=o(\ell)`$, the additive term $`O(P/\ell)`$ in (2) is negligible against the required $`\Omega(P/R^2)`$, so (1) still follows for the raw selector. Access to these two reports does not suffice to lower its required scale in this regime. This counts configurations even if they can be delivered jointly. It asserts no free implementation of the selectors. The reviewed merge applies in its own raw-input model. An adaptive second computation taking the first rank as input need not have the independent change count (2). When **all** physical NOT outputs are determined by weight, the earlier single-word bound applies directly to their total number.

## Tests against the moving targets

With $a=8$ these implications hold on every sufficiently large order where the hypotheses hold, including along subsequences.

| Proposed scale | Necessary consequence in this class |
|---|---|
| Bounded average reads | $`k\ge\ell-O(1)`$, excluding any unbounded saving at fixed exponent. |
| $`R=O(\ell^\theta)`$ for fixed $`0\le\theta\lt1/4`$ | $`k\ge\ell-2\theta L-O(1)`$, strictly beyond the halfway lower target in its leading coefficient. |
| $`k\le\ell-L/2+O(1)`$ | Some common configuration spans $`\Omega(\sqrt{\ell})`$ weights in diameter. A suitable placement forces average reads $`\Omega(\ell^{1/4})`$. |
| $`k\le\ell-L+O(1)`$ | The corresponding diameter is $`\Omega(\ell)`$ and the forced average is $`\Omega(\sqrt{\ell})`$. |
| $`k\le\ell-s(P)`$ with $`s(P)\to\infty`$ | For a single weight selector the required average reaches $`\Omega(\min(2^{s(P)/2},\ell))`$. |

The two target rows about growing diameters also hold with the extra independent rank of (2), since its interval count is $`O(P/\ell)`$. For larger nominal savings (2) by itself gives only a diameter of order at least $`\min(2^{s(P)},\ell)`$. The read lower scales mean that on a suitable common test all but an inverse-polynomial fraction of the coherent inputs need that much on **every** proof, for any fixed positive coverage exponent with the constant adjusted. The placement is selected at the corresponding read parameter. See [the quantitative count](splice.md#growing-gaps-at-one-fixed-exponent).

## First missing implication

The bound does not force a short proof of a positive gate calculation. A long proof can be generated by a small physical circuit. [The explicit tree filter](control.md#a-paid-filter-specialized-to-the-placement) shows why requiring a price for every unfolded visit would be unsound, and why preserving the tested answers is significant when removing redundant gates. The bound also does not force an arbitrary NOT transcript to depend on Hamming weight. For example the [reviewed full separator](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) uses an affine rank selector and costs $`O(P^6)`$ gates with at most $`\lceil\ell\rceil-17`$ NOTs. It is a valid residual circuit, including in the subcap regime of the reviewed merge. It does not provide an unbounded saving.

Consequently we exclude the bounded-total common positive residual strategy at **every fixed exponent**, already for widths growing slower than the midpoint. There is no unrestricted improvement to the [Lift2 lower bound](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), which retains the induced packing, fixed-alphabet Index lifting and rational Tseitin degree hypotheses, and no new unrestricted upper bound.
