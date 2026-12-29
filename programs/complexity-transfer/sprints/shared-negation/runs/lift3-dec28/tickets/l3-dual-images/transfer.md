# One output on both closures

**PRIOR · compare · candidate.** Fix the [Lift2 order, matching and singleton charge](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. All constants, split link trees, request order, labels, fillers and tie choices of the four-regular ordered split graph are fixed at each sufficiently large $v$ before any budget or wiring. Set $`P=16v`$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Use deterministic nonuniform circuits with free constants, inputs, wires, fan-out and depth. Count every physical binary AND, binary OR and unary NOT once including complements and shared producers. Write $`K_a(P)`$ for the least NOT count under size at most $P^a$.

For every integer $`16\le g\le\ell`$ put $`D=1+\lfloor P/g\rfloor`$. The following two upper bounds both use at most $`k=\lceil\log_2 D\rceil`$ NOTs and have zero error on the full promise.

| Construction | Total physical gates including NOTs |
|---|---|
| Apply [the proposed reduction](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with standalone suppliers | $`P^6 2^{g+O(\sqrt\ell)}/g^2+O(P^3)`$ |
| Apply [the arbitrary-nullity result](fast.md) directly | $`P^4 2^{g+O(\sqrt\ell)}+O(P^2)`$ |

Both are strictly below the literal $P^8$ eventually, uniformly in this range. The direct result is independent of the proposed reduction.

## The common decision and the selector

Use [the port matrix](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector) $A$ with a column $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$ for tuple $z$ at vertex $i$, and mark $`\tau=e_*`$. Its height is $`1+4v`$. Only the first core vertex has $`c_i=1`$. In every coherent binary edge-address row the selected columns sum to the mark since the edge terms occur twice. Every superset $U$ therefore accepts. On a common two-entry table word use the functional taking one at the mark and the table value at each edge-address coordinate. Each enabled tuple satisfies the local parity test, so its column is killed. Every subset $V$ therefore rejects. A single span answer works on both full closures. No promises about weights of minimal or maximal representatives are used.

Write $x$ for the input weight. The positive threshold recurrence for all initial segments costs at most $`P(P+1)`$ gates. Binary search in a tree padded to $`2^k`$ possible values for $`j=\lfloor x/g\rfloor`$. At each depth form each right child as the AND of its parent and the threshold for reaching the right half, using false past the last possible value. Negate the OR of the right children **once**. AND that result with each live parent wire for the corresponding left child. Exactly one flag survives at each depth, by induction. At most $`4(2^k-1)+k`$ gates suffice. From the live leaf produce permissions on the first

```math
                         p=P-gj
```

padding columns by prefix ORs of leaf flags, with $`O(D)`$ gates and free repeated wires. No other use of a negative input signal is needed. The new mask $S$ has $`y=x+p\in[P,P+g)`$ ones among $`2P`$ columns even at multiples of $g$ and at $`x=0,P`$.

## Direct transfer

Append $P$ zero columns to $A$ and use exactly these permissions. This preserves target membership for every raw word. The [arbitrary-nullity induction](images.md) applies with $`n=2P`$ and interval start $P$. It includes dependence and saturation tests even when most permissions are for zero columns. Its [faster implementation](fast.md) gives the direct price above. Even the basic bound $`P^4 2^{2g+O(\sqrt\ell)}`$ from the first implementation gives the matching NOT endpoint for every fixed degree above four after reducing the constant in $g$.

This circuit can be restricted to the region of disagreement of the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md), so it supplies a residual circuit in particular. The same output works everywhere by the two column arguments. The direct price charges no previous pair and needs no extra NOTs to combine decisions.

## The assigned supplier at the specified matrix class

Use [equation (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Set $`M=16P`$, $`h=g`$, $`m=M+2g`$. The fixed augmented binary matrix $`[B\mid t]`$ has $`2M`$ ordinary columns and full row rank. Both nonzero row combinations and nonzero column dependences have weight above $`M/32`$. Every column subset $J$ has rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. At

```math
       M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le 7g
```

the annihilator dimension lies between $`2g+1`$ and $`9g`$. In particular it lies in the requested looser range starting at $`g+1`$. Use [equation (2) of the image proof](images.md) on the complement interval $`[M-g+1,M+1)`$. A fixed matrix with kernel the augmented row space has height $`2M+1-m`$. After swapping AND with OR and interchanging constants throughout, its sole input is $T$ in ordinary polarity and its sole output is $`[t\in\mathrm{span}(B_T)]`$. This works on both signs, with no flag, weight, basis, rank or other advice. We have

```math
          s\le M^4 2^{g+O(\sqrt\ell)}
            \le P^{5+o(1)}=O(M^6),\qquad s=o(P^6g^2).
```

The derivation does not assume that the dual matrix satisfies the three extra global conditions. The [opposite extensions](adverse.md) show that the class includes large future projected rank even on the chosen masks.

## Checking the ordinary transfer

Here we use the precise [two sets of tests](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#one-right-side-instead-of-a-list) and [conversion to the middle interval](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#put-every-test-in-the-same-middle-interval) before substituting the price. For this calculation pad with identity columns in a fresh block, so $`A_*=\mathrm{diag}(A,I_P)`$ and the new target is $`(\tau,0)`$. These columns are forced to have zero coefficient. Put $`R=\mathrm{rank}(A)`$ and $`r=\mathrm{rank}((A_*)_S)`$. The nullity on $S$ is $`d=y-r`$. The space of row words supported on its complement has dimension $`d'=R+P-r`$, by restriction to $S$. Both dimensions are for analysis only.

Use guesses $`q=0,g,2g,\ldots\le P`$ with threshold $`T_q=R+q+2g`$. On the complement of $S$ use a matrix whose kernel is the row space of $`A_*`$. Append $j$ fair binary rows and ask for the nonzero right side $`e_1`$ on just these rows, zero above them. Use the grid from $`R+2g`$ through $`2P`$ in steps of $g$. Take a majority at each index and a suffix OR over $`j\ge T_q`$, then dualize the entire computation to get a positive guard on $S$.

* At $`d'\le T_q-g`$ every such index has probability at most $`2^{-g}`$ of any hit by union over the vectors of the restricted row space. Noninjectivity there has at most the same probability. Empty suffixes pass the guard. Otherwise the required majorities are zero and so the guard should pass.
* At $`d'\ge T_q+g`$ the largest grid point $`j\le d'-g`$ is in the suffix, with $`g\le d'-j\lt2g`$. The new rows are onto on the restricted space except with probability at most $`2^{-g}`$, by union over nonzero forms. This bit should hit, with nullity below $`2g`$, and the guard should fail. Only one such index needs to work.

On $S$ append $`l=\max(0,q-g)`$ fair rows to $`A_*`$ with right side zero under the target. At the guess $`q=g\lfloor\max(0,P-r)/g\rfloor`$ we have $`d'\le T_q-g`$ and $`q\le d\lt q+2g`$. For a hit we can correct a solution by a homogeneous vector to clear these rows when they are onto on the $d$-space. This fails with probability at most $`2^{-g}`$ for positive $l$, and never for zero. The remaining nullity is below $`3g`$. On a miss the target remains impossible for any appended rows. At every guess with $`d'\lt T_q+g`$, even inside the uncertain zone of the guard, $`d\lt q+4g`$ and $`d-l\lt5g`$. The expected kernel size $`1+(2^d-1)2^{-l}`$ bounds the probability of nullity above $`6g`$ by $`2^{1-g}`$. Thus the positive has a passing guess and every negative guess either fails its guard or requires an actual negative answer.

### Conversion price and both errors

Each preceding call uses $`2P`$ ordinary columns, interval start $`a_0=P`$ or $`P-g+1`$, and needs correctness at nullity through $`6g`$. Add $g$ enabled zero-bottom columns and $`K=M-a_0-g`$ enabled units in a fresh top block. Assign independent uniform top parts to all old columns, zero-bottom columns and mark. The units absorb the top block. Weight shifts to the required interval and nullity increases by $g$. Project uniformly to $m$ rows, then append $`F=2M-2P-g-K`$ uniform disabled columns. On a fixed required input the enabled span with mark has dimension at most $`M+g`$, so this projection loses injectivity with probability at most $`2^{-g}`$.

The units themselves survive except with probability at most $`2^{K-m}`$. Conditional on their survival and the projection, take them to the first $K$ coordinates. The other top columns are independent fair vectors there. The probability of a short dependence is at most $`2^{M/3-K}`$ by counting supports. For short row combinations the units fix the first $K$ coefficients and the $F$ filler bits are independent fair bits for any fixed nonzero functional, giving probability at most $`2^{M/3+m-K-F}`$. Here $`m-K-F=-M+2P+3g`$. For each subset, quotient by its selected units and apply the fair rectangle bound on the remaining top coordinates. Rank is at least $`\min(K,|J|)-\lceil3\sqrt M\rceil`$ simultaneously except with probability at most $`4\cdot 2^{2M+1-9M}`$. Since $`m-K=a_0+3g`$, this suffices. Draws violating the required global conditions can be replaced by constants decided before wiring, with total conversion error at most $`3\cdot2^{-g}`$ eventually on each required input. No simultaneous injectivity assumption over masks is used.

For each index use the least odd $N$ at least $`16P/g`$ independent draws. Including conversion, each required bit before majority errs with probability at most $`8\cdot2^{-g}`$. The standalone supplier has zero error within its promise. Thus the error of a required majority is at most

```math
        2^N(8\cdot 2^{-g})^{N/2}\le 2^{-Ng/4}\le2^{-4P}.
```

Union over $`2^P`$ original words and $`O(D)`$ required indices fixes all choices. The output ORs the AND of each dualized guard with the corresponding target majority. Swapping the entire complementary circuit handles its fixed padding, constants and majorities, with no additional NOTs. Sharing each index among its suffixes, we pay for $`O(D^2)`$ calls, $`O(D^3)`$ gates in positive majority tables, $`O(D)`$ output and suffix gates and the selector. Hence the actual charge is

```math
 O(D^2(s+1)+D^3+P^2)
 \le P^6 2^{g+O(\sqrt\ell)}/g^2+O(P^3)
 =o(P^8).
```

This accounting uses a full standalone supplier for every call. It does not depend on [sharing the outer repetitions](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-amplification-after-composition).

## Scale and lower comparison

For all growing $`16\le g\le\ell`$ the saving is at least $`\log_2 g-O(1)`$ on **every** sufficiently large order. This includes arbitrarily slow divergence. Width $`\Theta(\sqrt\ell)`$ gives $`\ell-L/2+O(1)`$ NOTs, with prices bounded by $`P^{6+o(1)}`$ and $`P^{4+o(1)}`$ respectively. Width $`\lfloor\ell\rfloor`$ gives $`\ell-L+O(1)`$, with prices at most $`P^{7+o(1)}`$ and $`P^{5+o(1)}`$. More generally at fixed $`a\gt6`$ for the first construction, or $`a\gt4`$ for the direct one, take $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ and $`c\lt a-6`$ or $`c\lt a-4`$ respectively. At the literal fifth power the direct construction even permits $`g=\lfloor\ell-\ell^{2/3}\rfloor`$ eventually, since $`-\ell^{2/3}+O(\sqrt\ell)`$ tends to minus infinity. The same choice works at seven for the ordinary placement. The degree stays fixed as the saving grows. No subsequence, restriction to a few layers of the original word, or hypothesis on NOT producers is needed.

Retain [the three lower inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) unchanged. They are induced packing, fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree. The resulting reviewed inequality $`\log_2(2C_k+1)\ge c_0(\log_2 v+v/2^k)`$ for minimum physical size $`C_k`$ gives $`2^k=\Omega_a(P/\ell)`$ at each fixed polynomial cap. With the direct candidate this yields

```math
               K_a(P)=\ell-L+O_a(1)\qquad (a\gt4).
```

The upper side uses the supplied family alone. It would exclude the proposed unrestricted lower midpoint and constant-gap lower endpoint at eight. The [shallow prefix lower bound](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#what-the-last-checks-change) retains its description hypothesis. We establish no upper endpoint here at $`a\le4`$, no unbounded improvement below the conditional lower bound even on a subsequence, and no class separation.

## Consequence at every budget

Separately from the specified $`16\le g\le\ell`$ application, [the all-budget report](https://github.com/amcnamara/research-complexity/blob/2cd77b35735d073d26a4baed67292c2fa33af270/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-060129-all-budgets.md#choosing-dimensions) already obtains a uniform order estimate from a logarithmic test by increasing the auxiliary size. Here is a direct quantitative version that keeps $`2P`$ columns throughout. Let $k$ now be any allowed NOT budget. Set $`w=1+\lfloor P/2^k\rfloor`$. Then

```math
 \log_2(2C_k+1)
 \ \le\ 4\ell+w+O\big(\sqrt\ell+\log_2(1+w)\big).
```

Indeed in **the direct proof only**, allow interval width $w$ through $`P+1`$. The projection estimates and $b$ are unchanged. The label length becomes $`q=w+O(\sqrt\ell+\log_2(1+w))`$. The bound $`q\le2q_0`$ used for the routing error still holds, and the space of differences is still covered by the same union bound over prefixes, ranks and map pairs. The estimate counts actual ranks up to $`2P`$, independent of the number of names, branches or labels. All polynomial dependence on $w$ must now be kept. For $`n=2P`$ there are $`O(n(w+d+2)^2)`$ slots, each with $`O(n)`$ names. Each addition or branch route costs $`O(n(q+1)2^q)`$ per name and map choice, and one shared correction uses $`O(n)`$ additions. The other loops over lists, maps, votes and choices cost a factor polynomial in $`u+w`$ times $`2^d`$. This gives a deterministic bound $`n^4(u+w)^{O(1)}2^{q+d}`$ including the outer majority. The selector needs at most $k$ NOTs because $`P\lt2^k w`$, even at divisibility. For $`k=0`$ the whole interval $`[P,2P]`$ is covered. For $`2^k\gt P`$ we use just one weight. The lower comparison already stated then gives $`\log_2(2C_k+1)=\Theta(\ell+P/2^k)`$ uniformly in $k$ under its three premises. This order estimate alone would not certify a particular polynomial cap.
