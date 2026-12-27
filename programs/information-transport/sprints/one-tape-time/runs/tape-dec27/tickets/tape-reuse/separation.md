# Equal cut matrices, different work-head travel

**Candidate for the reuse obligation.** There are two explicit binary languages with the following properties on the [specified machine](motion.md).

* For every fixed header and admissible length, every data-cut matrix agrees up to its own row and column permutations. Even the layered graphs of residuals agree after erasing the bit labels on the edges. This preserves the number of nonempty residuals reachable over **every** interval from corresponding live prefixes.
* The [alternating language](alternation.md) takes linear time. For the other language, already at three blocks, every exact deterministic decider needs $`\Omega(N^2)`$ work-head moves on all but a $`2^{-\Omega(N)}`$ fraction of legal words, for all sufficiently large block lengths. The same fraction bound holds after fixing a specified long prefix to **any** of its allowed values, counting only subsequent motion.
* Complementing both languages preserves the matrix comparison and the deterministic gap. The harder complement admits a nondeterministic $`O(N\,\mathrm{polylog}(N+2))`$ time check with one final bit.

These are statements about **individual cuts with independently permutable indices** and about **unlabelled** graphs. A machine reading the bits in order must implement the correctly labelled transitions.

## Change a single block

Use the same header $`1^m0`$ and $`k\ge3`$ alternating blocks, numbered from one. Only the second block changes. Split $`x=fu`$ into $`m-t`$ and $`t`$ bits. Let $`C(u)=uP(u)`$ be a systematic binary code of length $`L\le m`$ with $`t=\Omega(m)`$ and minimum distance $`\Omega(m)`$. An explicit choice follows below. Put

```math
B(fu)=(f\oplus(0^{m-L}P(u)))\,u .
```

The second block becomes the reversal of $`B(x)`$. The other blocks are unchanged. The map $`B`$ is its own inverse, so even the uniform distribution on each individual complete block stays uniform. On the short lengths $`m\lt4`$ take the identity. As before, reject malformed words.

At a fixed length and header the legal words in each language pair by $`x`$. Two live prefixes at the same cut coincide in the first language exactly when the paired prefixes coincide in the second. Up to the end of block one this is literal equality, and afterwards equality requires the same $`x`$. The same assertion holds for suffixes, using the unchanged last block. Thus pairing the live rows and columns gives the matrix isomorphism, with the remaining zero rows and columns paired arbitrarily.

For the graph assertion, identify prefixes having the same accepting suffix set, separately at each depth. The column bijection preserves equality of these sets. Every live prefix has a live extension to a full word, so pairing those words preserves all live edges. The only changed bit labels occur in the second block, where each live prefix already fixes $`x`$ and has exactly one live child. The dead edges and sink, where present, therefore match with multiplicity as well. Complementation replaces each row by its set complement at that depth and preserves row equality. The full graphs still match, exchanging terminal labels.

## The cost starts after the common prefix

Take $`k=3`$ and fix $`1^m0f`$. The first zero and total length force the same parameters for every suffix tested. The full set of legal suffixes has $`2^t`$ members of length $`n=2m+t`$. Varying $`u`$ changes the second block at exactly the Hamming distance of the corresponding codewords, since the mask $`f`$ is fixed. Hence this whole answer set has linear log cardinality and linear distance. The [motion bound](motion.md) applies at the first entry to $`u`$, even with arbitrary work already done for $`f`$. Its constants do not depend on $`f`$. Averaging the exceptional fraction over equal-sized prefix classes proves the unconditional fraction bound on legal words for each $`m`$ with $`N=4m+1`$.

For the same prefix on the alternating language, group the three occurrences of each unfixed bit together and keep all fixed coordinates as singletons. The whole residual is a box of part size at most three. Thus $`D_h=0`$ for $`h\ge3`$ with **any** law there. For $`h\le2`$ in [equation (1)](motion.md), the snapshots in the bound alone cost at least $`\lfloor n/2\rfloor\ge t`$ bits. No choice of these parameters falsely forces a superlinear charge on the control.

One can specify the physical event more precisely. Use $`w,c`$ linear in $`n`$ as in the [counting proof](motion.md). The same record count covers every word admitting **any** shift with at most $`c`$ crossings, even if total travel is high. Choose one qualifying shift per word. Outside the exponentially small exceptional set, every shift incurs more than $`c`$ crossings on the **same run**. These are disjoint sets of unit moves across offsets.

The motion can all be delayed in the sense that a decider may copy its input to blank cells with one step per bit and then do the entire decision at the end marker. A demand for superlinear travel strictly before the marker would therefore fail. Also, restricting to a subfamily formed by fixing some early bits of $`u`$ is legitimate when the common entry is moved past those bits. Up to half of $`u`$ can be fixed this way while retaining linear distance and linear log cardinality in the remaining length.

## An explicit code and its distance

This is the [Justesen construction](https://doi.org/10.1109/TIT.1972.1054893) with all field points, including zero, and the coordinates rearranged systematically. The [CSLib description](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Data/Code/Justesen.html) gives the corresponding nonzero-point lemma `le_minDist_justesenCode`. Here is the calculation for the precise variant used.

For $`m\ge4`$ choose the largest $`b\ge1`$ with $`L=2b2^b\le m`$. Write $`Q=2^b`$, $`r=Q/2`$ and $`t=rb=L/4`$. Successive lengths grow by a factor at most four, so $`L>m/4`$. Use the binary polynomial basis over the field of $`Q`$ elements, taking the first monic irreducible of degree $`b`$ ordered by its lower coefficient bits as a binary integer. List elements by increasing binary value with the constant coefficient least significant. Represent each element by $`b`$ bits, most significant first.

Read $`u`$ as the first $`r`$ values of the unique polynomial $`p`$ of degree less than $`r`$ interpolating them at the first $`r`$ points. Use the following concatenation in field order.

```math
C(u) = (p(a))_{a\in\mathbb F_Q}\ \Vert\ (a p(a))_{a\in\mathbb F_Q}.
```

For distinct inputs the polynomial difference $`d`$ is nonzero at more than $`Q/2`$ points. There the pairs $`(d(a),a d(a))`$ are distinct, since one can recover $`a`$ from the pair. Among all pairs of total binary length $`2b`$, the number of weight at most $`b/8`$ is at most

```math
\sum_{j\le b/8}\binom{2b}{j}
\le 4^{b/8}(1+1/4)^{2b}=o(2^b).
```

The base $`2^{1/4}(5/4)^2`$ is below two. Eventually at least $`Q/4`$ pairs have weight greater than $`b/8`$. This gives distance at least $`Qb/32=L/64`$. Only standard finite-field facts enter this proof.

## The nondeterministic control

For the complement a path can guess **one** violated equation. For example, keep the same first two blocks and corrupt one bit of the third. In the check below, two different corrupted positions require different copy guesses before the first block is read. No clock, random bits or queries are supplied. A deterministic complement decider has one configuration after the fixed prefix and every rejecting run certifies membership in the original language. With nondeterminism, a rejecting path can coexist with an accepting path. Mixing rejecting paths therefore loses the soundness needed for the distance argument.

Check format by counting the header and block lengths, keeping parity and the count saturated at three. A malformed word has an accepting branch. To witness a bad copy in block three or later, guess one first-block position, store its bit and test that position in all later required directions. For block two interpret its bits in reverse index order as $`Fv`$ with the same split as $`fu`$. A guessed position witnesses $`u\ne v`$ or a nonzero padding position of $`f\oplus F`$. For short lengths just check the original reversal.

For the remaining comparison, concatenate $`u`$ and the unpadded part of $`f\oplus F`$. Regard these $`L`$ bits as two arrays $`V,Z`$ indexed by field points. They give the intended codeword exactly when

```math
Z_a=aV_a\quad(a\in\mathbb F_Q),\qquad
\sum_{a\in\mathbb F_Q}a^j V_a=0\quad(0\le j\lt r).
```

Use $`a^0=1`$ also at zero. The moment sums vanish on polynomials of degree below $`r`$ because the powers summed over the field have degrees at most $`Q-2`$. The constant power sums to zero in characteristic two. For a positive exponent below $`Q-1`$, multiplication by a nonzero element whose power is different from one shows the same by permuting the field. Such an element exists by the root bound. Conversely the $`r`$ moment equations are independent by the Vandermonde matrix on the first $`r`$ points. Their common kernel has dimension $`Q-r=r`$ and therefore is exactly the evaluation space.

Guess an equation type and one index before the first data bit. Each check is binary-linear, so $`f`$ and $`F`$ contribute separately, even in opposite read orders. For each contributing bit, compute its known field basis vector times the indicated coefficient and add it to one accumulator. Compare with zero at the end. All counters, coefficients and indices fit in $`\mathrm{polylog}(N+2)`$ cells. Binary arithmetic, polynomial remainders, and powering by repeated squaring of field elements cost polynomial time in that storage bound on a single tape. The uniform choice of modulus costs at most $`Q`$ trials. For each candidate check by polynomial gcd against $`X^{2^j}-X`$ modulo the candidate for $`1\le j\le\lfloor b/2\rfloor`$. Every reducible candidate has a factor of degree at most $`b/2`$, and an irreducible of degree $`d`$ divides this polynomial precisely for positive multiples $`j`$ of $`d`$ by the [finite-field factorization theorem](https://www.iitg.ac.in/rupam/MA222/Lecture-36.pdf#page=3). Successive squaring and gcd take polynomial time in $`b`$. This preprocessing is charged with input paused, and $`Q\le m`$. On every branch consume the input and answer once. This proves the stated time bound including the header and invalid words.

For the changed language itself, the **total** movement argument survives nondeterminism. Start at the empty prefix, put the uniform law on the legal words with fixed header and fixed $`f`$ and take $`h`$ below their distance. The intersection of any box in the full language with these fixed coordinates is still a box after restriction. It contains at most one such word. Thus the log mass bound is at least $`t`$ and [equation (1)](motion.md) applies even to the existence of a fast accepting path. This argument charges movement **including** prefix processing. It gives no common post-prefix configuration in that model. The complement control above identifies the exact polarity on which determinism matters.

## A sharp test of the sparse ceiling

The same code tests how much the [global record estimate](motion.md) can certify even in the best case. Let $`a`$ be a positive integer tending to infinity, $`n\ge16a`$ and $`\lambda=\log_2(1+n/a)=o(a)`$. Restrict to one application of equation (1) that gives a strict upper bound below one for the fast mass. For a catalogue of $`2^a`$ words, equation (2) bounds the motion threshold on either side by $`a^2/\lambda`$.

**This scale is attainable up to constants** on some positive catalogues, with constants depending on the machine. Choose the smallest $`b`$ with $`t=b2^{b-1}\ge a`$. Then $`t\le4a`$. Vary $`a`$ information bits and pad to $`t`$ with zeros. Repeat the resulting $`L=4t`$ bit codeword $`\lfloor n/L\rfloor`$ times, then pad to $`n`$ with zeros. For all large $`a`$, distinct words differ on at least $`n/128`$ positions because complete copies occupy at least half the output. For uniform positives and $`h=\lfloor n/256\rfloor`$, we have $`D_h=a`$ and $`s=\lfloor n/h\rfloor\le512`$.

Take the notation of (1), with $`q`$ the normalized state count and $`g`$ the alphabet size. For a small fixed $`0<\eta<1`$, set $`w=\lfloor\eta a\rfloor`$, $`c=\lfloor\eta a/\lambda\rfloor`$. Eventually $`\eta a/\lambda\le r=c+s\le2\eta a/\lambda`$. Therefore

```math
\begin{aligned}
\log_2 U
&\le O(\log a)+512\eta a\log_2 g
  +r\log_2(15qe(1+n/r))\\[0pt]
&\le O(\log a)+512\eta a\log_2 g
  +2\eta a\left(1+\frac{\log_2(15qe\lambda/\eta)}{\lambda}\right).
\end{aligned}
```

Since $`\lambda\ge1`$, the coefficient of $`a`$ can be made less than $`1/2`$ uniformly in $`\lambda`$ by decreasing $`\eta`$. Thus equation (1) excludes all but an exponentially small fraction in $`a`$ below a threshold $`wc=\Theta(a^2/\lambda)`$. This matches a ceiling for one counting inequality. It supplies neither a matching machine upper bound nor a hard catalogue for the target decision problem. If $`a^2/\lambda`$ is sublinear in $`n`$, the move charge alone need not improve the cost of scanning the input.

## Interpretation

[Maass, Transactions AMS 292 (1985), Theorems 2.1 and 4.1](https://igi-web.tugraz.at/PDF/25.pdf#page=18) already proves a stronger time-class separation using polydromes and a linear-time guess of a reason for nonmembership. The comparison here concerns matching every cut, the labelled transitions that distinguish the languages, and a movement bound after each allowed common prefix on a specified distribution. No general class separation or priority claim is intended. The hard slice has exponential cardinality in its input length. [Equation (2)](motion.md) explains why its proof gives no comparable gain for sparse positive catalogues.
