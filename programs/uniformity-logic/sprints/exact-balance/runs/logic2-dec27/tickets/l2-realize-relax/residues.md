# Every late clock query survives a fixed Presburger relaxation

REALIZE · [obligation](../../../../../../OBLIGATIONS.md) · [arithmetic replay](residues.py)

**Claim.** Use the [published CLOCK format](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and the [one-exception recoding](https://github.com/amcnamara/research-complexity/blob/9cc336398f368b23c8dfb307558b8d3d1aaa77ef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/clock.md). Conditional on their exact spectrum, every fixed Presburger relaxation retaining all yes instances passes **all sufficiently large scheduled sizes**, including all rejecting valid triples. Among syntactically valid triples of each word length, the lower limit of the false positive fraction is at least one third. Among the rejecting ones the fraction is eventually one.

The old [two-word argument](https://github.com/amcnamara/research-complexity/blob/b3b4de5400fc87c1ace51c64e005729749f1720b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/obstructions.md) gives infinitely many failures. The stronger conclusion uses the actual endpoint convention and unframed deadline in CLOCK. The [universal review](https://github.com/amcnamara/research-complexity/blob/094b6e5328474ac2c8a4dad5bc922814bd8c9f4c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review/review.md) uses a different example of framing. No transfer of the stronger conclusion to arbitrary encodings is assumed.

## Inputs and the direction of soundness

For a binary word $y$ of length $b$ let $j$ have binary expansion $1y$. All $`j\ge1`$ have scheduled queries. With the fixed positive compiler scale $c$ and timer exponent $d$ write

```math
 T(j)=2j+3+(j+2)^d,\qquad S(j)=2c\big(T(j)+1\big)^2 .
```

These are strictly increasing integer polynomials and preserve congruences modulo every positive integer. Under the premise, a graph meeting the profile at size $`S(j)`$ exists exactly when $y$ passes the universal test. Fix a radius at least the recoding radius and use one simple undirected subcubic graph. The nonnegative integers $`h_T`$ count unmarked **induced** closed balls without boundary data. Truncate and sum at smaller radii. Require positive total $`n=\sum_T h_T`$, zeros off the allowed list and at most one occurrence of the exceptional type. We may even require exactly one, since the orbit rule forces this in actual witnesses.

Allow any fixed Presburger formula on these counts and $n$, with finitely many integer auxiliaries, quantifiers and overlap conditions. The weak requirement here is just that **some** tuple passes at every yes size. One may conjoin the profile when the test retains genuine witnesses. If a test only retains some tuple at each yes size, require that retention after imposing the profile. A passing histogram at a rejecting size then cannot be realized. A claim about preserving specific true histograms needs stronger soundness.

Even give the test the index $j$ and allow coefficients in $`\mathbb Z[j]`$ on its unknowns. This includes supplying the time, side, area and exact size as fixed polynomials. It excludes unrestricted operations on the bits, independent variable parameters in coefficients and products of unknown counts. Substitute $`S(j)`$ and project all variables. The set of passing indices is ultimately periodic by [Bogart, Goodrick and Woods, Theorem 1.15, Property 1](https://arxiv.org/pdf/1608.08520v2#page=6). Their Property 3 also gives a selection of passing integer tuples with eventually quasi-polynomial coordinates where feasible. The theorem concerns one parameter. Ordinary fixed Presburger tests just on the size and counts also follow from [Ginsburg and Spanier, Theorem 1.3](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-s.pdf#page=5) and substitution of the clock polynomial.

## Consecutive accepting indices

Write $`u(i)=1^i0`$ and $`f(x)=u(|x|)x`$. Valid words have the form $`f(e)f(x)1^a`$ for a valid table $e$, binary payload $x$ and exponent $`a\ge0`$. The inclusive allowance is $`2^a`$ moves. A header lists state, tape, symbol and row counts in unary fields $u$. The nine-bit table

```math
 e_+=u(1)u(1)u(3)u(0)
```

starts in the accepting halt. It accepts every payload at $a=0$. As $x$ runs over all $m$-bit words including leading zeros, $y$ has length $`20+2m`$ and the indices form a consecutive block of length $`2^m`$. For any eventual period $p$, choose such a block beyond the threshold with $`2^m\ge p`$. It meets every residue. Hence the eventual part contains **every** index. This includes words of odd lengths and, for a test on all indices, malformed ones. An external syntax check may still reject malformed words. The valid-code conclusion survives it.

For an ordinary size test of period $p$, this says more. Every large integer in every residue of $`S(\mathbb Z/p\mathbb Z)`$ must pass. Conversely membership in that finite set of residues is itself a sound size filter. There is no claim that all residues of **sizes** are hit.

**Same length and deadline.** For fixed $e,m,a$ the progression of indices is $`A+2^a x`$, interpreting $x$ numerically, with $`A\equiv-1\bmod 2^a`$. Put $`g=\gcd(p,2^a)`$. When $`2^m\ge p/g`$, it covers precisely the residues $`-1\bmod g`$ modulo $p$. Division by $g$ leaves a unit step modulo $`p/g`$. This handles every odd factor and exactly the forced low bits. At word length $`b\ge22`$ choose $`a=b\bmod 2`$ and $`m=(b-22-a)/2`$. The ten-bit tables with headers $`(1,1,4,0)`$ and $`(2,1,3,0)`$ respectively accept immediately and reject at a dead end. Both realize the indicated residue set for all large $b$. Any valid word at that length has exponent of the same parity and at least $a$, so its residue is covered. This even pairs each large valid rejection with an acceptance of the same word length. Arbitrary fixed **individual** short lengths need not agree. One may delete finitely many known no sizes by a Presburger test.

## Fraction among all valid triples

Let $`L=\lfloor b/2\rfloor-1`$. For a valid table of length $`\ell\le L`$, payload lengths zero through $`L-\ell`$ are possible, with exactly one leftover unary deadline for each. Thus this table contributes $`2^{L-\ell+1}-1`$ words. After dividing the count by $`2^{L+1}`$, the contribution tends to $`2^{-\ell}`$ and never exceeds it. The valid tables are prefix-free since the header fixes the number and arity of rows and trailing bits are forbidden. Sum over tables by first cutting off a finite prefix of the convergent weight sum, then bounding the remaining tail. This works along both length parities.

The limiting weight splits into three classes.

* One state forces zero rows. Summing the products of the unary field weights gives $`(1/4)(1/2)(1/8)(1/2)=1/128`$.
* At least two states and zero rows give the same weight $`1/128`$, since the unary weights of state counts at least two sum to $`1/4`$. Every such word rejects.
* At least two states and at least one row contribute at most $`1/128`$. Their row-count weights also sum to $`1/2`$. For any fixed header the legal row strings have total weight at most one by unique field parsing.

The dead family alone therefore gives lower limiting fraction at least $`1/3`$. The initial family gives the same lower bound on the accepting fraction. All counts are of words, equivalently distinct scheduled queries, without weighting by unary size. For an explicit finite family, the ten-bit dead table above already supplies $`2^{\lfloor(b-22)/2\rfloor}`$ rejections at every $`b\ge22`$.

## Within reduction images

For a globally sound test the conclusion holds on **every** fixed reduction image past the threshold, whatever the source's yes density. For a test required to retain yes instances *only on a promised image*, both outcomes are possible even for complete sources. Keep the same fixed formula on all indices. Only its required correctness is restricted to the promise.

1. Fix a language that accepts words beginning with zero, rejects those beginning with `10` and runs the universal binary test on the suffix after `11`. Reject remaining cases. This language is $`\mathrm{NE}`$-complete by the linear prefix reduction. Use one fixed table and $`a=K(m+1)`$ for a fixed sufficiently large $K$ as in CLOCK. For every large payload length $m$, each target payload has a representative in the initial zero block of $`2^{m-1}`$ words congruent modulo $p$. Thus even a test sound only on this image passes its whole tail. At least $`2^{m-2}`$ payloads in each such length reject. The congruence preserves the very same description, length and allowance. If the periodic projection was taken only in the index, the two index values are both past the threshold.
2. Fix a prime $`p\gt3`$ not dividing $c$. Here $c$ belongs to the already fixed **universal** compiler. Define a different complete source that requires $`m\equiv0\bmod(p-1)`$ and $`x\equiv0\bmod p`$, and runs the universal test on the first framed field of $x$, ignoring padding. To encode any source word, append enough bits after its frame to make the length a multiple of $`p-1`$ and permit a final correction modulo $p$. At least $`\lceil\log_2 p\rceil`$ free low bits suffice. Length is linear and the checks fit the source class. Fix its table $e$ and choose $K$ divisible by $`p-1`$ and large enough for the time bound. Put $`B=\mathrm{value}_2(1f(e))`$. At such lengths $`2^m\equiv2^a\equiv1\bmod p`$. Appending $`1^m0`$, then $x$, then the deadline gives $`j\equiv2B+x\bmod p`$. All yes sizes therefore equal $`S(2B)`$ modulo $p$. At every large such length the payloads hit every residue. The polynomial takes distinct values at $`-2,-1`$ modulo $p$, namely zero and $`18c`$. The fixed size congruence consequently excludes infinitely many promised queries soundly. It is unsound globally.

Restricting the **soundness domain** is different from merely evaluating a globally necessary condition on those inputs. An explicit test supplied with an input-dependent Boolean advice bit is outside this argument as well.

## Easy control and verification

Replace the inner answer by the polynomial-time rule that the table is valid and starts in the accepting state. Run the same outer schedule with sufficiently large fixed timer exponent and the corresponding compiler scale. The same accepting blocks, dead tables and forcing argument survive. The binary size decision is easy by exact polynomial evaluation and binary search for the unique index, followed by parsing. Even within a fixed table one can use the easy source testing just the first input bit in place of the complete source in case 1. Thus the failure of these tests implies no unrestricted time bound.

For fixed $c,d$ a scheduled size has $`O(b+1)`$ bits and is computable in polynomial bit time. Writing the entire unary input takes at least its length. Fixed arithmetic periods and thresholds can be enormous. [The replay](residues.py) checks the pinned parser and schedule on 167,307 equal-length pairs, 3,084 larger accepting anchors and 513 fixed-table pairs over moduli one through 257. It covers both deadline parities and powers of two mixed with odd factors. The last test checks only the modular arithmetic of case 2 with a placeholder header. The parser fixtures use sample positive scales and exponents. They neither build the full compiler nor review it.
