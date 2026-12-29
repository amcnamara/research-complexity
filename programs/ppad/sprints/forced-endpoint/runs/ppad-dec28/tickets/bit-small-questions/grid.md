# Parallel questions at a logarithmic-power deficit

[Sixth review](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md) · [Class translations](questions.md) · [Short predicate](projection.md) · [Length checks](lengths.py)

**Candidate for the supplied-triangle promise.** Take fixed integers $`j\ge1`$ and $`b\ge3`$. Let $`p(n)=\lceil\log_2(n+2)\rceil`$ and let the nonnegative integer $`D(N)=\Theta(p(N)^b)`$ be computable in time polynomial in $N$. Require

```math
 1-\mu=\frac{2e}{T}\le 2^{-(N-D(N))/(6j)} .
 \qquad (1)
```

Using the printed model and the lower placement of the [sixth review](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md), the total languages with uniform deterministic polynomial-time many-one maps into this promise are exactly $`H_{j,b-1}`$ of [the class comparison](questions.md#models). There is a total extension in this class. The lower images use only $`t=2`$ and $`R=0`$. The upper inclusion only requires $`D(N)=O(p(N)^b)`$. The matching lower inclusion uses the lower growth bound for the slack as well.

**Overlap.** The [seventh review](https://github.com/amcnamara/research-complexity/blob/e112cc4001dab53edd264123195fe62b640b7d5d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-093248-hour-07.md#polylogarithmic-slack-at-a-boundary) states this classification for slack equal to binary length raised to the fixed power, with a [rounded weight comparison](https://github.com/amcnamara/research-complexity/blob/e112cc4001dab53edd264123195fe62b640b7d5d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-093248-hour-07.md#counting-without-a-long-coordinate-input). The argument here selects exact dyadic multiplicities after cancellation. It uses the same earlier placement and the same choice of branch. The [printed-bit comparison](#if-the-limit-counts-printed-bits) below gives the corresponding smaller slack when the short question budget charges the wire indices as bits.

In particular a deterministic polynomial-time test selects **one** of these budgets before the batch.

* At most $`j-1`$ ordinary parallel NP questions.
* At most $j$ parallel existential Boolean circuits, each with $`O(p(n)^{b-1})`$ binary gates on an original input of length $n$.

The distinction matters. In the earlier numerical fallback, a polynomial-time verification of a proposed triangle class would give only an ordinary NP question. Even a short guess with a verifier retaining the original print leaves that issue open. [Cancelling balanced products](projection.md) gives a predicate whose **entire test after preprocessing** costs $`O(g+1)`$ gates for a labeller with $g$ gates.

## Promise, supply and print

Use the [fixed exterior and box conditions](https://github.com/amcnamara/research-complexity/blob/753594f11ee5f76d3a1fabbbca022f6ff172b737/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/result.md#problem). The grid has $2W$ by $W$ unit cells, $`W=tS`$, $`t\ge2`$, and $S$ a positive multiple of 36. Split cells along the southwest-to-northeast diagonal. Labels on the exterior are two except for zero and one at $`(W-1,0),(W,0)`$ respectively. Each full triangle has cyclic labels $012$ counterclockwise for positive sign, anticyclic for negative. Its vote is the right-half bit XOR the negative-sign bit. Within each half nonzero signed charges of aligned $S$ by $S$ boxes agree in sign. Each occupied box has a nonzero-charge box in its half within Chebyshev radius $`0\le R\lt t`$. A supplied cell and triangle index name **any** full triangle.

Write $`d_R`$ for the signed sum on the right, $T$ for the number of full faces and $e$ for the minority count. The oriented sum of $01$ minus $10$ boundary edges gives total sign one and $`|d_R|\le W`$ from the seam. Hence $T$ is odd, the vote difference is $`2d_R-1`$, $`\mu=|2d_R-1|/T`$, and the decision is $`[d_R\gt0]`$. The [signed boundary identity](https://github.com/amcnamara/research-complexity/blob/753594f11ee5f76d3a1fabbbca022f6ff172b737/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#model-and-decision) is prior work. For deficit at most $`1/2`$, $`T\le 2(2W+1)\le6W`$.

Let $`\ell`$ be binary length with $`\ell(0)=1`$. A circuit uses $`i=\ell(2W)+\ell(W)`$ raw bits, two constants, $g$ binary truth tables, two earlier-wire indices per gate, and two output indices. With the high output set, the label is two. Otherwise the low output is used. Exterior overrides take precedence. With the specified unary lengths, unary counts and full address,

```math
\begin{aligned}
 w&=\lceil\log_2(i+g+2)\rceil,\qquad H=2(\ell(S)+\ell(t)+\ell(R))+3,\\[0pt]
 N&=H+2i+3+g(5+2w)+2w\ \ge\ 6\log_2 W+g(5+2w).
\end{aligned}
```

Here $`w=\Theta(p(N))`$. Indeed $`H=O(i)`$, and $N$ lies between $`i+g`$ and a constant times $`(i+g+2)(w+1)`$.

## Choose the mode without answers

Use the [projected classes](projection.md) with $`h\le 2g+2`$ used raw pins. Compute

```math
 s=\left\lfloor\frac{N-D(N)}{6j}\right\rfloor,\qquad
 u=h+10+2p(N),\qquad M=2^u,\qquad B=s-u .
```

For sufficiently large promised inputs $`s\ge1`$. If $`B\gt0`$ and $`2^{jB}\gt6W`$, use $`k=j-1`$ and the ordinary mode. The predicate below is an NP question for any gate count. Otherwise $`jB\le\log_2(6W)`$. Combining this inequality with the print gives

```math
 g(5+2w)\le D(N)+6j(u+1)+6\log_2 6 .
 \qquad (2)
```

Since $`u\le2g+12+2p(N)`$, moving $12jg$ to the left leaves a positive coefficient of order $`p(N)`$ on $g$ for all sufficiently large lengths. Thus $`g=O(p(N)^{b-1})`$ in this branch. Moreover $`B=N/(6j)-O(p(N)^b)`$, so $`(j+1)B\gt\log_2(6W)`$ eventually. Use $`k=j`$ and the short mode. All calculations use printed integers and comparisons of bit lengths. For example $`2^{jB}\gt6W`$ is tested by comparing $jB$ with the position of the highest set bit of $6W$.

For each branch let $`q=2^B`$. Read the vote $v$ of the supplied triangle. For $`a=1,\ldots,k`$ ask in parallel whether a class with vote $`v\oplus(a\bmod2)`$ has at least $`q^a`$ members. The exponent $aB$ is fixed by preprocessing and is positive. Take level zero as present. Return the vote of the largest present level. The answers may skip levels.

Suppose a present level $a$ is wrong. Then $`e\ge q^a`$, including at level zero even if the supplied triangle was discarded by the projection. From (1), $`T\ge 2Mq e`$. The discarded products remove at most $e$ correct triangles, since they remove the same number of wrong triangles. The classes together therefore cover at least $`T-2e\ge Mq e`$ correct faces using $`Mq\ge2`$. Even with overlap some correct class has size at least $`q e\ge q^{a+1}`$. The vote flips, so this is a hit at the next level. The bound $`q^{k+1}\gt6W`$ forbids such a hit above the last level. This proves the rule. [Walks.lean](Walks.lean) checks the growth arithmetic as well as the cancellation identities.

The [short predicate](projection.md#testing-a-threshold-without-long-binary-weights) tests the required existence with $`O(g+1)`$ gates. Thus (2) gives the actual small circuits on the second branch. Both branches can first check syntax and the supplied face. Handle a fixed finite initial segment by a finite table. For later lengths return an arbitrary bit on failed syntax or failed numerical guards outside the described branches. The construction needs no test for global validity of the promise, and its resource bounds hold on every input. Composing with any polynomial-length reduction preserves the exponent of the logarithm.

## Why the supplied face matters twice

The proof takes level zero from one actual vote. A YES or NO on an unrelated predicate, or a location without a fullness guarantee, does not give $`e\ge1`$ when its claimed vote is wrong. For example either of the two single-face bottom layouts in the [sixth review](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md) has no class of size above one. Every positive test then fails on both layouts. A fixed initial vote would give an incorrect result on one of them. This only rules out that initialization of this rule.

Separately the address costs $`i+1`$ bits. Omitting it changes the coefficient of $`\log_2 W`$ in the lower bound on the header and coordinate costs from six to four. Even providing the vote as a free bit would leave (2) without its present accounting. The conclusion here specifies neither the version without an address nor a promise that the supplied face is correct.

## Lower translation at exact padding

Use [the mind-change translation](questions.md#mind-changes-boolean-operations-and-short-descriptions) before the geometric placement. Let $k$ be the number allowed in the selected mode, filling unused slots with no predicates. There are nested existential predicates, a common witness width $`\nu`$, and an initial decision bit $v$ determined without any oracle answer. If the last successful level is $a$ including zero, the answer is $`v\oplus(a\bmod2)`$. With total predicate gate count $F$, both $F$ and $`\nu`$ are polynomial in $n$ in the ordinary mode and $`O_j(p(n)^{b-1})`$ in the short mode. Constants may depend on the machine. There is no need to verify consistency between different levels by adding an input-length verifier to the small circuits.

The geometric input to this deduction is the [stripe placement](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md#lower-bound-by-changing-the-spacing-of-repeated-stripes). In its notation replace the witness width by $`\nu`$. For $`k\ge1`$ and an integer $`L\ge\nu+3`$ it provides a full initial face voting $v$, and for each successful word at level $a$ exactly $`2\cdot 2^{aL-\nu}`$ faces of vote $`v\oplus(a\bmod2)`$. The last nonempty level wins with

```math
 2e/T\le2^{-(L-\nu-2)} .
```

The supplied face remains valid for both outcomes. The placement uses $`t=2`$, $`R=0`$ and $`g=F+O_k(1)`$, with $`W=72\cdot2^\rho`$, $`\rho=kL+2+c`$ and $`c=\ell(2k+1)`$. The two phase positions and all witness positions are direct taps. These coverage, count and layout properties are the premises imported here. The header arithmetic is explicit. One has $`i=2\rho+15`$, $`H=2\rho+21`$ and

```math
 N=6kL+66+6c+g(5+2w)+2w .
 \qquad (3)
```

To meet (1) it suffices that $`N-D(N)\le6j(L-\nu-2)`$.

* In the ordinary mode $`k=j-1`$ the linear surplus $6L$ absorbs the overhead and $`6j(\nu+2)`$ by taking a sufficiently large polynomial $L$ in $`n+2`$. If $`k=0`$ use the single-face layouts directly according to the computed bit.
* In the short mode $`k=j`$ choose $`L=2^{A p(n)}`$ with one sufficiently large fixed integer $A$. This is polynomial in $`n+2`$. For $A$ above a fixed constant $`w\le A p(n)+O_j(1)`$ since $g$ is then dominated by $L$. Thus $`N-6jL+6j(\nu+2)\le C(A+1)p(n)^b`$ for a constant $C$ independent of further increases of $A$. But $`D(N)\ge c_0 A^b p(n)^b`$ for some $`c_0\gt0`$ and sufficiently large $N$. Choose $A$ once to cover this expense, the initial lengths and $`L\ge\nu+3`$. This pays for the high raw wire indices even when $F$ has an arbitrarily large fixed leading coefficient.

The construction prints only polynomially many bits. It does not print $W$ cells. The numerical [length control](lengths.py) verifies (3) and the address increment, and finds a single exponent per parameter triple on 720 finite short-mode samples for $`D(N)=p(N)^b`$. The largest sampled $A$ was 64. Its other 540 samples exercise 74 ordinary and 58 fallback numerical successes, checking (2) whenever the first guard fails. The remaining samples are finite sizes where both numerical guards fail. Run `python3 -B -Werror lengths.py` in this directory. The test uses conservative gate budgets and does not certify the placement.

## If the limit counts printed bits

Fix the same $`b,j`$ and put $`d=b-1`$. Set $`r(n)=\lceil\log_2(p(n)+1)\rceil`$. With

```math
 D_{\mathrm{bits}}(N)=\left\lfloor\frac{p(N)^b}{r(N)}\right\rfloor
```

the corresponding class has the same ordinary branch and at most $j$ parallel existential questions of $`O(p(n)^d)`$ **printed bits each** in the indexed circuit format of [the package](questions.md#a-complete-input-with-exact-length). This statement specifies the question language. It does not allow an arbitrary fixed NP verifier on that many bits.

Indeed (2) now gives $`g=O(p(N)^d/r(N))`$ in the short branch. The same bound holds for the predicate in [the projection lemma](projection.md), and renumbering its inputs and paying for its wire names gives the claimed bit bound. Composing with a polynomial-length print preserves the estimate. For the reverse direction the indexed bit bound on the original input gives $`O(p(n)^d/r(n))`$ gates by the inverse length estimate. Constant-many monotone combinations preserve that size. With the same choice of $L$ as in (3), the excess to be absorbed is at most $`C(A+1)p(n)^b/r(n)`$. For a fixed sufficiently large $A$ one has

```math
 A p(n)\le p(N)\le A p(n)+O_j(1),\qquad
 r(N)\le r(n)+O_j(\log_2(A+2)).
```

Thus the available slack grows at least as a constant times $`A^b p(n)^b/(r(n)+O_j(\log_2(A+2)))`$ up to integer rounding. The ratio to the excess grows without bound with $A$, uniformly in $n$, since $`r(n)\ge1`$. No choice of $A$ depending on the individual input is necessary. The short-mode check in [lengths.py](lengths.py) includes a separate 720 samples for this convention, with largest sampled $A$ equal to 256.

For exact padded completeness keep the body $`U_j`$ of length $`L_j(s)`$ from [the class comparison](questions.md#a-complete-input-with-exact-length) and change the zero suffix length to $`2^{\lceil L_j(s)^{1/d}\rceil}`$. This preserves both directions of the proof since $`L_j(s)=O_j(p(n)^d)`$ in the reduction and $`L_j(s)\le p(n)^d`$ on a valid padded input of length $n$. The upper coincidence criterion still uses only strict shortening. The lower criterion charges the time $`2^{O(L_j(s)^{1/d})}`$ on valid unpadded packages. These are accounting results, with no strictness claim between the two size conventions.

## Scope

For $`b=2`$ the fallback predicate uses only $`O(\log N)`$ bits and can be evaluated over a polynomial list, recovering the earlier upper level $`T_{j-1}`$. For $`b\ge3`$ the [coincidence criteria](questions.md#when-the-higher-level-is-reached) apply. No strict intermediate class is claimed. The vote here belongs to an alternative signed problem. The common first bit of all genuine endpoints, the complexity of recovering any endpoint and the unrestricted uniform separation remain separate questions.
