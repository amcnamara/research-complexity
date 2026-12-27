# One matching column finds a failure early in the comparison language

The [crossing-list obstruction](ports.md) applies to a genuine MCSP machine but has no upper guarantee on its time to reject. Here is a second obstruction concerning **actual time to reject**. Use precisely the [structural language](../tape2-prefix-compress/compare.md#positive-set) at `f764294eae518ddf7e41a07f1ed1dfafe218ddff`, with its rounded width choices, whole payload word and constant range of field sizes. It has the guarded repetitions, all displayed circuit decisions, literal flips and log positive catalogue size $`\Theta(B)`$. Its additional positives prevent using this decider for unrestricted MCSP.

## Claim

One uniform blank-start deterministic decider for that language has the following property on **every** guarded row in the specified lexicographic order. Fix any constant $`a\gt0`$. Let $`p'`$ differ from the prefix $p$ in at most $aRB$ positions. Keep all $K$ original matching columns unchanged. The decider takes $O(N)$ steps through the cut on either prefix, with no length advice. If **every** $`p'\,s_T`$ is a negative of the comparison language, then **at least one** is rejected in

```math
O(DB/K) \quad\text{further steps through the verdict}.
\qquad (6)
```

This includes all holds, marker work and fresh motion. There is no set of these nearby all-negative rows where the minimum over the matching columns costs $`\omega(DB/K)`$. Conversely the [joint rectangle](rectangle.md) applies to that same decider on the guarded positive rows using the comparison catalogue, with its constant in the choice of batch size. It can exclude **both** positive catalogues. Thus the scale in (6) is tight for this language and the nearby negatives witnessing tightness can also be genuine MCSP NOs.

## Cost on perturbed rows

Use the [permanent lossless read](../tape2-prefix-compress/read.md) including four literal frames per proposed dimension. On an input of length $N$, the nominal frame boundaries are independent of the data. A change can affect one regular frame's record, without changing the parsing rule in another. Within a frame of length $`w_j`$ the sum of allocated strip lengths is $`O(w_j)`$ even on arbitrary words. Each full size is charged to at least one consumed piece at that size, with at most a last short literal. The work is $`O(w_j\mathrm{poly}(n))`$. The few corrupted frames therefore add at most

```math
O(aRB\,W\,\mathrm{poly}(n))=o(N),\qquad W=RP_0/2=\Theta(RB)
```

steps and $`O(aRB\,W)=o(D)`$ sites. Displacements of subsequent records are included by writing only at the current end. Read completion after the cut still occurs in the literal reserve and costs $`O(W\,\mathrm{poly}(n))`$ steps.

The resulting storage has length $O(D)$. At the marker check that regular records for the proposed true width obey the structural size limits of [the parent](../tape2-prefix-compress/compare.md#checking-a-frame-without-expanding-all-copies). In particular all earlier strips have size at most one true period, and the last dimension's regular frames have one segment and no overflow. Every legitimate positive passes. This check by moving small binary registers costs $`O(D\,\mathrm{poly}(n))`$. Each remaining regular frame is physically $O(B)$ sites long. A constant or polynomial in $n$ number of tape traversals with small registers, or of local operations costing $`O(W^2\mathrm{poly}(n))`$, fits (6), since

```math
D\,\mathrm{poly}(n)=o(DB/K),\qquad W^2\mathrm{poly}(n)=o(N),\qquad N=o(DB/K).
\qquad (7)
```

At a distinguished row one may decode $O(W)$ letters by repeated scans on that row with small local registers in $`O(W^2\mathrm{poly}(n))`$ steps. All its nominal records together have length $O(W)$, even for early guesses. The first literal part is fixed. Labels and source locations for probes are obtained by actual tape scans in (7).

## Common checks and a common field rule

Use a fixed rational $`0\lt\delta\lt\epsilon`$ in the comparison. The true width $W$ at fixed $`(z,Z,y)`$ is $w$ or $2w$, with $w=w_n$ the last nominal frame size. The comparison requires the first half's leading-110 marker to alternate one and zero in successive rows of that width. Read the width probe at $3N/8+w$ and check the next $4nw$ letters starting at $3N/8$ against the proposed alternation. This costs only local row operations and small-register scans. The two words differ in $2nw$ positions. Since $`w=\Theta(RB)`$, on the neighborhood in the claim **only the original width** can survive. On any other input this is a necessary condition for acceptance.

Read the proposed mask $A'$ at the second marker by clearing individual selection bits of the all-ones address. Require one bundle per pair. Check the terminal query as a whole for some legal $`T\subseteq A'`$, determining the requested bits at nonfinal low address zero. Require its base function to be $`E_\beta`$ with the experiment read from the first half. These are local operations with small global registers. On the original matching columns the true request is recovered, and **which pairs have any request** indexes each integer $`0\le i\lt K`$ exactly once. Any malformed request or failed containment test gives an immediate rejection.

For each candidate $q$ with $`\delta B/32\le q^2\le B/16`$ a power-of-two square as in the parent, the first $`q^2`$ letters force the proposed seed. There are constantly many candidates. The following step makes **one choice independent of the query**, even if several seeds fit a short sample. Simply letting each later test choose its own $q$ could falsely pass a collection of incompatible rows.

1. Compare two predictions on the whole unmasked leading-zero field as functions of the address. For a fixed seed index $`(x,s)`$ the condition that this is the index used by the prediction is a system of binary affine equations on $`(Z,p)`$. Fix the low bits to $x$, then polynomial evaluation at that fixed $x$ is linear in the coefficient bits, including the constant coefficient. Use the leading-zero constraint on $Z$. Intersect with the corresponding equations for another candidate and its index. A solution with different predicted labels supplies a separating address. If none exists, the two predictions agree everywhere. This is [the affine intersection test](../tape2-prefix-density/control.md#obtaining-the-dimension-without-advice) at `79972a714f7be3dd35087fe12e14b4300e4bdde8`.
2. One shared neighborhood of $O(W)$ cells at the beginning holds the proposals. Use actual local binary elimination on $O(n)$-size parameters. Even allowing $`O(W\,\mathrm{poly}(n))`$ steps per index pair, $`O(B^2 W\,\mathrm{poly}(n))=o(N)`$ suffices. Compute the specified irreducibles by trial division as in the parent. Only registers of size polynomial in $n$ need to leave this neighborhood.
3. Probe the input at a separating address, eliminating the contradicted prediction. Repeat until all survivors agree everywhere, then use the first. No valid description is lost except possibly a duplicate giving identical field letters. These are probes of the unmasked **prefix**. All surviving executions on the same perturbed prefix therefore use the same field size. The overall field is still to be checked.

## Share the checks without moving the whole seed across the tape

The following necessary tests are indexed by $i$. Execute just the test of the decoded request first. On a failure give the single negative verdict immediately. On a pass the machine will still verify the entire comparison language.

**Nonfield rows.** Infer the earlier adjustment switch by binary search in the first half and require an allowed threshold, as in [the parent](../tape2-prefix-compress/compare.md#moving-the-description-on-one-tape). Only a proposed switch is inferred. The assigned rows must obey it on both halves, so a nonmonotone proposal cannot authorize acceptance. The marker, inactive regions, switch, masks and experiment require only small registers in the global scan.

Check the reserved 32 adjustment values and the final core data locally in each half on every run. Near each one derive its arbitrary array from $X$ all ones, including the full $`P_0`$-bit payload word in the penultimate row. Check its shape and all copies within that neighborhood using the appropriate mask. For the last query use the independent terminal check above. The description arrays learned locally in opposite halves still have to agree. These are $O(B)$ bits divided among a constant number of pairs of neighborhoods.

**Field rows.** Work separately in each half, at leading-zero $Z$ with $y=0$. The rows with $y=1$ are identically zero here. A whole field row determines its seed. At $X$ all ones, the first $`q^2`$ positions of a fixed scratch and duplication setting use every seed bit exactly once. For each low $x$ the second index is the running constant coefficient XOR a computed offset. Inverting this permutation within the row gives a candidate seed even on malformed data. Use direct local lookups for this occasional extraction.

Partition the field rows of each half into consecutive ranges as priced below. Verify a range from the seed extracted at its first row. Generate the expected word and verify every one of its records, moving a local copy of that seed only within the range. Verify **also the next field row in the same half**, if any, from this seed. One full row is allowed the slower local cost in (7). Thus two adjacent successful ranges force identical seeds, since their shared row determines one seed uniquely. This applies even to a constant seed. Across the whole half these tests enforce the one prediction determined at its first field row. The seed of the first field row of each half joins the arrays to be compared across halves.

**Distant equalities.** In each pair of arrays of length $O(B)$, compare the entries of ordinals $i$ modulo $K$. Each such test requires $O(1+B/K)$ shuttles, each of length $O(D)$. Mark the two locations and carry one bit in finite control. Use local registers for the next selected entry at each end, without carrying a binary address across the workspace per bit. Even local $`O(W\,\mathrm{poly}(n))`$ work per entry fits (7). Comparing all the pairs for this one index costs $O(DB/K)$.

## Balancing the ranges

A nominal regular frame in interval $`[2^{j-1},2^j)`$ has verification cost $`O((1+n-j)B^2)`$ by [the period and code comparison](../tape2-prefix-compress/compare.md#checking-a-frame-without-expanding-all-copies). Apply the bound also to attempted comparisons on malformed data passing the size checks. Oversized strips, overflow in a masked regular frame or failed local tests can only end a test early. The number of segment sizes is bounded by the ratio of true period to initial trial size on the logarithmic scale. The verification uses the parent column transpose and local XORs to produce one period in $`O(B^2)`$ steps. The four literal frames per interval, and the fixed initial fragment, can be processed with the slower allowance in (7).

Handle the initial $O(W)$ positions with local methods. From the first dyadic boundary at least $2W$ onward each interval boundary is aligned to a true row. Within each proposed dimension split into the bounded number of types needed for field and nonfield tests. Group the field and corresponding zero rows in pairs by $Z$. For the other regions one can also group by $Z$. For each type in this dimension, split the ordered $Z$ values into $K$ consecutive ranges as equally as possible, skipping empty ranges. Assign the range of index $i$ to test $i$. Keep the field overlap rule across nonempty ranges even across dimension boundaries. The initial full rows can form a single extra range checked on every run with the same overlap convention. The constant special adjustment and terminal rows are handled locally as above. The range endpoints are computable with binary arithmetic. A test needs only polynomially many global passes with small registers.

At fixed $j$ the nominal frame count per $Z$ is constant across whole pairs of rows. Hence one test has at most its $1/K$ share of the frame cost bound plus a bounded number of extra whole row pairs per type and the overlaps. For an extra row one may fully decode and check it in $`O(W^2\mathrm{poly}(n))`$ steps locally. Transport a description across the short literal parts at this same allowance. There are only $O(n)$ extra rows and literal parts per test. Apply [the geometric frame count](../tape2-prefix-compress/read.md#why-old-guesses-cost-little), with $`f_j=2^{j-1}/w_j`$. The regular cost for index $i$ is bounded by

```math
O\left(\frac{B^2}{K}\sum_j(1+n-j)f_j + W^2\mathrm{poly}(n)\right)
=O(DB/K).
```

Splitting the raw input into $K$ equal lengths without regard to the earlier guesses would not justify this estimate.

## Exactness of the comparison and the obstruction

After its own indexed test passes, complete the [ordinary verification](../tape2-prefix-compress/compare.md) on the unchanged lossless record and return that single verdict. Every early failure contradicts a necessary condition for membership. This defines a decider on arbitrary words, with exceptional dimensions and nonpowers handled as in the parent. Even the complete verification fits $O(DB)$ later steps on the stated neighborhood by the record size checks and (7).

Suppose no matching column rejects in its initial test. All recovered widths and field choices are then common. All $K$ indices have been used on exactly the same data outside the terminal query. The tests together certify every structural condition, including the distant array equalities. The query check passed separately for each suffix. Thus every one of the words is positive in the comparison, contradicting the premise of (6). This reasoning proves the existence of an individual fast rejection. It supplies no communication between executions and sums none of their times.

A genuine MCSP machine cannot use this early rejection just from a failure of the display form. Even a constant table outside that form can be computed well below threshold. Conversely the auxiliary positives include cores above threshold. The two domains agree on all the guarded displays and can agree on the entire rectangle obtained by the count, yet demand different soundness elsewhere. This is the scope of the time obstruction.
