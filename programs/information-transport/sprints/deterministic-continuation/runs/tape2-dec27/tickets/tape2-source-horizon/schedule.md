# Cost on one blank work tape

These details implement the [assignments and observations](horizon.md) for arbitrary data on the prescribed lengths, including descriptions for which the combinatorics fail. The [parent implementation](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/uniform.md#generating-and-placing-every-instruction) already charges earlier batches, local instruction generation and input retention. We give the changed estimates and how to realize the new rotations. All bounds are per reader.

## Predictions and the description

Keep the first letter and then use successive batches of sizes $`1,2,4,\ldots`$. Target those ending at a length $`2^n`$ for even $n$. On the last letter of the preceding ordinary batch, finish its storage. While holding it, prepare for the next possible batch and position the work head at the initial gap. Only then advance. The complete history through that step is common for a fixed prefix. No targeted batch triggers a new preparation on its last letter. If further letters exist after it, handle the next batch by ordinary storage.

All parameters are integral or computed by integer comparisons, powers and roots. For finitely many small or nonfitting stages use ordinary copies instead. Fit tests can check dimensions and bounds such as $`\lambda\lt Q`$, availability of field names, parity of the group count, slot capacities and the total window length. No check of any graph property is made. On a target batch, take the $`\lambda`$ description letters into a region beside the initial gap. Hold the next letter while installing the remaining strips. This works without knowing whether the batch will finish. Keep the actual initial letters and perform the rest of the check schedule with the first $`\lambda`$ positions padded by zeros in the first row, without advancing over them again. If this reader copies the first group, omit the same prefix of that copy. No windows use the first group as their carrier.

Reserve at least $gD$ cells for this gap independent of the string, separate from every site. After reading the full target word, report the string in order, one rightward trip in one of two dedicated states across the gap per bit with neutral returns. Cost including a return sweep is $`O_\mu((1+\lambda)(g+1)D+B(g+1))`$. Any allowed partition has a boundary strictly inside the gap eventually. Only these trips signal there, fixing the entire description under agreement. No prior knowledge of the other execution's masks is needed.

## Preparation

Use fixed binary polynomial bases for the three fields of degrees $`q,2q,16q`$. To find each modulus on short registers, try monic candidates of degree $`d'`$ and compute

```math
\gcd(X^{2^i}-X,\text{candidate}),\qquad 1\le i\le\lfloor d'/2\rfloor .
```

Use modular squaring. A reducible candidate has a monic irreducible factor of some degree $i$ in that range, dividing $`X^{2^i}-X`$. An irreducible candidate has none of these common factors, since a root would belong to a smaller field. Existence of monic irreducibles in each degree follows for example by taking an element generating the multiplicative group of the field of that order. Polynomial division, multiplication, register scans and the tests per candidate cost polynomially many steps in $n$. All trials cost at most $`O(Q^{16}\mathrm{poly}(n))`$. The fields need no compatibility with the source.

For one checked group put the sites in order $`(x,i')`$ on a left reader, $`(x',i')`$ on a right reader with $`x'`$ a right vertex, and $`i'`$ the physical copy. Each zone uses $`O((g+1)D)`$ cells. Give every zone its own near area for raw, check and window data and a far deposit area separated by at least $gD$ cells. Put skips, flags and one instruction per traversal for each of a bounded number of passes at each zone. Place at most $2MQ=2T/U$ zones per checked group. Keep separate copy strips for the untested data, as needed.

For a left vertex, $t$ directly determines the edge name. At a right vertex the traversal specifies the left block. Recover each left digit in turn by evaluating the shift at the block pair and preceding **left** digits and subtracting it from the current right digit. A result outside the left alphabet means the site is inactive for this traversal. Otherwise the edge name is recovered. Evaluate the assigned map on the edge, and use $`i'`$ and the resulting displacement to determine which pass takes the row. Block and strip turns also use only the parameters and physical indices. Nothing is selected by searching for a successful string.

As in [the placement procedure](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/cost.md#pricing-the-whole-batch), emit the fresh strip with a moving polynomial-size header. This computes counters, slot lengths, offsets, moduli, marks and any skipped cells at polynomial cost per emitted cell. Move the description past each zone on another track, if necessary carrying a bit at a time across the zone on return trips. Its own length is less than $Q$ eventually. Keep it locally with a mask of $`O(K)`$ cells during generation. Even charging a round trip across both for every coefficient in every required evaluation costs $`O((K+\lambda+1)(1+\lambda)\mathrm{poly}(n))`$ per traversal and site. Horner arithmetic uses short registers. Erase scratch before extending the strip and keep the original string at the initial gap. Include the walk back to start the data. Thus over the **entire batch** preparation costs at most

```math
\begin{aligned}
O_\mu\big(&Q^{16}\mathrm{poly}(n)+B(1+\lambda)(g+1)\mathrm{poly}(n)\\[0pt]
&+(B/U)K(K+\lambda+1)(1+\lambda)\mathrm{poly}(n)\big)\\[0pt]
&=O_\mu\big((Q^{16}+B Q^{9/16})\mathrm{poly}(n)\big).
\end{aligned}
```

The factor $`2^{300l}`$ in the independence parameter is polynomial in $n$. These are asymptotic estimates with a large onset.

## Traversing and reporting

For traversal $t$, left readers take the vertices in increasing order. Right readers process blocks $t$ through $K-1$, then zero through $t-1$, by two increasing passes with skips and a return. Within each block the injection is increasing. At an active vertex on either reader, for $`d=d_j(e)`$ visit copies $d$ through $Q-1$, then zero through $d-1$. Two local forward passes, skipping the unwanted part on each and using a return, consume the rows in increasing $i$. These passes are confined to this vertex's own strip of copies. Skips, inactive vertices, repositioning and the outer passes cost only a bounded multiple of the total strip length per traversal. Precomputed instructions with advancing pointers indicate exactly which visits update each site. No unbounded counter rides in the finite control. There is one row slot per traversal even at an inactive vertex.

For the row moments use $`J_0=\lceil H/q\rceil`$ slots for the symbol columns, with $`O(Kq)`$ cells per slot. Use the [slot and message implementation](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#local-storage). Arithmetic and storage can meet at the current raw location on separate tracks. A register holding the traversal point, modulus, powers, symbol and $p$ accumulators can slide forward by $q$ cells to the next raw location with polynomial work after each visit. Save raw bits in place, add zeros at missing rows, and cover all slots by a scan. Even with scans across a slot per symbol and fixed padded arithmetic this takes $`O(U+J_0\mathrm{poly}(n))=O(U)`$ per row. In particular no separate trip across a whole slot per bit is needed.

After checking a nonfinal group, use [windows on the following group](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#turning-checks-into-observations). For each piece of $`\ell=\lfloor q/4\rfloor`$ bits of a moment symbol, pad the last piece if needed. Use one window of $`2^\ell`$ input positions. Advance just the position indexed by the piece on the far side, all others on the near side. Save the portions in order and the piece and fill marks. Walk the full local buffers with padded scans for each portion. Each slot needs $`O(p2^\ell)`$ window cells plus polynomial local registers, negligible compared with $Kq$. The $`O(pQs/q)`$ windows per site occupy $`o(U)`$ positions, so they fit across all the sites in the following group. Copy its remaining letters. The initial unchecked group of an odd reader is copied. Every piece is fixed by the departure tiles, since eventually $`g\gt w_i+2`$ and the same description fixes the sites and window order.

For the one terminal checked group use the permanent marker to send the row moments in order, one rightward trip across that site's gap per bit, with the corresponding dedicated state and neutral return. All other checked groups have used windows. The three costs for traversals, nonterminal windows and the terminal row report respectively are bounded by

```math
\begin{aligned}
&O_\mu(B+(B/U)K(g+1)D)=O_\mu(BQ(g+1)/s),\\[0pt]
&O_\mu(B+(B/U)(pQs/q)(g+1)D)=O_\mu(BQ(g+1)ps/q),\\[0pt]
&O_\mu(MQ(g+1)D(1+pJ_0q))=O_\mu(Q^{16.72}\mathrm{poly}(n)).
\end{aligned}
```

A window costs $`O((g+1)D)`$ including local scans, trips, arithmetic and filling. Include intergroup walks in these bounds. The first two terms balance because $`s=\Theta((ql)^{1/4})`$, $`p=\Theta((q/l)^{1/2})`$ and $`g=\Theta(l^{1/8})`$. Both are $`O_\mu(BQ q^{-1/4}l^{-1/8})`$. For this particular full-pass, one-trip-per-piece schedule, these two expressions also give orders of necessary work up to constants, since a whole strip with its gaps is covered in every traversal and every window crosses a gap. Their maximum has the lower bound of their geometric mean, of order $`BQ g\sqrt{p/q}`$. Changing only $s$ while retaining the old $p$ would not give a fixed power saving.

Use [the raw-bit moments at every checked site](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/cost.md#exposing-two-kinds-of-checks) after the read. Maintain $a$ field accumulators on a scratch track which can slide one cell with each raw cell scanned. Carry the power and index in a short register along the array, multiplying and adding in the field of size $D$ and returning to slide. Raw marks determine indices including zero padding. Long binary polynomial multiplication and division by direct loops and short register scans fit the parent's $`O(n^6)`$ per accumulator per scanned position. The sliding path through the raw area takes $`O(D)`$ cells with extra room since $`an=o(D)`$. Report all $2qa$ bits in rightward marker trips. Including finding each bit and repositioning costs at most

```math
O_\mu\big(B((a+1)n^6+(g+1)qa+g+1)\big)=o_\mu(BQ q^{-1/4}l^{-1/8}).
```

At one internal boundary of each gap the marker list gives these bits in order, after the prescribed terminal row bits if any. Repositioning and every unrelated crossing are neutral. Keep all data scans padded with fixed access paths for a given description and length. Only the offsets of the advances in message windows can vary with the reported values. Consequently equal descriptions and check values suffice to preserve these two records, including exact advance cells and even the signal lists at individual work edges.

## From blank through halt

Since $`Q^{16}\mathrm{poly}(n)=o(B)`$ and $`q=\Theta_\mu(n)`$, the terminal term, initial description and all preparation fit (9). Earlier complete targeted batches have the same bounds at their own exponents even with bad descriptions, and need no terminal reports. For an exponent $k$ between $n/2$ and $n$ use monotonicity $`Q_k\le Q`$ and comparable power and log denominators. Sum the geometric series in $`2^k`$. For smaller exponents even $`O_\mu(2^{n/2}Q\,\mathrm{poly}(n))`$ is negligible. Ordinary copies, header retrieval and advancing the schedule by polynomial overhead per cell also fit. Keep earlier stages behind the new strip. The span including initial gaps, scratch, stored words and masks through the reports is $`O_\mu((g+1)B)`$, using short registers for the one-time field search. Work-head displacements and work symbol changes are each at most the charged step bound.

Retain the actual word even on a premature marker, using stage, fill and portion marks and recording the progress of the last slot. Restore the description at its original positions. Use the [full-domain extension](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#uniformity-preparation-and-decision) including the malformed-length convention. On the marker reconstruct the input and length after applicable reports, and use general exhaustive circuit enumeration through one exact verdict at the actual threshold. No stop, predicted length or graph test supplies the decision. The fallback uses neither dedicated state. On target lengths a bound through halt including that continuation is $`2^{O_\mu(Z)}\mathrm{poly}_\mu(N)`$ steps. Equation (9) concerns the reporting phase only.
