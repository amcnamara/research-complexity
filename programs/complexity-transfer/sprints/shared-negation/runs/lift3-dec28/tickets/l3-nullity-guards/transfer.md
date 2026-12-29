# Two physical prices on the fixed host

**MERGE · reuse · candidate, no independent review.** This uses the [full middle-interval circuit](deadlines.md#price-after-sharing-residues) and, alternatively, its unamplified batches directly. It incorporates the [WINDOW construction](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md) and [residue and trial sharing](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md). WINDOW already obtains the endpoint at smaller constant fractions of the logarithm. Count the endpoint once. The new quantitative claims concern the dependence on width, use of exact-nullity batches, and the price for **every** permitted width.

## Raw mask, closures and selector

Keep [the fixed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison). At every sufficiently large order $P=16v$ freeze the labelled four-regular Lift2 ordered split host, split trees, requests, matching, constants and first-core singleton charge. Require zero error on every superset of a coherent binary edge-address row and every subset of a word covered by common two-entry edge tables satisfying all prescribed local parity tests. Other answers are free. Count binary AND and OR and unary NOT once per physical gate, including input complements. Inputs, constants, wires, fan-out and depth are free. Circuits are deterministic nonuniform, with all draws fixed in advance.

At tuple $z$ of vertex $i$ use the [original column](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector) $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$ and target $`e_*`$. A coherent row sums to this target since every incident address cancels twice and the charge sums to one. More enabled columns preserve membership. For a covered word let a functional have value one at the target and the edge table values on their respective coordinates. It kills every enabled column by the local parity tests and continues to do so on every subset. This proves the two full closures for one decision.

Put $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`16\le g\le\ell`$ and $`D=1+\lfloor P/g\rfloor`$. Use [padding before the interval circuit](https://github.com/amcnamara/research-complexity/blob/70ae88947bad9a352b7245219f90b3e3c8cea64f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-031629-concentration.md#one-pair-of-weight-intervals-for-the-independent-calls). At raw weight $x$ append $P$ independent identity columns in new rows, extend the target by zeros, and enable the first $`p=P-g\lfloor x/g\rfloor`$. No such column occurs in a solution. The mask $S$ for $`A_*=\mathrm{diag}(A,I_P)`$ has weight $`y=x+p\in[P,P+g)`$, the complementary interval starts at $P-g+1$.

Compute all raw weight thresholds by the positive recurrence for prefix counts in $`O(P^2)`$ gates. Use a balanced padded search for $`\lfloor x/g\rfloor`$ with one live flag per depth. At each depth OR the parent flags AND their respective upper-half tests, complement the aggregate with one physical NOT, and AND the two signs with each parent to route the children. Only the active parent matters. The leaf flags supply the identity permissions by shared cumulative ORs. This costs another $O(D+P)$ binary gates and at most

```math
                         k=\lceil\log_2 D\rceil                         \qquad (1)
```

NOTs total. The complementary computation is dualized as a positive network **before** substitution of the padding wires. Any fixed constants inside that network are swapped. The wires for $S$ are shared by both sides.

## Direct application

Apply [the two deadline grids](deadlines.md#positive-requirements-sufficient-on-the-two-sides) with $n=2P$, $a=P$ and unrestricted nullities. There are $O(D)$ indices and $O(D)$ trials per index. This is one decision of the entire raw span predicate after padding, with no extra power of $D$ for raw weights. Each trial for each index costs $`s_1\le P^3 2^{g+O(\sqrt\ell)}`$ including all right sides and internal votes. Including the selector, majorities per index, suffix gates and (1), total physical size is at most

```math
 O\big(D^2(s_1+1)+D^3+P^2\big)
       \le P^5 2^{g+O(\sqrt\ell)}/g^2+O(P^3).                            \qquad (2)
```

The identity permissions are part of the actual input to every trial. The complementary dimension in this construction is the **marked** one of the padded system. No separate masks or externally supplied observations occur.

## Check with the stated middle-interval supplier

Here use exactly [the alternative transfer of the assignment](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md) with $M=16P$, $h=g$, $m=M+2g$. We check the use of that implication, including its dimension margins, to separate (2) from a substitution of the full cost $s$.

Let $`R_0`$ be the full rank of $A$, $r$ the enabled rank of $`A_*`$, $d=y-r$, and $`d'=R_0+P-r`$. The last quantity is the dimension of the row space of $`A_*`$ supported on $`\bar S`$, by projecting onto $S$. This transfer tests that space directly, without a dual mark.

* Use guesses $`q=0,g,\ldots,\lfloor P/g\rfloor g`$, and set $`T_q=R_0+q+2g`$. Use a matrix whose kernel is the row space of $`A_*`$ on $2P$ positions. On $`\bar S`$ its kernel has dimension $d'$. Append $j$ independent fair rows, requiring the nonzero first unit on those rows and zero on the old equations. Use all grid indices $`j=R_0+2g,R_0+3g,\ldots`$ through $2P$. Veto a guess by the OR of the majority answers at $`j\ge T_q`$, implemented by the syntactic dual as a pass bit on $S$.
* If $`d'\le T_q-g`$, every such $j$ has failure probability at most $`2^{-g}`$ each for injectivity and for an accidental hit, by union over nonzero vectors. An empty suffix passes. If $`d'\ge T_q+g`$, the last grid index $`j\le d'-g`$ satisfies $`j\ge T_q`$ and $`g\le d'-j\lt 2g`$. Surjectivity except with probability $`2^{-g}`$ gives a required hit of nullity below $2g$.
* On $S$ append $`l=\max(0,q-g)`$ independent rows with right side zero to the original padded target test. For $`q=g\lfloor\max(0,P-r)/g\rfloor`$ we have $`d'\le T_q-g`$ and $`q\le d\lt q+2g`$. Either $l=0$ or surjectivity on the enabled kernel fails with probability at most $`2^{-g}`$. This lets an existing solution meet the new rows with residual nullity below $3g$.
* For any $q$ with $`d'\lt T_q+g`$, one has $`d\lt q+4g`$ and $`d-l\lt 5g`$. A negative stays negative, and the expected number of surviving nonzero kernel vectors is $`(2^d-1)2^{-l}`$. Thus nullity above $6g$ has probability at most $`2^{-g}`$. Every guess on a negative consequently has either a required veto or a required rejection. AND each pass bit with its target majority and OR the results over guesses.

For each test apply [the common embedding](deadlines.md#same-promises-as-the-middle-interval) at $P'=P$ with just one target. More explicitly, if the relevant lower weight is $a'$, force $K=M-a'-g$ units and $g$ bottom zeros. Project the old system with its target into $a'+3g$ rows. The enabled span with the target has dimension at most $a'+g$, so injection fails with probability at most $`2^{-2g}`$. The common random top and disabled columns ensure the three global conditions except with exponentially small probability. Discard bad matrices before inputs. This realizes enabled size in $[M,M+g)$ and nullity in $[g,7g]$ whenever needed on the good draws. Using a deterministic supplier on these matrices thus gives error at most $`8\cdot 2^{-g}`$ for each required bit of a draw. With the next odd $`N\ge16P/g`$, majority error is at most $`2^N(8\cdot 2^{-g})^{N/2}\le2^{-4P}`$. Union over both grids and $`2^P`$ raw masks fixes one circuit.

The actual [deterministic supplier price](deadlines.md#price-after-sharing-residues) is $`s\le P^4 2^{g+O(\sqrt\ell)}/g+O(D^2)`$. There are $`O(D^2)`$ calls to these suppliers, $`O(D^3)`$ gates for positive majority tables, $O(D)$ for the last combinations and suffix and $`O(P^2)`$ for raw weights and routing. Therefore with the same NOTs (1) the total price through this route is

```math
 O\big(D^2(s+1)+D^3+P^2\big)
     \le P^6 2^{g+O(\sqrt\ell)}/g^3+O(P^4).                              \qquad (3)
```

Use (2) and (3) as separate upper bounds. The two circuits need never be run together.

## If retaining the two reports

This circuit reads the raw mask at every prefix and implements either sign on the entire promise. In particular it can be the sole decision on the disagreement of the [reviewed fixed-scale pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). Put $`w=\lfloor c_0\ell\rfloor`$ for a permitted fixed sufficiently small $`c_0\gt 0`$ in the [pair construction](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost), $`k_0=\lceil\log_2(1+\lfloor P/w\rfloor)\rceil`$. At $g=w$, exactly the same leaf flags supply both the pair and our identity permissions. Keep the entire pair of size $`B_0=O(P^{7/2})`$ including its selector. Use $`F_-\lor(F_+\land G)`$ with the new raw decision $G$. On positives $`F_+=1`$, on negatives $`F_-=0`$. Where either report already decides the sign required, no extra correctness of $G$ would be necessary.

For a target NOT ceiling $K$ the sufficient literal inequalities at this common width are

```math
                  k=k_0\le K,\qquad B_0+u_{\rm extra}+2\le P^8,           \qquad (4)
```

where $`u_{\rm extra}`$ counts all binary gates of the raw circuit outside the shared selector, including identity decoding. Bound (2) fits even after charging its selector again in the binary upper bound. Only $`k_0`$ physical NOTs are needed for both. For an arbitrary residual of $u$ binary gates and $k'$ NOTs the previous [interval simulation](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/price.md#slack) would instead suffice under

```math
 h=\max(k',k_0),\quad h+3\le K,\qquad
 (2\lceil\log_2(h+1)\rceil+3)u+B+E+2\le P^8 .                            \qquad (5)
```

Here $B$ pays the pair excluding its old selector, $E$ the entire replacement search including NOTs, as defined there. Use $`K=\lceil\ell-L/2+C\rceil`$ or $`K=\lceil\ell-L+C\rceil`$ for a fixed sufficiently large $C$. The new circuit meets (4) even for the latter. The general replay factor in (5) is unnecessary for this matched circuit. No assumption of a cheap simulation of arbitrary residuals enters (1) to (4).

## Scaling and scope

For every sufficiently large order and every permitted $g$, (3) costs at most $`P^{7+o(1)}`$, and (2) at most $`P^{6+o(1)}`$. Each is eventually **strictly** below the literal $`P^8`$ including all constants and all shared producers. Formula (1) is $`\ell-\log_2 g+O(1)`$. The polynomial degree is fixed independently of the saving.

* For $`g=\Theta(\sqrt\ell)`$ this gives the upper midpoint $`\ell-L/2+O(1)`$. For $`g=\Theta(\ell)`$ up through $`\lfloor\ell\rfloor`$ it gives $`\ell-L+O(1)`$. Any slower diverging width saves $`\log_2 g-O(1)`$, including $`g=\lceil L\rceil`$ with saving $`\log_2 L-O(1)`$. These are all-order statements. No subsequence, restriction to sparse masks, distributional error or truncation of either closure is required.
* At a fixed degree $`a\gt 5`$, taking $`g=\lfloor c_1\ell\rfloor`$ for $`0\lt c_1\le1`$ with $`5+c_1\lt a`$ gives the endpoint by (2). At degree six the width can even be $`\lfloor\ell-\ell^{2/3}\rfloor`$. At any $`a\gt 6`$ the largest permitted width works directly. The bound through (3) alone has the corresponding strict inequality $`6+c_1\lt a`$. Neither estimate yields the endpoint at degree five.
* The [lower comparison](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md) uses simultaneous induced packing, Index lifting at the fixed alphabet $`2^{32784}`$ and connected rational Tseitin degree. Under those same three inputs the lower bound at eight remains $`\ell-L-O(1)`$, by the $`\Omega(P/\ell)`$ blocks with strictly decreasing NOT-input words. Thus the proposed upper would match it up to constants and exclude the universal lower midpoint $`\ell-L/2-O(1)`$ and $`\ell-O(1)`$ at eight. The construction has no lower-bound premise. The strip impossibility concerns a restricted use of outputs only. It gives no increased lower bound on unrestricted circuits, nor does the comparison decide a complexity class equality or separation.

The reviewed upper comparison at [width eight and seven](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) and the checked pair cover their respective original results. Neither verdict extends to this composition.
