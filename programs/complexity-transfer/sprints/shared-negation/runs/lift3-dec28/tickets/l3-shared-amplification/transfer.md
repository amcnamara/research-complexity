# One fixed receiver and the two prices

**WINDOW · circuit · candidate.** Apply the [shared scan at (5)](change.md) to the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison). Fix the Lift2 ordered split graph, labels, trees, requests, matching, constants and first-core singleton charge before the circuit at every sufficiently large order $v$. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`16\le g\le\ell`$ integral and $`D=1+\lfloor P/g\rfloor`$. Both full closures require zero error. Circuits are deterministic and nonuniform. Count binary AND, OR and unary NOT once per physical gate including input complements, with free inputs, constants, fan-out, wires and depth.

## The exact central problem and its prescribed price

Take [equations (1) and (2)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $`M=16P`$, $`h=g`$ and $`m=M+2g`$. Fix the binary matrix $`[B\mid t]`$ of height $m$ with $`2M`$ ordinary columns, full row rank, every nonzero row combination and dependence of weight greater than $`M/32`$, and every subset $J$ of rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. Decide $`t\in\mathrm{span}(B_T)`$ on the mask alone for
```math
                 M\le |T|\lt M+g,\qquad
                 g\le |T|-\mathrm{rank}(B_T)\le7g .
```
Use $`n=2M`$ and interval start $M$ in (5). Both signs follow on every such mask with a single exact positive supplier. No assumption about nullity or global rank is needed by that supplier. All the stated conditions can remain in force. Use $S$ here for the full physical supplier size, since $s$ previously denoted the amount of surplus. Then
```math
              S\le P^{15/4}2^{2g+o(\ell)}
                  \le P^{23/4+o(1)}=o(P^6 g^2).
```

Invoke the [pinned full conversion](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/transfer.md) with this deterministic supplier in each valid call. The [earlier verification](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md) covers the earlier constructions on that pin. This use substitutes only the exact both-sign promise, so a trial has no new error from its supplier. More explicitly, append the same identity padding as below, giving weight $y$ in $`[P,P+g)`$ and rank $r$. The two dimensions are $`y-r`$ and $`R+P-r`$ for raw matrix rank $R$. At grid index $`q=0,g,\ldots,\lfloor P/g\rfloor g`$, write $`T_q=R+q+2g`$. A feasible input has a winning guess $`g\lfloor\max(0,P-r)/g\rfloor`$ with complementary dimension at most $`T_q-g`$. The entire tested suffix has certified negative majorities and its guard passes. The target test retains feasibility under the stated trial guarantees. On infeasibility, if the complementary dimension reaches $`T_q+g`$ the suffix contains a certified hit and blocks the guess. Otherwise the expected surviving kernel bound forces a required rejection by the target majority, including in the guard gap. The reduction adds $g$ nullity and regularizes each required test into the displayed central promise with the stated per-input error. Each majority uses the least odd number at least $`16P/g`$ independent draws. The error bound $`2^{-4P}`$ per required majority allows a union over all raw words and indices. The complementary circuits including their suffix ORs are dualized on the entire computation, exchanging constants too.

Thus the [actual price (2)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) gives
```math
 \begin{aligned}
 \text{NOTs}&\le\lceil\log_2 D\rceil=\ell-\log_2 g+O(1),\\[0pt]
 \text{gates}&=O\big(D^2(S+1)+D^3+P^2\big)\\[0pt]
  &\le P^{23/4}2^{2g+o(\ell)}/g^2+O(P^3)
    \le P^{31/4+o(1)}=o(P^8).
 \end{aligned}
```
This pays the exact supplier's own fixing as well as the outer grid amplification. The bound holds even at $`g=\lfloor\ell\rfloor`$. Using the simpler [one-query-per-label construction](price.md) instead gives the same conclusion at every fixed fraction $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\lt3/4`$.

## Direct identity padding for a lower fixed degree

The better degree comes from dispensing with the grids on the full host. Use the [raw port columns](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector)
```math
                 A_{i,z}=c_i e_*+\sum_{e\ni i}e_{e,z_e},
                 \qquad \tau=e_* .
```
In a coherent row the two copies of every edge-coordinate cancel and the singleton sums to one, so every superset spans $\tau$. For any covering table word use its two entries per edge as functional values there, with value one on the star. Every enabled column evaluates to zero by the vertex parity and the target evaluates to one. Every subset fails. Thus span membership makes the required one decision on both full closures, including the whole disagreement.

On raw weight $x$ enable the first $`P-g\lfloor x/g\rfloor`$ identity columns beside the input to $`\mathrm{diag}(A,I_P)`$, with target $`(\tau,0)`$. All identity coefficients in a solution are forced to zero. The weight is $`P+(x\bmod g)`$ in the required interval. Apply (5) with $`n=2P`$ and start $P$ directly. Arbitrary nullity is essential to this step. The padding does not supply signs or a rank to the positive circuit.

Compute all weight thresholds by $`O(P^2)`$ positive gates. The integer $`\lfloor x/g\rfloor`$ has $D$ possibilities. Use a balanced binary decision tree padded to a power of two. At each depth, AND the midpoint threshold at each node with its parent activation and OR the results. Exactly one node is active. Negate this shared comparison bit once and route the two outcomes with the parent flags to the next depth. The leaves specify the identity permissions via shared prefix ORs. The tree and decoding use $`O(D+P)`$ gates including at most $`\lceil\log_2 D\rceil`$ NOTs. Hence the single output costs at most
```math
           P^{15/4}2^{2g+o(\ell)}+O(P^2)
                  \quad\text{gates},\qquad
           \lceil\log_2 D\rceil\quad\text{NOTs}.
```

At $`g=\lfloor\sqrt\ell\rfloor`$ this pays $`P^{15/4+o(1)}`$ and reaches $`\ell-L/2+O(1)`$. Any slower divergent $g$ saves $`\log_2 g-O(1)`$ at the same power. At $`g=\lfloor\ell\rfloor`$ the power is at most $`23/4+o(1)`$. For **every fixed degree** $`a\gt15/4`$ take $`g=\lfloor c\ell\rfloor`$ for fixed $`0\lt c\le1`$ with $`2c\lt a-15/4`$. This attains $`\ell-L+O_a(1)`$ NOTs with size $`o(P^a)`$. For example $`c=1/32`$ fits $`a=31/8\lt4`$. Even (4) suffices at that same choice. All statements hold on every sufficiently large order. There is no further promise restriction or subsequence loss.

The upper construction uses no lower input. Under the original [induced packing, Index lifting at the fixed alphabet and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), retaining $`2^{32784}`$ for that alphabet, $`2^k\ge c_0v/(a\ell+2)`$ for some $`c_0\gt0`$ at any fixed polynomial cap. Thus the candidate gives $`K_a(P)=\ell-L+O_a(1)`$ at every fixed $`a\gt15/4`$. The unrestricted lower midpoint and constant-loss lower proposal at eight are already excluded by the earlier reviewed upper endpoint. The change here concerns physical size and shared implementation. No class separation follows.
