# How much of the negative test is needed?

Keep the catalogue $A$, common start and fixed deterministic table. Consider requiring acceptance of each correct pair and rejection for each $`x\in A`$ of just the continuations in a specified set $`B_x`$ of at most $L$ wrong words. The sets are known when preparing the tape. For a Hamming radius test they are determined by $A$, $m$ and the chosen radius schedule. For additional tests the prescription is fixed before the preparation is chosen. Allowing even one arbitrary challenge after preparation recovers the original requirement.

Set $`b=1+\lceil\log_2(m+1)\rceil+\lceil\log_2(L+1)\rceil`$. A single fixed table for these tests uses

```math
O(Mb)\ \text{bits of preparation and}\ O(mb)\ \text{steps}.
```

In particular if $`\log_2(L+1)=o(m)`$, both costs beat the thresholds in the question. This includes testing against all other continuations in the catalogue. It also includes testing **all** nonzero Hamming errors of weight at most $`d=o(m)`$, even together with those cross-pairs, since for $`1\le d\le m/2`$,

```math
\log_2\left(\sum_{j=0}^{d}\binom mj\right)
\le\log_2(d+1)+d\log_2(em/d)=o(m).
```

The zero case gives no errors. Conversely if $`d/m`$ stays above any positive constant along a subsequence, apply [the lower bound](lower.md) on that subsequence. Thus sublinear radius is the exact condition for simultaneously achieving $`o(mM)`$ preparation and $`o(m^2)`$ time on **all** catalogues for this relaxation. A restriction on the *number of accepted continuations* instead of on the number tested goes in the other direction, as shown by (7) there.

## A small modulus for the specified comparisons

Interpret strings of equal length as binary integers. For $J$ pairs of distinct words of length $m$, multiply all the absolute differences into $`D\ge1`$. There is an integer between two and $`4(mJ+1)`$ inclusive that divides none of the differences. Indeed, write $`n=4(mJ+1)`$. Each binomial coefficient in row $n$ divides the least common multiple of one through $n$, since the exponent of a prime in the coefficient gets at most one from each prime power up to $n$ by the factorial valuation formula. The largest coefficient is at least $`2^n/(n+1)\gt 2^{mJ}\ge D`$. If every candidate divided $D$, their least common multiple would also divide it. A nondivisor of the product suffices.

This is the [earlier common modulus argument](../tape-window-local/proof.md#a-common-modulus) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154` applied to two different lists of comparisons. See also [Prezza, Definition 4 and Lemma 4 proof](https://arxiv.org/pdf/1803.01723v2#page=8) for related collision counting on equal-length substrings. Choose the following off line.

* Separate all pairs of distinct prefixes of $A$ by one modulus $u$. Their residues are distinct keys of width $`a=O(1+\log m)`$ since $`J=\binom M2`$.
* Separate each $`P_m(x)`$ from every member of $`B_x`$ with a common modulus $v$. This list has $`J\le ML`$, so $v$ and the expected residues have width $`O(b)`$.

Use a header with $m$, $u$, a counter and scratch space. Give each row the key for $x$, then $v$ and the expected residue of $`P_m(x)`$ modulo $v$. Repeat the modulus so no long operand has to travel to the chosen row. Include delimiters, end flags and padding in the stated cost. Each small or large field can use unary width with fixed markers and a spare high digit for doubling. A fixed-size binary code for logical symbols represents the description from zero. Scratch marks during computation use a fixed alphabet.

## What moves on the tape

With the real input head paused as needed, compute the key of the first $m$ digits in the header. Decrement the counter once per digit. For each residue update from $r$ with digit $e$, form $`2r+e`$ in little-endian scratch by a sweep with one carried digit. Subtract the modulus with a borrow on a second track. Choose the original doubled value with the digit added if there is a final borrow, and the difference otherwise. This takes a constant number of passes over the field since the new integer is less than twice the modulus. The counter, key and delimiters all fit $`O(a)`$ cells by taking $a$ at least the width of $m$ plus a constant.

At the start of the continuation, keep the input still. Shift **only** an $a$-digit key register through the description on a spare track, leaving the description stationary. A one-cell shift uses a buffered digit and delimiter flags and costs $`O(a)`$ steps. Inspect each row start and compare its key by a pass when aligned. This costs $`O(aMb)`$ in all. For a promised input exactly one row matches. Drain and reject if no row matches. At a matching row compute the continuation residue **there**, with full passes of length $`O(b)`$ per digit and the chosen row's local modulus. Compare to the stored target and finish once at the marker. A local counter can check the second length as well by including $m$ in the row.

The head never needs to transport a large residue across all the other rows. Charging the prefix, selection and continuation gives $`O(ma+aMb+mb)=O(mb)`$ since $`M=\lfloor m^{1/3}\rfloor`$. The chosen prefix key identifies its own target under the promise. The modulus separates every specified wrong continuation. An unpromised prefix may have the same key or an unspecified wrong suffix may share the expected residue. No global rejection guarantee is asserted.
