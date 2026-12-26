# Pricing a conditional representation

Fix the family, gate basis and source exponent before varying length. For each fixed $A$, assume ordinary circuit size at most $n^A$ eventually. Seek a bound $n^{B(A)}$ at budget $U(n)$ for the same family and lengths. Keep all extra structural assumptions visible.

## Unequal intervals

The [common interval argument](../../metrics/2026-12-25-circuits/central-bands.md) admits a useful accounting test. Partition the positive weights into $K$ consecutive nonempty intervals, chosen separately at each length. Assume the increasing target vanishes at zero. On interval $i$ assume a positive circuit of size $s_i$ agrees with the target, with no condition elsewhere. All intervals use the original input variables.

The cost is at most $\sum_i s_i+n^{O(1)}$ with at most $\lceil\log_2 K\rceil$ NOTs. Indeed, positive thresholds mark the left boundaries. Joint inversion of the $K-1$ internal thresholds by Fischer's bound supplies the upper cutoffs, with the last cutoff constant. Mask each answer by its two boundaries and take the union. Only one answer is exposed on any positive weight. At zero all lower masks vanish. The threshold and selector costs are polynomial since $K\le n$. A constant target needs no gates under the free constant convention.

Consequently a fixed charge $q$ for this selector is justified by $K\le2^q$ and polynomial total size. The ceiling in this test applies to this construction alone. It imposes no necessity on other designs. For example, $t$ exceptional singleton weights and $r$ ordinary intervals cost $t+r$ slots. Counting only the longest ordinary interval can hide enough exceptions to erase every saving.

## Scope checks

* Record the lengths on which a budget is guaranteed. An upper bound holding only where the lower bound is unknown leaves the comparison open.
* If an argument uses hypothetical small circuits on padded lengths, explain why the same hypothesis supplies them. Distinguish restrictions, ignored inputs and genuinely different targets.
* A positive circuit for each separate layer gives no positive rule for selecting among them. Charge all selectors, threshold inversions and auxiliary outputs. Allow sharing but identify the common gates.
* Keep the work on size implications for representations under an explicit source hypothesis. Exclude search procedures, cryptographic applications and claims about uniform construction without a separate proof.
