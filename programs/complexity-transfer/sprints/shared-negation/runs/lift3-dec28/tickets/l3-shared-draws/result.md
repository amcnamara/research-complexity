# Reused charts permit fresh interpolation

**PRIOR · compare · candidate, unreviewed.** For the [proposal at `9fbace4cc`](https://github.com/amcnamara/research-complexity/blob/9fbace4cc27b36a05b76b89b73d11edd3c6a6fad/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-084629-nested-transfer.md#probability-of-the-marked-volume) the conditional sampling estimate survives sharing both endpoints. At each height expose ordinary children of every available chart, then expose each interpolation between those children as **one** draw, including its joint charts. Generate the next smaller children only afterward. Freeze every prefix and rank alternative before the corresponding fresh draw. A choice made using earlier responses is covered by the simultaneous tests on that fixed menu. Ignore tests missing a required predecessor and charge each upstream loss once.

[The sampling proof](sampling.md#one-path-after-freezing-both-ends) gives conditional failure $`2^{-\Omega(R_j)}`$ at weight $`R_j=s^j`$ and $`n^{-D}`$ at leaves for arbitrarily large fixed $D$. At $`H=3`$ the three positive weights are $`s^3,s^2,s`$ for $`s=\Theta(n^{1/4})`$. In particular a scale-three interpolation sequence receives weight $`s^2`$, even if its endpoints serve many edges. The conditional moment gives $`\Pr[V\ge x]\le 2^{1-\lambda x}`$ for some fixed $`\lambda\gt0`$, with $V$ the original marked volume. This works at every fixed height with a polynomial number of potential draws.

There are [two limits](sampling.md#where-the-argument-stops). Arbitrary retention of endpoint rows **after inspection of the list** can force a rank failure on every draw. Counting the same upstream failure against an unbounded number of addresses destroys the asserted exponential tail in the charged volume. The pinned calculation can use fixed row orders and one charge per draw. This finding covers the short probability question only. The first outside premise is the deterministic implication from small marked volume to simultaneous correct transport under the aligned exclusions. No review of that implication, routing, flags or the full circuit is claimed.

## Conditional impact on the fixed comparison

If a threshold $`Q/u^{O_H(1)}`$ suffices for deterministic reliability, with $`Q=s^H`$, $`u=\lceil\log_2(n+2)\rceil`$, the preceding tail permits $`O_H(nu^{O_H(1)}/Q)`$ independent trials. Indeed the probability of at least half of $F$ trials exceeding threshold $x$ is at most $`2^F2^{(1-\lambda x)F/2}`$. A sufficiently large fixed multiplier makes this below $`2^{-2n}`$ for union over $`2^n`$ masks. Only the fixed constants are used at evaluation. With the other premises of [the proposed price](https://github.com/amcnamara/research-complexity/blob/9fbace4cc27b36a05b76b89b73d11edd3c6a6fad/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-084629-nested-transfer.md#fixing-and-total-size) this would give

```math
    n^\alpha 2^{2g+O_H(\sqrt{\log_2 n})},\qquad
             \alpha=3+\frac1{H+1}.
```

For $`H=3`$ and sublogarithmic growing width this is $`n^{13/4+o(1)}`$. At equal width the [single-level candidate](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/uniform.md#physical-count) gives $`n^{7/2}2^{g+O(\sqrt{\log_2 n})}`$. Thus the proposed three-level price would save a fixed power for $`g/\log_2 n\to c\lt1/4`$. The [independently checked prior producer](https://github.com/amcnamara/research-complexity/blob/a042a075381153cdc05a28ab2ddb6c6ea7add351/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-blocks/review.md) already gives the direct endpoint at all fixed degrees above $`7/2`$.

Use precisely [mask problem (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), $`M=16P`$, $`h=g`$, $`m=M+2g`$, $`16\le g\le\ell=\log_2 P`$ growing. Keep the full row rank of the augmented binary matrix with $`2M`$ ordinary columns and mark $t$, weight strictly above $`M/32`$ for every nonzero row combination and dependence, and rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ on every subset $J$. The only input is $T$. Require both signs of $`t\in\mathrm{span}(B_T)`$ at $`M\le |T|\lt M+g`$ and $`g\le |T|-\mathrm{rank}(B_T)\le7g`$. No weights, bases, flags or other advice.

Keep [the fixed graph and full transfer](https://github.com/amcnamara/research-complexity/blob/de4e7889fbdf99d6b49b713b3dc5fe64a57b38e4/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nested-ranks/transfer.md#the-fixed-problem-and-the-two-signs). On the labelled four-regular ordered split family at $`P=16v`$ every matching, tree, request, constant and address order is frozen, with the singleton charge on the first core vertex. The tuple columns $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$ sum to the target on each coherent row, hence every superset hits. The functional equal to one on the target and to the common table on edge entries kills every covered column, hence every subset misses. This is one full decision, including the residual.

For $`D=1+\lfloor P/g\rfloor`$ use positive raw-weight thresholds and the shared selector with one NOT of the gated right-child OR per depth. Its unique live leaf enables $`P-g\lfloor x/g\rfloor`$ identity positions in a fresh summand at raw weight $x$, with zero target there. Membership is unchanged and the new weight lies in $`[P,P+g)`$. Pay every physical binary AND, OR and unary NOT once including complements and shared producers. Inputs, constants, wires, fan-out and depth are free. The [two-grid transfer](https://github.com/amcnamara/research-complexity/blob/de4e7889fbdf99d6b49b713b3dc5fe64a57b38e4/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nested-ranks/transfer.md#selector-and-actual-supplier-charge) uses the dualized complementary guard, positive votes and $`O(D^2)`$ **whole** deterministic calls. With the proposed supplier at $`n=2M`$ the charges would be

```math
 \begin{aligned}
 s_{\rm supp}&\le P^\alpha 2^{2g+O_H(\sqrt\ell)}
       \le P^{\alpha+2+o(1)}=O(M^6)=o(P^6 g^2),\\[0pt]
 O(D^2(s_{\rm supp}+1)+D^3+P^2)&\le P^{\alpha+4+o(1)}\lt P^8 .
 \end{aligned}
```

At height three these maximal powers are $`21/4`$ and $`29/4`$. With arbitrary nullity, one direct call at $`n=2P`$ suffices, plus $`O(P^2)`$ for selector and thresholds. In either case $`\lceil\log_2D\rceil=\ell-\log_2g+O(1)`$ NOTs give the midpoint $`\ell-L/2+O(1)`$ for $`g=\Theta(\sqrt\ell)`$, the endpoint $`\ell-L+O(1)`$ for $`g=\Theta(\ell)`$, and an unbounded saving at any slower divergence, with $`L=\log_2\ell`$. For each fixed degree above three directly, or above five via the grids, choose fixed $H$ and then a fixed positive fraction of $`\ell`$ small enough that the total exponent stays strictly below that degree. This is conditional, on all sufficiently large orders. Retain [induced packing, Index lifting at fixed alphabet and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), with alphabet $`2^{32784}`$. The lower remains $`\ell-L-O_a(1)`$ at fixed degree $a$. The checked upper at eight already excludes the stronger lower midpoint and constant-loss endpoint. No new gate bound, lower improvement or separate subsequence claim follows from the sampling lemma.

## Prior comparison and checks

The [two-level conditioning argument](https://github.com/amcnamara/research-complexity/blob/de4e7889fbdf99d6b49b713b3dc5fe64a57b38e4/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nested-ranks/events.md#ordered-changes-at-either-scale) exposed all endpoints before fresh pair choices. The new issue is that an intermediate vertex can itself supply the parent of new endpoints. The descending order handles this without conditioning on future success. [Fulman and Goldstein, v4, equation (1)](https://arxiv.org/pdf/1211.0504#page=1) records the rank law for one fresh rectangle. It does not give a product law for overlapping steps. The short probe uses only direct rank and moment inequalities. Priority is open.

The semantic index query `interpolation conditional rank exposure shifted block prefix` led to the earlier rank lemma, with a stale local-shard warning. I checked the published pins and the primary rectangle statement. Local incoming and outgoing lookups for `1211.0504` and `10.1214/13-AOP889` had one mined reference, no citing links and no resolved S2AG record. The index reported CS v2 dated 2026-11-10, arXiv changes through 2026-12-25 and Crossref to arXiv dated 2026-07. This limited comparison cannot establish novelty.

[draws.py](draws.py) counts all $`128^3`$ three-row bridges using two independent coordinate blocks. The two neighboring ambient success tests have joint probability $`483/1024`$, versus $`99225/262144`$ under multiplication. Six retained-row choices give union risk $`1840/4096`$ versus $`736/4096`$ for one. The test also checks all $`512^2`$ pairs of combination images in the adaptive control and a conditional two-edge moment. [Exposure.lean](Exposure.lean) checks the single conditional factor and its composition with a bounded continuation, both cut margins, joint ambient slack and the zero-count inequality. The first three reported declarations use `propext`, `Classical.choice` and `Quot.sound`. The last two use `propext` and `Quot.sound`. The chart geometry, order of exposures and application to the full finite tree are written arguments. Replay from the root with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-draws
python3 -B "$d/draws.py"
node graph/github_math.cjs "$d"/*.md
(
    export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
    cd lean
    "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/Exposure.lean"
)
```
