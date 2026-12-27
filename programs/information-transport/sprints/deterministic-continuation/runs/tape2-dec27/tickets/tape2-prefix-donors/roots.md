# Genuine negatives meeting the count to first order

The [filtered crossing bound](cover.md) for $K$ separate references is sharp to leading order on typical pairs. In particular it leaves exponentially many possible **single** common negatives. Their changes are in the masked field, and each separate positive reference hides exactly one class of locations from its assigned indices.

## Claim and quantifiers

Keep the [machine and packets](packets.md), including fixed $J$, $r=K/J$, index field degree $`\ell`$, low block length $`h=2r\ell`$ and chosen candidate $Q$. Let

```math
d_* = B-m-q^2,\qquad
\lambda=\frac{J-1}{J}.
```

Thus $`d_*\ge7\epsilon B/8`$. For every sufficiently small fixed $`\gamma\gt0`$ and all large dimensions, off mass $`2^{-\Omega(B)}`$ of uniform pairs $`(U,u)`$, the following holds simultaneously for all $`A,\beta`$. There are at least

```math
2^{d_*/\lambda-\gamma B}
\qquad (9)
```

different prefixes within $O(RB)$ edits of the original. Each excludes **all** YES completions. For every one, on every unchanged matching suffix, some genuine YES on that suffix supplies the entire same sequence of emitted packets, even with their physical positions, and the same [initial comparison data](screen.md#domain-and-observations). Every indexed comparison can be made to fail. Only $J$ different reference prefixes are needed for all $K$ columns on any one example. All the prefix reads are within the linear price of the machine.

This lower count uses a typical payload as well as a typical seed. The upper obstruction and the original-screen examples have separate uniform statements over **all** payloads. The coefficient in (9) refers to a fixed sufficiently large constant in the edit radius. The matching assertion concerns the specified partial observations. It leaves the other crossing states and the unrestricted final verification free to distinguish the words.

## One class hidden per column

Begin with $`v_0`$ from [the spare-capacity construction](screen.md#two-estimates-on-actual-gates). Retain the original $U,u,\beta,A$. Use a common one-bit template defect at each of the $K$ second-half marker positions from [the dispersed example](screen.md#dispersing-the-failures), independent of the data below. That is, change the first $p$ value on every live copy in each such row. It costs $O(nK)$ gates and makes a failure inevitable if that part of the comparison is reached. Take these positions far from the mask probes. They are disclosed on every run.

Partition the $K$ indices into $J$ classes $C$ of size $r$. For each class form the monic polynomial over the machine's evaluation field

```math
P_C(t)=\prod_{i\in C}(t-\alpha_i).
\qquad (10)
```

Choose the same number $b$ of distinct $Z$ values per class in the second-half field, $y=0$. Put those for $C$ well inside an indexed range whose index lies **outside** $C$. Each range has $`\Theta(D/(BK))`$ values, so $b=O(K)$ and separations of more than $4n$ whole rows even between classes are possible. Keep clear of all endpoint overlaps, first field rows, probes and raw reserves. This choice may use the known source and schedule. It is never advice to the machine.

The parameter recovery and chosen $Q$ are unchanged by these edits. The unmasked field is untouched, and the mask probes are intact. Use any low argument $`x_*`$ with at least one one in its row of the chosen seed. Such an argument exists unless $U$ is identically zero, which costs $`2^{-q^2}`$ in the exception. In every $`Q^2`$ batch, leave that argument untouched. This guarantees a nonzero template at every selected $Z$.

For each selected row, each $`Q^2`$ batch of the $p$ word, each aligned $h$-block of second coordinates and every $`x\ne x_*`$, take an independent free field symbol $a$. Use precisely the machine's low-coordinate permutation at this location. In the resulting order XOR into the first $r+1$ coefficients the coefficients of $`aP_C`$. Keep the last $r-1$ unchanged. Undo the permutation. Repeat this same edited $p$ word for every live $X$ and every duplicate and scratch setting in this row. At inactive $X$ retain zero. No other field position is changed.

Each scalar can be read back from the difference at the leading coefficient. Thus one selected $Z$ carries

```math
b_1 = \frac{P_0}{Q^2}\frac{Q}{h}(Q-1)\ell
=\frac{P_0}{2r}(1-1/Q)=\Theta(B/K)
```

independent bits. The whole modification has $`H_*=J b b_1`$ free bits. Choose $b$ largest with

```math
H_* \le d_*/\lambda-\gamma B/2 .
\qquad (11)
```

The rounding loss is $`J b_1=o(B)`$. For large dimensions $b=\Theta(K)$. At most $`16 J b K^2 P_0=O(K^3B)=o(RB)`$ additional field positions are used. The simplification of the adjustment consumes $O(RB)$ positions and is included in the radius.

## Matching actual observations

For an index $`i\in C`$ restore the original unmodified field at just the $b$ rows of class $C$. Use this as the reference prefix, retaining **every other change**, including the simplified adjustment. On those restored rows all differences in the first evaluation are $`aP_C(\alpha_i)=0`$ and the second evaluation never changed. Every nominal frame affected there was clear. Its structural tests pass because every modified live word is nonzero and identical in its copies. The two possible halves of a true template are identical, so dictionary codes, occupancy and strip sizes are unchanged. This also keeps the physical address of every emission fixed. All other field flags and literal neighborhoods agree since distinct selected rows are separated. The metadata and contents of all raw reserves, candidate seed arrays, mask probes and nonfield data agree.

By construction the parent's indexed field range and overlap for $i$ omit all restored rows. Distant tests have identical inputs and all first-half probes agree. The earlier unselected data tracks, including those outside the assigned range during a metadata scan, need not agree. This proves matching of the actual filtered lists on **all** edges and of the test data, including any prefix of the comparison ending at the first failure. In general it does not match the full state sequence on a crossing. In particular the existence of these references does not force the machine to run the same unrestricted verification on them.

## Cost of a reference circuit

There are $`\lambda H_*`$ free bits left. They can be used at cost $`\lambda H_*/L+o(S)`$ gates in addition to (1) of [the original-screen calculation](screen.md#two-estimates-on-actual-gates). Here is why evaluation of the scalar multiplier does not multiply the leading cost by $`\ell`$.

* Use $`\ell`$ parallel bit lookups for the symbol $a$, indexed by chosen $Z$, batch, high block ordinal and $x$. Include a dummy zero for $`x_*`$. For each $Z$ the low address space per lookup is a power of two $`P_0/(2r\ell)`$ and is much larger than $L^2$. It is divisible by $`w_0=2^{\lceil\log_2 L^2\rceil}`$. Decode chosen $Z$ values by $O(nK)$ gates, and other high and low address bits by shared prefix trees.
* With $`v_1=L-4\lceil\log_2 L\rceil`$, make the subset ORs on groups of at most $`v_1`$ low indicators once. The dictionary costs $`O(\lceil w_0/v_1\rceil 2^{v_1}+w_0)=o(S)`$. Across all the lookups there are $`F=\lambda H_*Q/(Q-1)`$ bits including dummy positions. High row selection and combining chosen outputs costs at most $`(F/w_0)(\lceil w_0/v_1\rceil+O(1))+O(nK+\ell)=\lambda H_*/L+o(S)`$. Each high row selects one group OR per group by wiring. Use a single AND for the decoded row and combine these terms by a binary OR tree per output. All $`\ell`$ output wires are now simultaneously available.
* Recover the coefficient address by the same low XOR offsets as the test. For each of the fixed $J$ polynomials, store the $r+1$ constant coefficients directly in a multiplexer costing $`O(K\,\mathrm{poly}(n))=o(S)`$ gates. Route the one for the requested class and coefficient, using zero in the untouched part. Multiply by $a$ with polynomial in $n$ gates and select one bit. Add that bit by XOR to the original computed field entry at the indicated masked positions. The base field entry still uses the original $q,U$, even if another equivalent $Q$ was selected for locating the differences. The address translations for $Q$ require no extra lookup of its seed.

With the guard and markers the total is at most

```math
\frac{m+q^2+\lambda H_*}{L}+o(S)
\le (1-\lambda\gamma/2)S+o(S)\lt S .
```

The reference is a whole-domain YES on **each** original matching suffix. Restoring a class selects the reference, while the common candidate prefix was chosen just once.

## Genuine exclusions for the common prefix

The untouched first-half field and first-half payload in the prefix contain literal copies of $U$ and $u$. Count YES words with these two literal arrays fixed, allowing every other bit arbitrary. By the same counting argument as [bound (8)](cover.md#original-seed-and-payload-quantifiers), except on pair mass $`2^{-\xi B}`$, at most $`2^{d_*+\xi B+O(S)}`$ are possible for any fixed $`\xi\gt0`$. This uses the prescribed **literal** positions, irrespective of parameter recovery by a proposed extension. The exception is uniform in $A,\beta$.

Choose $`\gamma,\xi`$ small enough that $`\gamma+\xi\lt7\epsilon/(8(J-1))`$. The right side of (11) exceeds $`d_*+\xi B`$ by a linear margin. Delete all candidate prefixes with a YES extension. At most the preceding number are lost from $`2^{H_*}`$, leaving (9). One can also delete every assignment with an entirely zero class, losing at most $`J2^{\lambda H_*}`$. Then the $J$ reference prefixes are distinct. In particular on each column at least one of the other classes is fully detected where its scalar is nonzero. The original guarded reference alone cannot give those observations.

This proves sharpness of the **count**, with an arbitrarily small fixed loss times $B$ in the exponent, using (8) for the other direction. It does not turn the count into a universal supply of references for arbitrary pre-cut encodings. In particular the adjustment was changed on purpose. An arbitrary machine capped only on the original histories could do expensive preparation on that change.
