# A sharp relativized threshold for fixed menu size

Fix an integer $`q\ge2`$. There is a recursive binary oracle $`O_q`$ for which all the following hold.

1. The [canonical pair](oracle.md#1-the-interface-and-the-clocks) with oracle gates has a menu of $q$ uniform polynomial-time bit tests. At every length one **coordinate** already separates all promised inputs, even for the enlarged joint interface.
2. No uniform deterministic polynomial-time procedure returning fewer than $`2^q`$ possible profile names at each length separates the sides by a length-dependent decoding table. In particular no menu of $`q-1`$ such bit tests works. Already for one instance and $`2^q`$ predicate descriptions of the same length there must be an opposite collision at arbitrarily large lengths for each proposed smaller menu.
3. The smallest number of advice **choices** per length for this oracle is $q$, equivalently $`\lceil\log_2 q\rceil`$ fixed-width advice bits. This counts the number of strings the advised algorithm can be given, from a fixed finite alphabet, with a single polynomial clock. Even on a single instance, no uniform polynomial-time list of at most $`q-1`$ words always contains the correct jointly forced word.

This proves sharpness of the [uniform list bound](calibration.md#a-sharp-list-for-a-block-of-forced-bits) for relativizing arguments. The oracle can depend on $q$. This is **not** a general upper bound of $q$ advice choices for an arbitrary $q$-test menu.

## Construction

Modify the [two-world construction](oracle.md) as follows. Use colours $`j\in\{0,\ldots,q-1\}`$. Write $`k=\lceil\log_2 q\rceil`$. Assign to a matching vertex the integer in the first $k$ unsigned name bits, sending codes at least $q$ to zero. The same function is used on both shores. Take $`n\gt k+5`$. Every colour class has at least $`2^{n-k}-1`$ vertices on each shore. Replace the smallness threshold of Section 2 by $`2^{n-k-3}`$. After any record below this size, each remaining colour class still has more vertices than the possible absolute imbalance, which is at most one plus the number of occupied vertices. All recorded defects in world $j$ have colour $j$, and the remaining defects can all be chosen of that colour. As before each completion has a defect.

Use $q$ distinct slot addresses for every request, replacing the index bit by a fixed $k$-bit field. Increase the fixed verification exponent $d$ if necessary to leave room at all payload lengths. Each world $j$ requires **only** its own slot for every request in the active interval. Outside the intervals fill every slot correctly. Requests still have binary answers. The conditional records, proof sizes, packing for **two bits** at each entry, and reverse undo for any one world are unchanged. In particular when preparing an entry of index $j$ we need supply in just that world, even if its verifier reads entries of every other index. In world $j$ the other indices contribute raw answers, with no further obligations. When undoing in a different world, that entry itself needs no proof. The only resource change is the smaller threshold for fresh matching vertices, still exponential in $n$ for fixed $q$.

## Simultaneous diagonal test

Enumerate clocked oracle programs, repeating each program and exponent infinitely often. For a program testing a profile, print the same single signed-copy challenge instance $`I_n`$ as in [Section 2](oracle.md#2-a-matching-with-a-movable-defect). Print every predicate

```math
C_g(w)=g(\mathrm{colour}(w)),\qquad\space
g:\{0,\ldots,q-1\}\longrightarrow\{0,1\}.
```

Use a fixed circuit layout with the $q$ truth values as literal gates. This gives $`2^q`$ inputs of the same length $`N(n)`$, polynomial in $n$ for fixed $q$. The oracle is allowed to choose the final world **after all these runs**. Simulate all runs in order against a single chronological history of defaults. Choose the stage exponent $a$ before choosing $n$ so that

```math
T=(4n+8)^a\ \ge\ 2^q\,(N(n)+2)^e
```

for all sufficiently large $n$, where $e$ is the simulated time exponent. A menu of $`q-1`$ machines with unrelated exponents can be combined into one such program with a larger $e$. This budget covers every probe and its address length across all runs. The same polynomial space estimate for occupied positions in [Section 5](oracle.md#size-check) now applies to the whole group. Choose $n$ beyond the previous interval and meeting that estimate with the new threshold. The choice is effective.

If two different $g,g'$ give the same profile, choose a colour $j$ where they differ. If all profiles are distinct, choose any $j$. Apply the many-observation undo in world $j$ to the **union** of the actual observations of all runs. The bound on their total cost is still $`2T+T^2`$. Complete the interval as in [Section 6](oracle.md#6-a-single-oracle-against-every-polynomial-clock). Every simulated profile is now its true value on the completed oracle. Either the program used $`2^q`$ different names on this single length, or two opposite promised inputs there have the same profile. In the second case their common decoded bit is wrong on at least one. Every later stage preserves this failure. This argument even allows arbitrary profile strings with a bound only on the size of their actual range.

One coordinate works at every length by the slot construction. Fewer than $q$ advice choices would yield fewer than $q$ tests by hardwiring each possible advice symbol into the proposed universal program. This contradicts the preceding diagonal test, proving the advice assertion.

Interleave a second enumeration for candidate uniform lists on the $k$-bit colour word of the same type of instance. This time run the list machine once under its clock on the instance and the displayed colour circuit. Choose a colour missing from the returned words when the list size is below $q$, and any colour on format or size failure. Complete in that world by exactly the same observations argument. Only the selected colour word is attained. This proves the list lower bound. The complementary upper bound reads the tests as in [the prefix argument](calibration.md#a-sharp-list-for-a-block-of-forced-bits), with joint requests available in the oracle interface.

Every stage involves finitely many choices and finite verified records. The resulting **one** oracle per fixed $q$ meets all its uniform clock tests and all its upper guarantees simultaneously. The additional enumeration can also include the fixed-projection bit test of [the first proof](oracle.md) when $q=2$. No claim of unrelativized lower bounds, or of a free encoding of oracle gates by ordinary polynomial-size circuits, enters this construction.

## How many witnesses are needed here?

One can prescribe a common **large** odd number of witnesses for the diagonal challenges. For fixed $q$ and $k$ as above, let $h(n)$ be any computable integer function eventually larger than every polynomial in $n$ and eventually bounded by $`2^{n-k-2}`$. Require exactly $`h(n)+1`$ free positives and $h(n)$ free negatives, hence $`2h(n)+1`$ witnesses. For example, $`h(n)=2^{\lfloor\sqrt n\rfloor}`$ works for all sufficiently large $n$. The proposition is for one prescribed function at a time.

In each stage include the two effective tests

```math
2T+T^2 \lt h(n),\qquad h(n)\le 2^{n-k-2}
```

when selecting $n$. The stage exponent is already fixed, so suitable $n$ exist. No conditional record needs this extra promise. During preparation use precisely the earlier conditional existence argument for the unrestricted pair. Only at the **final completion** of a challenge does one impose the exact counts. If the retained patch has $p$ matched pairs, $u$ free positives and $v$ free negatives, then $`2p+u+v\le 2T+T^2`$. All the free vertices have the chosen colour. Add $`h(n)+1-u`$ free positives and $`h(n)-v`$ free negatives of that colour. The initial supply on each shore is at least $`2^{n-k}-1`$ and at most $p$ vertices of that colour on each shore are unavailable through matches. Thus both additions fit, and each shore has $`2^n-p-h(n)-1`$ vertices left to match. This completion changes no retained field. Every one of the $`2^q`$ readouts sees that same witness set. The oracle menu remains valid on **all** requests.

This variant defeats the smaller menus even if required to work only on these large-count challenges. It gives no such lower bound for a fixed polynomial count. In particular, even a single verification could reveal a defect that had to survive undo. There is no bound here by three on the total number of surviving defects over all probes. The [published exact-three alignment argument](https://github.com/amcnamara/research-complexity/blob/2a785879b4886536b4a8fb0e5a8c6d88a24d0985/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-060248-alignment.md#a-uniform-consequence-for-triples) uses a length-uniform labelled family and verifiable lists for exactly three answers. Its argument for eliminating logarithmic advice on that restriction and the obstruction above for an unbounded number of witnesses have different hypotheses. In the hidden-set example the verifier is unavailable even for a two-element set. That is why it alone gives no obstruction on explicit small-answer inputs.
