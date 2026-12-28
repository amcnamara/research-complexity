# Producing and recovering the coded tuple

SYNTH · [Bracket lemma](bracket.md) · [Finite proofs](Decode.lean) · [Encoder and decoder](codec.py)

## Layout inside a table

Write $`N=2^n`$, with $`n\ge1`$, and use offsets $`0,\ldots,N-1`$ as labels. Fix an integer cap $`1\le K\le N`$ and a proposed size $`1\le t\le K`$. Take $`W=4N`$ and assume $`(Kn)^2=o(N)`$. The [bracket argument](bracket.md#why-an-ambiguous-marker-is-safe) uses the first $`W/2`$ positions as markers. Reserve the remaining $`W/2`$ for data.

Take the first prime $`q\gt 4Kn`$. Then $`q\le8Kn`$ by Bertrand's theorem. Put $`Q=2^{\lceil\log_2 q\rceil}`$ and $`R=\lfloor W/(2qQ)\rfloor`$. Eventually $`qQ\le W/2`$ and

```math
W/4\le RqQ\le W/2 .
\qquad (1)
```

Represent the sorted tuple by $`m=tn`$ bits, using exactly $n$ bits per offset, low bit first. These bits in order are the ascending coefficients, including zeros, of a polynomial $P$ of degree less than $m$ over the prime field of order $q$. This map is injective at the specified size.

Use $R$ whole copies of a block of $qQ$ bits, then zeros. Position $`xQ+b`$ in a copy, for $`0\le x\lt q`$ and $`0\le b\lt Q`$, has value

```math
\left\langle \mathrm{bits}(P(x)),\,\mathrm{bits}(b)\right\rangle \bmod 2 .
\qquad (2)
```

Use representatives from zero to $`q-1`$ for the evaluations and binary vectors of length $`\log_2 Q`$. On the accepting branch (2) is evaluated **on the very sorted list witnessing all the positive tests**. A list with the wrong bit cannot be replaced by another list supplying just that bit. On an unselected census the predicate can be an OR over several lists. Only the selected data half has to describe a single list on the good seeds. At zero the decoder needs no data.

The code uses Reed–Solomon evaluations and binary Hadamard words. Compare [Guruswami and Sudan, November 2000, Section 2](https://people.seas.harvard.edu/~madhusudan/papers/2000/concat-full.pdf#page=6). Here residues are represented by padded binary strings before taking inner products. We use just an injective symbol map with pairwise distance $`Q/2`$, without a change of the outer field.

## Distance and polynomial decoding

Distinct tuples of the same size agree at at most $`m-1`$ evaluation points, since the difference has at most that many roots. Each unequal pair of residues gives words differing at exactly $`Q/2`$ mask positions. Toggle a bit in the mask where the two residues differ to interchange agreements with disagreements. The distance across the data half is therefore at least

```math
R(q-m+1)Q/2\gt 3RqQ/8\ge3W/32 .
\qquad (3)
```

Here is an explicit decoder even for errors concentrated at a few evaluation points. Suppose $`E\le W/128`$ data bits were changed, possibly the entire table's error allowance.

1. For each $x$, choose the residue whose repeated inner word is nearest over its $RQ$ positions, choosing the smallest on ties. Every wrong residue costs at least $`RQ/4`$ edits by the triangle inequality. The number wrong is at most $`4E/(RQ)\le q/8`$ by (1). Call the received symbols $`y_x`$.
2. Use the [Berlekamp–Welch equations, as in Trevisan, Appendix A.1](https://theory.stanford.edu/~trevisan/pubs/codingsurvey.pdf#page=50). Let $`a=\lfloor q/4\rfloor`$. Solve over the prime field for a monic polynomial $F$ of degree $a$ and $A$ of degree less than $`m+a`$, subject to

```math
A(x)=y_x F(x)\quad(0\le x\lt q).
```

A solution exists. Take the product of $`X-x`$ over wrong points, multiply by a power of $X$ to attain degree $a$, and use $`A=PF`$. In **every** solution $`A-PF`$ has at least $`q-a`$ roots and degree less than $`m+a`$. Since $`m\lt q/4`$ and $`a\le q/4`$, it vanishes identically.

3. Divide by the nonzero $F$, pad the coefficient vector back to length $m$ and unpack the offsets. Use an empty default on any failed system, division, bit or sortedness check. No such failure occurs on a selected promised word within the budget. A zero message, for example the singleton offset zero, remains distinguishable from an absent tuple by the markers.

[Decode.lean](Decode.lean) checks the equal split under a toggle, the nearest-word charge and the resulting count of bad symbols. Its interpolation argument uses [DECIDE's polynomial agreement bound](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/Pools.lean) on the correct points. The same file supplies the prime interval. The actual encoding and the solvability and arithmetic steps above are hand arguments.

## Cost and controls

The table needs one bit of one codeword. Testing all candidates by trial division up to $8Kn$ with ordinary binary arithmetic takes $`O((Kn)^2(n+1)^{O(1)})`$ tape time, even allowing every possible divisor. The length within the half suffices to find the copy, evaluation point and mask by integer division. Compute (2) by a reverse scan over the coefficient bits and modular evaluation by Horner's rule. For example repeated scans of the list for each term still fit an additional $`O((Kn)^2(n+1)^{O(1)})`$ bound. There are no prime, polynomial or message bits in the table payload.

Outside the table, reading the replies, the searches for nearest words, elimination of a linear system with $q$ equations in $`m+2a`$ variables, polynomial division and unpacking all cost polynomial time in $N$. Sequential simulation of finite arrays by scans is enough. Only one data half is decoded. No readout or search is part of the scalar premise.

[codec.py](codec.py) checks 857 pairs of field symbols and 1,968 pairs of messages of equal size. Across 105 messages it tests 420 edited data halves, including both whole and partial damage at a point, and 210 symbol decodings with exactly $`\lfloor q/4\rfloor`$ mistakes. These small instances choose the half length directly near a repetition boundary to test (1). The actual dyadic application uses $`W=4N`$.
