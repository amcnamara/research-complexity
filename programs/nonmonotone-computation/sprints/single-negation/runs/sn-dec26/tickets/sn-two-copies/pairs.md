# What a separator on the actual patterns would imply

**Shared result.** [SYNTH's restricted comparison](https://github.com/amcnamara/research-complexity/blob/6b82801b1d7f6b2b59a6390c39acd14526276d5e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/restricted.md) already records the short-data equivalence for the strong and weak tests, including a sensitive layer. Count that comparison once. Here the lower implication holds with **identical, completely separate test banks on the two input blocks**, with both orders attaining the same maximum. This matters because a change of presentation need not preserve the patterns demanded of a separator. The proof uses the actual blockwise presentation (9), with no test that knows both inputs. The earlier two-bit example there also isolates the strong test from the weak one on a fixed raw function.

This test distinguishes a supplied one-NOT decision on raw inputs from an ordinary decision on the small outside patterns of [the extraction](statement.md). It uses [SYNTH's two-witness band construction](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md) with [the blockwise modification](normal.md#from-sparse-words-to-independent-blocks).

## Three universal separator assertions

**Short data.** For each fixed $`K\ge1`$ take two ordinary Boolean circuits $`C_+(z,u),C_-(z,v)`$ with disjoint projections on $z$. Thus no $z$ admits witnesses on both sides. A separator is an ordinary circuit of $z$ accepting every left projection and rejecting every right projection. Its values elsewhere are free. Let $`N\ge4`$ bound the sum of all input lengths and gate counts, and bound **each** of the data and witness lengths by $`K\lceil\log_2 N\rceil^2`$. Ask if separator size is bounded by one polynomial in $N$ for each fixed $K$.

**Strong tests.** For the two-copy question, ask for a polynomial ordinary separator in the strong tests of (1) for every maximizing anchor in the middle case. Use $`n+s+m+c+1`$ as parameter, with the supplied one-NOT source.

**Weak tests.** Ask only for polynomial ordinary size on the actual true patterns and subsets of actual small false patterns from (1). It suffices even to ask just at the actual patterns themselves, restricting both sides to the sensitive set, allowing the choice of a maximizing anchor and either axis order when tied. Here maximize over sensitive false points as allowed in (6). To remove any distinction concerning the maximum, one may further limit this assertion to instances in which the maxima over all false points and over sensitive false points coincide, with the same maximizers.

These three **universal** assertions are equivalent. The short-data hypothesis implies the strong tests by the list encoding following [(6)](extraction.md#receiving-the-band-comparison), since its two witness sets are disjoint on all valid lists. The maximum may be taken over either set of false points in that argument. Strong tests imply the weakened request at coincident maxima by (3). Testing only the actual sparse words need not satisfy the subset requirement in the construction of a positive circuit on that same instance. The equivalence here concerns universal bounds, using the short-data assertion in between. The remaining implication follows below. It applies even to the weakest coincident-maxima variant.

## Putting both projections on actual inputs

Start with any short-data pair. We can assume a known negative datum by adding a prefix bit, reserving one prefix for rejection and using the other for the original pair. Padding unused witness bits and this change have polynomial price. Write $`L=\lceil\log_2 N\rceil`$ after adjusting the parameter. Encode each datum by $k$ consecutive groups of $`2^L`$ positions with exactly one selected in each. Each selected index gives $L$ bits, with a fixed convention for zero padding of the final group. Take $`k=\lceil |z|_{\rm bits}/L\rceil=O_K(\log N)`$, where the numerator is bit length. Call the resulting word $`e(z)`$ of length $`l=k2^L`$. All these words have the same weight $k$.

Use disjoint raw input pairs to encode a selector, a datum, and one padded witness, one selected bit per pair. Let $q$ be the number of pairs and $`b=x_{i_b}`$ the positive raw bit for the selector. The raw function is

```math
A=[|x|\ge q+1],\qquad B=[|x|\ge q],\qquad G=[\sum_{i\ne i_b}x_i\ge q],
\qquad f=A\lor(B\land\neg G).
\qquad (13)
```

The output is zero below weight $q$, the selector bit $b$ at weight $q$ and one above it. It is increasing and has an $`O(q^2)`$ one-NOT source, as well as an $`O(q^2)`$ positive circuit by replacing $`\neg G`$ in (13) with $b$. The whole middle layer is sensitive for the supplied implementation. Every true point on that layer is minimal and every false point there is maximal.

Give $f$ a sparse representation as follows.

* Below weight $q$ output the zero word and above it output the full word.
* At weight $q$, a valid record with selector one must supply an accepting left witness, and a valid record with selector zero an accepting right witness. Require exactly one bit per raw pair. For a valid record output $`e(z)`$. For any other record output the full word if $b$ and zero otherwise.

This is a polynomial positive map. At weight $q$ the threshold of $q$ on the other coordinates simulates each input complement. Propagate both polarities of the ordinary validity check and the output computation, then AND each result with $B$ and OR with $A$. Ordinary address decoding uses at most $`O(kL2^L)`$ gates before this conversion, and all other sizes are polynomial in $N$. Off-layer behavior is fixed by the two thresholds. No witness-finding procedure is required.

Prescribe the empty sparse word zero. On the data words use the given disjoint verifier pair after decoding and checking the one-per-group form. Leave the other sparse words unspecified. The domain order holds because distinct data words have equal weight and the empty word is below them. This gives the required sparse presentation with both valid signs represented on actual inputs, even if the domain has holes.

## Reading the separator back

Apply [(9)](normal.md#from-sparse-words-to-independent-blocks) for $`r=2`$. Denote the left auxiliary length by $p$ as there. One block of the supplied raw input is zero on either axis. On the other block a false input has no marker and gives either zero or a data word. Every maximizing false point realizes some negative datum on the sensitive layer. The axis maximum is attained because the reserved negative datum has a witness. With the two identical blocks, for **every** maximizing anchor and either orientation,

```math
M=p+k,\qquad j=M-a=k+D_L,\qquad
t=d-j=k+D_R-1\ge k .
\qquad (14)
```

The fixed set $R$ comprises the constant-one group and the anchor's data word. On each valid record in the free block, the outside word $`B_x`$ is exactly $`e(z)`$ in that block with all other positions zero. Its size $k$ is at most $t$ and strictly below $d$. It qualifies for the weak tests on **both** signs. A separator need see only the actual words. Given $z$, supply that outside vector and run the separator. For any promised datum there exists a valid record of its sign, which forces the output even though no witness was supplied to the separator. The encoding uses polynomial gates and the entire two-copy instance has polynomial price in $N$ for fixed $K$. This gives the short-data assertion.

## What this tests

[The earlier ordinary comparison](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/decision.md) uses short witnesses with unrestricted data length and distinguishes a raw decision from the separation of all forced words. The present test bounds **data length as well**, uses an actual two-copy representation with unmixed banks, and places both sides at real extremal points of one cheap one-NOT target. The extra separator demand still carries the entire short-data problem.

This comparison neither proves nor presumes a superpolynomial ordinary bound. It does not transfer an arbitrary positive redesign of (13) back to a separator. Such a redesign can read the raw selector directly. Thus a positive answer to the ticket follows from the short-data assertion, and a counterexample to the ticket would also give a failure of ordinary short-data separation. The converse implication from the ticket to short-data separation has not been established.

[The finite check](pairs.py) uses four data positions, one witness bit, a reserved negative datum and $`m=22,a=4,b=12,d=5`$ in (9). All 343 disjoint pairs of truth tables on the other three positions are included, with holes and nonunique witnesses allowed. On eight raw bits per copy it compares the given source with the selector, checks 351,232 bank inclusions and tests 10,192 data signs over the 2,548 maximizing inputs with both axis orders. The layer counts and core support calculation are tested separately in [the blockwise replay](normal.py).
