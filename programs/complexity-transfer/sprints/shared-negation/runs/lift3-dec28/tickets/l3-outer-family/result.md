# A simultaneous obstruction for the outer family

**GUARD · reuse · candidate.** The clean outer event needs $`\Theta(n/s)`$ trials in the worst case at $`s=\Theta(\sqrt n)`$. One legal matrix and mark defeat every family of $`o(n/s)`$ linear projections, however correlated or chosen after inspecting the entire instance. There is a required mask of each sign on which **every trial fails at the same cut**. The shorter onto test suffices. The failure persists through the final $s$ cuts and allows different orders, even ones chosen after reading the mask.

Use [precisely (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`, $`P=16v`$, $`M=16P`$, $`n=2M`$, $`h=g`$, $`16\le g\le\ell=\log_2P`$ diverging. The two compared scans are [common laws](../l3-common-laws/blocks.md) at `0c3d11cfeba262dadb159f21d327160a1b84e977` and [joint operands](../l3-joint-operands/uniform.md) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe`. No validity, rank, order, choice of projection or other advice is supplied to a positive circuit.

## Why one family loses simultaneously

[The matrix construction and inequalities (3)–(6)](obstruction.md) install bases for every hyperplane in a linear-size summand. An early row space, extended if deficient, costs only $`O(s+g)`$ linear constraints on a normal supported there. The combined constraints leave a nonzero normal. Enable a basis of its kernel. This single choice loses a row in each shorter projection and is independent of the permissions in a separate embedded middle problem. The latter can be prescribed arbitrarily in advance at order $`P_0=16\lfloor v/256\rfloor`$ and width $`g-9`$. For large orders the entire smaller promise survives on each of $`2^{\Omega(n)}`$ disjoint restrictions. The same construction also gives matched-rank controls of both signs on every outer layer.

[The thresholds (11)–(16)](thresholds.md) separate three worst-case requirements at the square-root surplus. In the last two rows use the prescribed physical order.

| Requirement | Necessary and sufficient order of trials |
|---|---|
| Both tests of (2) at every cut in a strict majority | $`n/s`$ |
| Tolerate loss below $k$ in both tests, $`1\le k\le\sqrt n`$ | $`1+n/(k(s+k))`$ |
| True-rank unit-name coverage at all cuts in a majority of versions in a majority of trials, inverse bandwidth at most $`8s`$, $`p\ge s`$ versions, lists as in (14) | $`n/(s b)`$ with single-list width $`b=\Theta(\sqrt{\log n})`$, or $`b=\Theta((\log n)^{3/2})`$ pooling all lists |

The [stronger witness tests (9) and (10)](names.md) also cover eligible incorrect ranks. With $`F\le n^{1/2-\epsilon}`$ trials and $`p=n^{1/2+o(1)}`$ versions, an entire embedded instance lacks $`\Omega(n/(Fp))`$ unit witnesses in **each** fixed version, even pooling all auxiliary lists. With bounded inverse bandwidth a second construction defeats arbitrarily many versions and adaptive choice of the mixing and list below the third threshold.

**First missing implication.** The third threshold is achievable even with every common projection killing the mark. Then a negative has a genuine projected match at zero. Coverage alone cannot certify membership. Conversely a failed rank event on its own implies no wrong circuit bit. A control family in the first construction even has a literal giving the right answer on both of its generated closures.

## Cost and decision

[Advice and physical pricing (17)–(20)](price.md) charge a choice among $A$ banks of $F$ trials by $`AF=\Omega(n/s)`$ for the clean certificate. For the joint candidate, retaining the factor $`\log_2 n`$ in the inner error exponent saves $`\Theta(\log n)`$ in the sufficient number of trials over the displayed choice. This gives $`Fp=O(n)`$ while keeping all its inner hypotheses. The separate gain in the weaker coverage count does not justify a circuit substitution.

[The transfer (21)–(23)](transfer.md) keeps the exact labelled Lift2 host, singleton, both full closures, physical gates and the three lower premises. Conditional on the joint construction, the whole positive supplier costs at most $`S=P^{7/2}2^{g+O(\sqrt\ell)}`$ at the middle promise. The grid costs $`O(D^2(S+1)+D^3+P^2)\le P^{13/2+o(1)}`$ with $`D=1+\lfloor P/g\rfloor`$. Direct placement needs the arbitrary-nullity extension. The actual NOT-input word is the binary raw-weight quotient by $g$. At any fixed degree above $`11/2`$ via the grid, or above $`7/2`$ directly, the respective bounds permit the endpoint $`\ell-\log_2\ell+O(1)`$ by a sufficiently small fixed logarithmic multiplier. At the literal eighth power the midpoint and all slower diverging savings also fit. The [reviewed coded implementation](../l3-review-sharing/review.md) already achieves this endpoint above $`15/4`$. There is no new unrestricted NOT bound at any degree or on a subsequence here.

The result excludes a power saving by reducing the number of outer trials in either specified proof class for a universal supplier. A useful next test is whether a full bank can share ordinary updates **between** different outer trials, or certify actual membership with the small common kernels allowed by (15) at the smaller trial count. It must cover both signs, charge every additional observation and meet the true routing fault budget. A replacement that just raises the allowed rank loss has the explicit projected-zero counterexample.

[Reproduction and previous results](checks.md) distinguish the hand arguments, finite controls, 16 local Lean lemmas, pinned conversion checks and prior comparisons. The shared-hyperplane argument has close predecessors. Priority and independent verification of these deductions are open.
