# Removing all mixing between the two test banks' input blocks

There is an unconditional structural consequence of [the extraction](extraction.md). For the existence of the input representation in this problem, allowing a feature to read **both** copies makes at most a polynomial difference. The proof circuits may still combine labels from every block. The same transformation allows any fixed number of independent copies, without increasing the permitted logarithmic deficit as a function of the new label count.

## Three equivalent presentations

Use the [same circuit model, disjoint tests and global intersection](statement.md). Fix any integer $`r\ge2`$. For a nonconstant increasing bit $f$ the following representations have polynomially equivalent prices, with the qualifications below.

1. The disjunction of two independent copies has the short-support representation with $`0\le d\le\lceil\log_2 m\rceil`$. Allow all labels to depend on both copies.
2. One copy has the following **sparse representation**. A positive bank $W$ of length $`l\gt k`$ satisfies $`W(0)=0`$. Each output word either has weight at most $k$ or is all ones. An all-ones output certifies $`f=1`$. On words of weight at most $k$, two ordinary Boolean verifiers prescribe one and zero by existence of a witness. No prescribed one can be a subset of a prescribed zero. There may be holes. Every sparse output of $W$ receives its correct prescription.
3. The disjunction of $r$ independent copies has the short-support representation with **exact** deficit $`d=\lceil\log_2 m\rceil`$. Each nonconstant test in either bank reads only one input block. All blocks may use copies of the same tests. The right bank can be the exact dual. The input gates for different blocks need no sharing.

For 1 and 3 count all inputs, labels, positive gates and one. For 2 take a parameter $`N\ge4`$ at least the sum of the input and output lengths, witness lengths and all gates including the NOTs in the verifiers. Require $`k\le K\lceil\log_2 N\rceil`$ and each witness length at most $`K\lceil\log_2 N\rceil^2`$ for a fixed $`K\ge1`$. The conversion from 1 gives absolute $K$. Conversely any fixed $K$ works, with polynomial degrees allowed to depend on $K,r$. Prices are upper bounds on presentations, so padding the size parameter by a polynomial is harmless. All maps leave the original $f$ unchanged. No small ordinary source for $f$ is used. Thus imposing the same additional one-NOT source on $f$ preserves the comparisons.

## From two copies to sparse words

Use the independent axes, maximum $M$, maximizing anchor $R$ and outside sets $`B_x`$ from [(2)–(3)](extraction.md#what-the-two-axes-force). The exterior cases already give a small positive circuit. Any such circuit can supply presentation 2 by repeating its result twice, taking $`k=1`$ and prescribing zero at the empty set. This also handles $`t=0`$ by the first term of (5).

In the remaining cases $`1\le j\lt d`$, $`t=d-j`$. Form the following two **positive** bits, using the same palettes as in (5), without a separator.

```math
\begin{aligned}
H_x &= V^*(R\cup B_x),\\[0pt]
J_x &= \bigwedge_h\ \bigvee_{C\subseteq[d],\,|C|\le t}U(S^C_x).
\end{aligned}
\qquad (7)
```

Here $`S^C_x`$ retains the available positions inside $R$ and just the selected colors outside. The first bit accepts only true inputs and accepts every true input with $`|B_x|\gt t`$. The second bit accepts every true input with $`|B_x|\le t`$ by taking all occupied colors. It rejects every false input with $`|B_x|\ge d`$ by the distinct-color loss argument. In particular the ambiguity of $J$ on other inputs causes no problem.

For each position outside $R$ output

```math
W_i(x)=H_x\lor(J_x\land[i\in B_x]).
\qquad (8)
```

Use $`k=d-1`$ and add $`k+1`$ further outputs equal to $`H_x`$ so the output length exceeds $k$. Since $`P(0,0)\subseteq R`$ and the anchor is false, $`W(0)=0`$. When $`H_x=1`$ the output is full and the answer is one. When $`H_x=0`$ the two cases are as follows.

* A true input gives exactly $`B_x`$ with trailing zeros and $`|B_x|\le t\le k`$.
* A false input gives a subset of $`B_x`$, of size at most $k$. Indeed $`J_x=1`$ on a false input forces $`|B_x|\lt d`$.

On a sparse word ignore the trailing coordinates, call the remaining set $B$ and use the forced tests $`Y(R\cup B),Z(R\cup B)`$ of the [statement](statement.md). Order follows from global intersection. Coverage follows from (3), including at the empty word. For $`|B|\le t`$ use the [deletion lists (1)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-short-proofs-to-the-band). At larger weights the right test is simply $`V(\overline{R\cup B})`$, and one may prescribe no ones there, since no true point needs coverage there. These definitions preserve order, as they only drop some forced ones. Thus the verifier witnesses need at most $`d\lceil\log_2(m+1)\rceil`$ bits and ordinary gates polynomial in $`m+c+1`$. The cost of (7) is at most (1) with $`g=0`$, before the at most $`2m`$ additional gates for (8). The whole price is polynomial since $`d\le\lceil\log_2 m\rceil`$.

## From sparse words to independent blocks

We adapt [SYNTH (2)–(4)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-a-band-to-short-proofs) so that **no joint flag test** on the raw input is needed. Write $`\ell=rl`$, $`w=rk`$. The core consists of $r$ copies of $W$ on separate raw blocks. Add one marker per block, set by AND of that block's $l$ core positions. Its meaning on images is that this block certifies one. Finally use $p$ constant-one and $q$ constant-zero tests on the left. The right uses the dual of the entire bank. All tests are blockwise or constant.

On a core word of weight $`i\le w`$ require each block to have weight at most $k$ for either prescription. A one is certified by some block's one witness. A zero is certified by a zero witness in **every** block. Equivalently supply the concatenation of all slots on each side and OR or AND the results. The total witness length on either side is at most $`rK\lceil\log_2 N\rceil^2`$. A core prescribed one cannot be contained in a core prescribed zero, by order in the witnessing block. Whenever no marker fires on a raw input, its core has the required prescription at one of the layers $`0,\ldots,w`$.

Choose integers $`u,g\ge1`$ with $`gu`$ covering either concatenated witness length, and let $`J=2^u`$. Use $`D_L,D_R\ge g`$ and require

```math
\begin{aligned}
d&=w+D_L+D_R-1,\\[0pt]
m&=\ell+r+p+q,\\[0pt]
p&\ge g(J-1)+D_L+w,\qquad
q\ge g(J-1)+D_R+w,\\[0pt]
a&=p-D_L,\qquad b=r+\ell-w+q-D_R .
\end{aligned}
\qquad (9)
```

Hence $`a+b=m-1-d`$ and $`a\ge1`$. For a concrete choice enlarge $N$ to $`N'=rN`$, take $`u=\lceil\log_2 N'\rceil`$, $`g=r\lceil K\rceil u`$, $`d=8g`$, $`m=2^d`$, $`D_L=g`$ and $`D_R=d+1-w-g`$. Here $`w\le g`$, $`D_R\ge g`$ and $`\ell,r\le J`$. The required total capacity is at most

```math
\ell+r+2g(J-1)+d+1+w\le 2J+2gJ+9g+1\le 2^{8g}
```

since $`2\le u\le g`$. Allocate surplus to $p$. The exact logarithmic deficit holds and $`m\le(2rN)^{8r\lceil K\rceil}`$.

**Layer circuits.** The left circuit accepts immediately on any marker. Otherwise it may use any of the following positive terms, with no negative test of markers. The right circuit requires **all** marker labels in addition to one of its terms. On layer $i$ the required counts are

| Side | Core | Own auxiliary bank | Markers |
|---|---|---|---|
| Left | $i$ | $`p-D_L-i`$ | none required |
| Right | $`\ell-i`$ | $`q-D_R-(w-i)`$ | all $r$ |

Each requirement is a lower bound. On a short support meeting a row every count is exact, since the required counts sum to the budget. No further labels can occur. Require also verification of the corresponding core answer.

For a row with own bank length $z$, deduction $D$ and layer deduction $`h=i`$ or $`w-i`$, partition $`gJ`$ positions into $g$ blocks of size $J$. Require $`J-1`$ in each and a fixed set of $`z-D-h-g(J-1)`$ other labels. This last number lies between zero and $`z-gJ`$ by (9). Exactly one position per block is absent. AND of all the other positions detects each omission on such a block. OR over the appropriate indices gives either polarity of each witness bit. On the exact core layer the complement of each supplied bit is the threshold of the supplied layer weight on all other positions. This holds also at weights zero and $`\ell`$. On the right interchange the two polarities to obtain the original core. Propagate both signs of each ordinary gate, swapping wires at a NOT. Everything is positive, and the layer term is sound on every short support satisfying it.

**Intersection and coverage.** A left support using a marker hits every accepting right support. Otherwise the left core certifies one and the complement of the right core certifies zero. If disjoint, the former is contained in the latter, impossible even away from the image. A full true block supplies its marker. In the remaining true case use the actual core and the appropriate omitted indices and filler. At every false input all right markers are available and the complementary core enables the right row with its zero witnesses. Each auxiliary group is enabled on its own side without reading any other block.

**Cost.** Beyond the repeated test banks and marker conjunctions one may pay per layer and side for $`O(m^3)`$ binary gates for counts and both polarities of the core, $`O(gJ^2+guJ)`$ for omission tests and both polarities of the witness, and $`O(rN+m^2)`$ gates for the verifiers and checking block weights. Thus $`O(m+rN+(w+1)(m^3+rN))`$ suffices, including labels. All padding is charged and repeated uses of a physical label count just once in a support.

## Return and scope

From 3 to 1 set all but two blocks to zero, fixing the corresponding right-bank raw arguments to one. This gives the two-copy presentation without changing budgets or intersection, since $`f(0)=0`$. The same observation first reduces any mixed representation on $r$ blocks to two.

In particular the **universal question asked here is equivalent to its restriction to blockwise tests**, and also to positive deletion for one-NOT sources supplied with presentation 2. This statement keeps the one-NOT hypothesis in both versions of the deletion question. The verifiers are additional ordinary circuits on a promise. They need not be one-NOT circuits. The conversion itself imposes no uniformity or efficient recognition requirement. The degree in the return to proofs depends on $r$ and $K$. There is no claim for unboundedly many copies at a common degree.

## Checks

[Blocks.lean](Blocks.lean) verifies the sparse alternative given the filter implications, preservation of the two prescriptions, the budget identity, tight counts in both rows, filler feasibility, intersection of supports given blockwise order and the marker coverage argument. [The finite replay](normal.py) uses $`r=2,l=3,k=1`$ with $`m=20,a=4,b=10,d=5`$. It tests all 27 partial prescriptions on the three singleton words, always prescribing zero at the empty word. A singleton with a hole maps to zero and a raw word of weight at least two maps to the full block. Each verifier uses one witness bit per block. It deliberately accepts all incorrect core weights in the ordinary simulation, so the positive count tests must exclude them.

The check enumerates short supports after removing irrelevant labels from the opposite private bank and using singletons for the immediate marker alternative. Removing those labels preserves acceptance and cannot hide disjointness. It tests 1,521 opposite support pairs, 1,728 raw pairs and 280 single-copy points in the conversion back through (7)–(8). The color-family size, circuit assembly and general asymptotic estimates are hand arguments.
