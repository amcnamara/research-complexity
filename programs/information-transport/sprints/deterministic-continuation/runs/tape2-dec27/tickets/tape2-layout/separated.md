# Wrong tags can cost little even with intervening data

**LAYOUT · candidate for [reuse](../../../../../../OBLIGATIONS.md).** Consider [the supervisor's second experiment](https://github.com/amcnamara/research-complexity/blob/5ca7ff84271b80e1587f4ffd45a74407260a0b46/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-151842-rejection.md). It leaves open the cost on a wrong tag. For one choice of the required tag set there is a blank-start deterministic decider, exact on **all** tables, with these bounds.

Use the same parameters as [the first tag test](isolate.md), including the original $`m\sim 3SL/4`$, and $`R=2^{n-\lfloor L/4\rfloor}`$. The word has the form $GaXb$ with tags of length $m$ and middle data $X$ of length $R$. Preparation before the first cut after $Ga$ is unrestricted and charged below. For $`a,b\in D`$ the following costs are through one verdict.

| Machine | Processing $X$ | After $GaX$ for unequal tags | After $GaX$ for equal tags |
|---|---|---|---|
| Preposition and copy | $R$ steps and work moves | $O(m^2)$ on **all** data | $O(RS)$ on generated data |
| Check while reading | $`O(R\sqrt S)`$ on generated data | $O(m^2)$ on generated data | $O(m^2)$ on generated data |

Here generated data means that both $G$ and $X$ have the specified forms, with **all** seeds allowed. In the first row every wrong tag gets the stated bound regardless of either data string. There is no corresponding fast guarantee for a NO made by corrupting $X$ while keeping the two tags equal. Thus the [stopped-path candidate](../../reports/2026-12-27-151842-rejection.md) can hold in full. In particular $`m^2=o(R)`$, so merely changing the tag cannot give the proposed late order $RS$ throughout this square under the cap on work during $X$.

## A single choice at every placement

Join distinct tags if they occur in **any two disjoint intervals** of length $m$ of the same YES table, in either order. There are at most $`N^2Y`$ edges. The log bound remains $SL+O(S)$ because $n=o(S)$. Apply the [isolation argument](isolate.md#selecting-the-tags) to this union with $`r=\lceil SL/4\rceil+S\lceil\sqrt L\rceil`$. This fixes one $C$ and a set $D$ of isolated vertices in it, with

```math
|D|\ge 2^{(1/2-o(1))SL}.
```

For any $`a\in D`$ and $`b\in C\setminus\{a\}`$, no matter **where** the two disjoint occurrences lie, the table is NO. The same $D$ works in the contiguous experiment. This is a new permitted choice of the sets in both experiments. The claim does not prescribe the behavior of a given arbitrary set.

For the matching case use the two separately generated projection strings, each evaluated relative to its interval start, with two independent seed tables. Comparing and subtracting for interval routing costs $O(n)$ gates. Two projection computations and seed selectors cost at most $`6q^2+O_\mu(n^2)`$. Both tags share one [packed lookup](tags.md#model-and-sufficient-test) for $`(3/4+o(1))S`$ gates. Since $`q^2\le S/256`$ the decision is YES. This continues to work for distinct polynomial bases and either coefficient direction in the two bodies. Use either convention for constants.

## Before and between the cuts

Use a doubling schedule, keeping the raw prefix. All sufficiently large candidate lengths have the first cut in their last half. While holding the last bit of $a$ verify the flag for $`a\in D`$ as [before](isolate.md#the-blank-start-price), including enumeration over placements. Also precompute whether $G$ is generated with some allowed parameters, for example by enumerating all seeds and testing all positions. The result is stored in control. Prices including all earlier phases are $`2^{O(SL)}\mathrm{poly}(N)`$ time and $O(N)$ cells, including an actual exponential search. No advice, length or clock is supplied. Early failures and later restarts retain exactly the input for fallback.

For the copy machine, prepare **before the first cut** a blank strip with an end flag at distance $R$, starting at the work position for that cut. Put a copy of $a$, the diagonal bits, offset, flags and check tracks at the far end. This placement costs at most polynomial time in $N$ even by individual shuttles and a binary counter. Return to the near end before advancing off $a$. Thus the $R$ raw copy transitions, one move and one symbol change each on a separate blank track, deliver the head exactly to the second test. The input read after the last copy step sees the first bit of $b$. Preserve the copied data.

The [test of the second tag](isolate.md#a-local-test-at-every-cut-of-the-second-tag) now costs $O(m^2)$ and visits only $O(m)$ cells. If unequal and both flags hold, reject immediately on the marker. No body check is needed in this branch. At equality, if $G$ passed, apply the [deferred projection check](tags.md#deferred-check-and-the-price-of-crossing-each-old-edge) on the copy of $X$ and accept on success. All expensive failure cases use exhaustive exact fallback. Reserve scratch for the latter local projection test on fresh tracks. There is no need to go back to $G$ on the displayed fast paths.

For the second machine, verify $X$ while reading by the [early method](tags.md#early-check). Its length is known at the trial. Use one list of models for the current $n$, starting at address zero of $X$, and check the whole lossless log against the final candidates by paired affine systems. Retain $a$ and the code on adjacent tracks or just outside the log. Put them in position for the tag test before advancing off the last bit of $X$, with the verification flag ready. Equality and the two projection flags suffice to accept. Use exactly the same rejection test and fallback as above. Under the full-domain requirement **a failed generator check is never a reason to reject by itself**.

In both applications to $X$ the field size is still $q$ from dimension $n$. Fix the missing high bits of the $n$-bit address to zero, leaving the available lower coefficients, possibly a partial one. There is at least one complete free coefficient. At a nonzero evaluation point varying that coefficient suffices for the delayed samples. At zero the constant coefficient is full, partial or fixed to zero, and sampling all its available values suffices. All samples lie in the full $R$-bit range. Include the prescribed modulus and order among the trials. The preparation overhead internal to these checks is $`O(q^{13}\mathrm{poly}(n))=o(R)`$ since $`13\mu/2\lt1-\mu/4`$. Thus the projection costs are $`O(R\sqrt S)`$ while reading and $O(RS)$ after copying. All moves and changes are separately bounded by the indicated times. The early method keeps at most $`O(q^5\mathrm{poly}(n))`$ additional cells for the comparison and tag records on generated data. The copy method adds the linear strip and local scratch.

## A single named alternative

If only the balanced cyclic-successor experiment is required, compute the next tag of $D$ in lexicographic order (wrapping around) at preparation. Add it alongside $a$ at the second cut. Equality to that **one** alternative has a sound immediate NO verdict whenever $`a\in D`$. Store $b$ on the same scan for exact fallback on everything else. Hence one can reduce the last comparison to $m+O(1)$ steps on this alternative and on equality with a ready positive flag. The copy machine at equality still needs its projection check. This variant also works for any effectively enumerable, certified conflict-free family by charging its preparation. It gives no fast bound for all other alternatives.

**Replay.** Run `python3 -B offsets.py` here with [isolate.py](isolate.py). [offsets.py](offsets.py) forms the actual one-gate catalogue on five inputs, 32 words. For ten-bit tags the 91 placements induce 660 different edges. The chosen set has 16 tags with zero internal edges and excludes all 21,840 ordered unequal placements. It checks the head offset for each gap. These small parameters are a graph test only. The full asymptotic statement and one-tape schedule are hand arguments. Verification of the stopped-path lower bound is outside this ticket.
