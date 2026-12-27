# Independent choices can close a sampled supply

Fix any $M$ distinct words $Y$ of length $`N\ge1`$. Define

```math
h=\lceil\log_2 M\rceil,\qquad p=\lceil\log_2(N+1)\rceil,\qquad
s=1+h+p,\qquad D=\lceil N/s\rceil .
```

One fixed table, given only $`N,h`$ and otherwise blank work cells, can spend

```math
b=\min\{2h+6,\ h+\lceil(\log_2 D)/2\rceil+3\}
\quad\text{private fair bits per word},\qquad
T=O(Ns)\quad\text{steps}. \qquad (1)
```

All branches accept. Use one independently drawn history per word. With probability at least $`1-1/128\gt0.99`$, **every** legal assembly, including iterative use of earlier assemblies, gives an entire supplied history. The catalogue is fixed before sampling. The bound is uniform in the choice of this catalogue.

## Model and order of quantifiers

Use the [timed experiment](../tape-window-local/proof.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`. Both heads start at zero. One unit-speed head on a semi-infinite binary work tape reads and writes only the scanned cell. The one-way input permits stays and has a persistent end marker. Use one fixed initial state. Only the state and the two observed symbols govern local transitions, with one fresh fair choice at designated steps. A choice is part of the step record. The parameter string is self-delimiting binary, contiguous from zero, independent of $Y$ at fixed $`N,h`$. There is no other initialization. Charge all steps including layout, drawing choices, pauses and the final decision after reaching the marker. Paths have a common duration on all inputs of length $N$ for these parameters.

A replay chooses supplying steps at their actual absolute times, including the observed symbols and any coin values. It must execute legally on one input from the common start. At a change of donor the two public ports agree with the supplied reference, including state, time, head positions and exposed input symbol. On consecutive visits to a work cell by different donors the transferred bit must occur there on the reference at a cut after the first step through just before the next visit. The reference can change between batches. Only the final list of scans below needs a common reference. It is one batch entirely on the end marker. There is no bound on donor changes. Earlier links, including links into that batch, can even be left unrestricted subject to legal replay.

## A deterministic implication on the sampled paths

Hold a permanent copy of the random string $u$ and copy the whole input $x$ without alteration. Finish computing a binary string $`C(u,x)`$ which includes $u$. From then through the last scan preserve all three strings in their physical cells. For each position of $C$ in order, make a full measured scan of the input copy and $u$, carrying that position's digit in control throughout the scan, including all microsteps. Use disjoint states for the two tags. All runs have the same schedule, times and positions, including the measured visits. The finite implementation is below.

**Claim.** It suffices that the strings $C$ on the sampled histories be pairwise distinct.

Consider a legal assembly. Its own choices determine a string $u$, and the common schedule and actual reads give an input $x$ of length $N$. Once $`u,x`$ are fixed, every step from the very start is determined. The replay therefore has its correctly computed $`C(u,x)`$, even if it has mixed bits from different sources during generation or copying.

* If this string differs from the reference's string, choose a differing digit. At every internal cut of its measured scan the replay's tag disagrees with the reference. The control rule forces one donor for the entire scan. Its reads give exactly the replay's $u$ and $x$.
* If the strings agree, $u$ agrees with the reference. Suppose the input differs. Choose a physical bit of the input copy at which they differ. From its first measured read through its last, the replay and the reference preserve their respective different values. Every switch between consecutive visits there is forbidden by the cell rule. Include all intervening visits from fetches, turns, returns and the binary simulation. One donor therefore supplies the marked observations at **all** the measured scans, possibly interrupted by other donors elsewhere. Its tags give exactly the replay's $C$. By distinctness **within the supply** it must be the reference, whose read at this cell is wrong. This is impossible.

Both cases give a supplied word and its **same entire choice string**. In particular the replay agrees on early writes, the generated bits themselves, all stalls and the final answer. No conditions on a fictitious transfer after the last visit are used. A fresh assembly using earlier results thus still has only original histories available. This proves closure for all finite iterations, also on any subsupply. The proof requires no injectivity against unsupplied words.

## Two choices of the string

For the first term in (1), use $`C(u,x)=u`$. For two distinct supplied words the probability of equal strings is $`2^{-b}`$. A union bound over unordered pairs gives failure probability at most $`M^2/2^{b+1}\le1/128`$. This alone gives an upper bound independent of $N$ on coin use. A singleton needs no choices.

For the second term, take the least $`d=2\cdot3^j\ge\max\{s,b\}`$, so $`d=O(s)`$. Work over a field of size $`2^d`$ in a fixed binary polynomial basis. Split the input into $`m=\lceil N/d\rceil\le D`$ consecutive blocks of $d$ bits, padding the final one with trailing zeros. Read the blocks as successive coefficients from highest to lowest of a polynomial $`P_x`$ of degree less than $m$. The binary string $u$ embeds injectively into this field by zero extension. Use

```math
C(u,x)=(u,P_x(u)).
```

Polynomial evaluation for equality is standard. See [Pitassi, CS 2429, Lecture 1, Example 5, pp. 3–4](https://www.cs.columbia.edu/~toni/Courses/CC2022/Lectures/lecture1.pdf#page=4) for the protocol sending a single point and value. Here each path samples its **own** point, and only collisions in the supply matter.

For distinct words the difference polynomial is nonzero and has at most $`m-1`$ roots. Two independently drawn strings collide only when the two draws are the **same** root. Each candidate root costs probability $`2^{-2b}`$ for this pair. Thus

```math
\Pr[\text{some collision}]
\le \binom{M}{2}\frac{m-1}{2^{2b}}
\le \frac{M^2 D}{2^{2b+1}}
\le \frac{1}{128}. \qquad (2)
```

The same choice bits both identify a path and select the evaluation point. Only the second term uses arithmetic on the input. The gain in (2) uses one final fingerprint for the full word and both directions of the scan proof. There is no union over prefix lengths. Take the cheaper branch of (1), determined entirely by $`N,h`$.

## Realizing the scans and the evaluation

Here are details to enforce uniformity, binary cells and elapsed time. The table has no access to an arithmetic instruction on a variable width word.

**Field.** Put $`a=3^j`$. Use the quotient of binary polynomials by

```math
Z^{2a}+Z^a+1.
```

Indeed a root in the algebraic closure satisfies $`z^{3a}=1`$ and $`z^a\ne1`$, by factoring $`Z^{3a}-1`$ and substituting. Its order is $`3^{j+1}`$. The order of two modulo this number is $`2\cdot3^j`$. Indeed, the exponent is even by reduction modulo three. For positive $r$ the power of three in $`4^r-1`$ has exponent $`1+v_3(r)`$. For $r$ prime to three expand $`(1+3)^r`$ modulo nine. Cubing a number congruent to one modulo three increases the valuation of its difference from one by exactly one, by the binomial expansion. Thus repeated squaring of the root gives $d$ distinct roots of its minimal polynomial over the two-element field. The displayed polynomial has degree $d$ and is irreducible. In this representation multiplication by $Z$ shifts digits up one position and, on overflow, toggles positions zero and $a$.

**Parameters and layout.** Use a fixed number of binary tracks. Encode a logical cell by a constant number of consecutive physical bits. In the header track use a unary width followed by zero and that many binary digits for each of $`N,h`$ in turn, using one binary digit for zero. The other tracks are initially zero. This specifies a fixed physical binary format including spaces. Set a permanent origin flag. Reading the header and laying out registers, flags and delimiters of total span $`O(s)`$ costs $`O(s^2)`$ steps. For instance, produce $h$ unary marks by decrementing the copied binary value with fixed-width passes and moving a frontier one place at each repetition. The widths in the header and the marks now give $p$ and $s$. The least nonnegative integer $c$ with $`s\,4^c\ge N`$ gives $`\lceil(\log_2 D)/2\rceil`$. Determine it by shifts and comparisons. Use addition, comparison and tripling starting at two to obtain the lengths in (1) and the field width if used. Each arithmetic pass including carry takes linear time in the span. Expanding or copying a unary length takes at most linearly many such passes. The number of length registers is constant, and all lengths fit constant multiples of $s$. The schedule here may depend on the parameters.

While keeping the input paused, write the $b$ choices to consecutive positions of a permanent track at the left, one fresh choice per designated local transition. There are no other choices. Make a separate working copy if needed. A second permanent track receives input bits once in order, starting at the left, with validity and end flags. Leave the permanent bits in place. For the simple choice of $C$ this takes a single outward scan and a return after drawing the bits.

**Evaluation while copying.** For the field branch keep a moving interval of width $`O(d)`$ with aligned tracks for the evaluation point, the current value (initially zero), flags and scratch space. Its left edge is at the start of the current block. Copy the next block from the real input with one advance per bit and append the padding on seeing the end marker. Check also for the marker after the last bit of a full block. Multiply the current value by the evaluation point, then add the block by coordinatewise exclusive or. This is Horner evaluation. Use $d$ rounds in the multiplication. Accumulate the appropriate multiples of the current value for successive digits of the point, shifting and reducing that multiplicand by the rule above. Each round uses a constant number of full passes for the flagged digit, conditional additions, high bit, shift, toggles and flag advance. All operations take the same time for either digit value. The block costs $`O(d^2)`$ steps.

Between blocks shift just the movable tracks $d$ positions to the right. A one-position shift from the trailing edge uses a buffered symbol in control, translating both delimiters. Maintain a unary counter or flags within the moving interval for the distance still needed. These shifts cost $`O(d^2)`$ per block. Return the last value to the left by one-position shifts back to the origin flag. The stationary input and seed tracks survive all of these movements. Total time so far is

```math
O(s^2 + m d^2 + N d)=O(Ns)
```

since $`s=O(N)`$ and $`d=O(s)`$.

**Measured visits.** With the input at the marker, fetch each digit of $C$ in turn using a flag at the left register, then scan from the origin across the full span of the two permanent copies, including their first and last bits. A common end flag can be set at the farther of the two endpoints on a preliminary pass. Retain the tag from before the first observation through the final observation. Return for the next digit. The number of scans is $`O(s)`$ and each costs $`O(N+s)`$. Finish with a single accepting decision. For a singleton one can simply copy to the marker and accept.

To implement each logical visit, collect the bounded block in control, apply the local rule, then write back on fixed passes and move to the next block's beginning, staying within the semi-infinite tape. Advance the input only at the end of the simulation of an advancing step. Read-only physical bits are always rewritten unchanged, even while changing neighboring tracks. Duplicate the finite states for both measured tags. Keep travel and pauses independent of private digits and input data, padding local operations as needed. The only input-dependent boundary test is for the marker, whose time is fixed at this length. Thus each indicated measurement contains actual tagged reads of the same physical cells at the same times on every path. All work, including drawing, storing and repeatedly using the private bits, is charged.
