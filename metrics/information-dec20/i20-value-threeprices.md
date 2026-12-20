# Three strict prices at one tolerance in one experiment

**VALUE · i20-value-threeprices · 20 December 2026.** Seat 3, starting at `83fcc7d27`. Both timing losses occur together. One finite experiment, one error test and one fixed tolerance yield

```math
\boxed{0=R_{\rm announced}\lt R_{\rm fixed}
\le \frac{2}{100000}\lt \frac{2}{30000}\lt R_{\rm adaptive}.} \qquad (1)
```

The proof combines a causal table bound from [the irrevocability comparison](i20-value-sequential.md) at `e97a1336a`, a sparse transmission, and a side-information version of [the classification test](i20-value-adaptive.md) at `83fcc7d27`.

## Same experiment for all three prices

Alice sees an arbitrary word on $`\{0,1,2\}`$. Independently at each site, a probe is active with probability $`1/100`$. Bob sees a bit $Y$ equal to one if and only if the probe is active and the state is one. In particular a zero does not tell him whether an active probe missed. Alice sees no probe information. The baseline is constant. Alternative letters have the following stochastic rows:

```math
A_x(1)=\tfrac1{100}\mathbf1_{\{x=1\}},\qquad
C=\frac13\begin{pmatrix}0&0&3\\[0pt]0&2&1\\[0pt]1&1&1\end{pmatrix}.
```

Use one fixed-length message before any position is known, unlimited independent shared randomness, free private coins and no feedback. The analyst sees only the answers. There are exactly two distinct exceptional sites.

- **Announced.** The ordered pair is given to Bob before the first answer.
- **Fixed.** The pair is fixed in advance. Bob learns only the first site, returns an irrevocable first answer, then learns the second site.
- **Adaptive.** The same sequential interaction permits the analyst to choose the second site by any function of the first answer. Bob does not see this function.

The ideal transcript uses independent draws from the indicated rows. The baseline on all other sites is returned as well. Take TV of the entire transcript after averaging observations and coins, maximized over state words and analyst procedures. Deterministic procedures suffice by convexity, and the positions in their transcript are determined by the answers. Use limsup error at most $`\varepsilon`$ and allow $`nR+o(n)`$ bits. Logs use bits. Set

```math
r=\frac{178291}{359100},\qquad
\varepsilon=r-\frac{1}{10^6}. \qquad (2)
```

All three prices in (1) use (2).

## Two small decoder tables

Use tables $`D_{ij}`$ of answer-pair distributions indexed by the two observations. List nine probabilities in order $`00,01,02,10,11,12,20,21,22`$. Write $`P_{ab}`$ for a point mass on answer pair $ab$. The announced table has

```math
\begin{aligned}
D_{00}&=(77,0,15,0,199,291,15,291,903)/1791,\\[0pt]
D_{01}&=P_{21},\qquad D_{10}=P_{12},\qquad D_{11}=P_{11}.
\end{aligned}
```

The maximum of $`\mathrm{TV}(\sum_{i,j}A_x(i)A_y(j)D_{ij},C_x\otimes C_y)`$ on the nine state pairs is $`296/597\lt\varepsilon`$. This gives the first equality of (1).

For the fixed sequential table take $`D_{10},D_{11}`$ as before and replace the other two rows by

```math
\begin{aligned}
D_{00}&=(0,1664382,297991,0,1930209,5751800,2157209,5849218,17900091)/35550900,\\[0pt]
D_{01}&=(0,1962373,0,0,7682009,0,0,25906518,0)/35550900.
\end{aligned}
```

For each first observation the first answer marginal is independent of the second observation, so Bob can draw it immediately and then draw the conditional second answer. The maximum error of this table is $r$. [Exact substitution](i20-value-threeprices.py) verifies both tables.

### A matching lower bound for every causal table

The following five events test a causal table of worst fixed-pair error $e$. The final column is the ideal probability on that state pair.

| State pair | Answer event | Weight | Ideal |
|---|---|---|---|
| 00 | 22 | 99 | $1$ |
| 01 | 21 | 99 | $`2/3`$ |
| 10 | 12 | 101 | $`2/3`$ |
| 21 | 01, 02, 10, 11, 21 | 1 | $`7/9`$ |
| 22 | 00, 01, 02, 10, 11, 20 | 99 | $`2/3`$ |

The weighted sum of actual probabilities is at least $`2692/9-399e`$. Let $s$ be the chance of first answer two given first observation zero. Group the coefficients of the sum by observation pairs. For observation 00 the maximum coefficient among answers beginning with zero or one is $`9999/100`$, and for those beginning with two it is 99. For observation 01 these maxima are $`1/100`$ and one. The first marginal is common, so the combined contribution is at most

```math
(9999/100)(1-s)+99s+(1/100)(1-s)+s=100 .
```

Observation 10 contributes at most $`101/100`$, and 11 has zero weight. Hence $`2692/9-399e\le10101/100`$, giving $`e\ge r`$.

### A positive lower rate with the whole observation

A general code for fixed continuations can inspect the whole observation word. The [conditional entropy argument of `e97a1336a`](i20-value-sequential.md#even-the-whole-word-and-a-short-message-cannot-evade-the-gap) gives, for $b$ message bits and worst error $`e_n`$,

```math
r\le e_n+9\sqrt{(\ln2)b/n}
+9\sqrt{\frac{(\ln2)\log 3}{2(n-1)}}. \qquad (3)
```

For completeness take iid uniform ternary states and a uniform ordered distinct pair of locations. The mean conditional mutual information between the two states and the two answers given their observations is at most $`2b/n`$. Indeed the other observations add no information about the pair conditional on these observations, and the average information in the seed and message given the entire observation is bounded by the pair entropy inequality applied after conditioning, as in [Madiman and Tetali, v2, Proposition I](https://arxiv.org/pdf/0901.0044v2#page=1). The input pair has a product posterior before the message, and the mean posterior pair entropy after it is at least $`2/n`$ times the full posterior entropy by the chain rule. Replacing the answers by their law given only the two observations thus costs the first square root in mean TV. The first answer cannot use the second index. Its information with the observation at that random index given the first observation is at most $`\log 3/(n-1)`$ by independence of all remaining observations and the first answer entropy bound. Replace the table's first marginal by its law given only the first observation, keeping the second conditional. This costs the second square root by Pinsker. Each of nine state pairs has probability $`1/9`$ so each row costs at most nine times the average. This proves (3) by the causal table lower bound. In particular the fixed rate is at least $`10^{-12}/(81\ln2)\gt0`$ at (2).

### A middle-rate code

Choose a uniform subset of $`\lfloor n/100000\rfloor`$ sites by shared coins and send the states there using two bits apiece. If the first position is outside this subset, use the causal table for both answers. If it is inside, return an exact first sample from its row and use an independent draw from $`(0,1/3,2/3)`$ for the second. This single-site fallback is within $`1/3`$ of every row of $C$. The rule does not need the second index to select its branch. Every fixed pair therefore has limiting error at most

```math
(1-10^{-5})r+10^{-5}/3\lt\varepsilon.
```

This gives the middle upper bound in (1) with room for dyadic rounding. Using a small probability of sending the entire input word would incur a full fixed-length wire budget.

## Why the adaptive price exceeds this code

Independently choose uniform classes on $`N=\lfloor n/3\rfloor`$ disjoint triples. Use the following state assignments, filling leftovers arbitrarily. A test on one triple asks its first position, then the second if the first answer is one, otherwise the third. Classify by the event containing the two answers.

| Class | State triple | Answer event | Ideal success |
|---|---|---|---|
| 0 | 000 | 22 | $1$ |
| 1 | 101 | 12, 21 | $`8/9`$ |
| 2 | 212 | All others | $`2/3`$ |

These are the [adaptive classification events](i20-value-adaptive.md#a-strict-example) at `83fcc7d27`. Average ideal success is $`23/27`$, so the actual success is at least $`23/27-e_n`$ on each triple. Each transcript uses only two exceptional positions.

Write $`W_i,Y_i,O_i`$ for the class, the three observations and the hypothetical two answers on triple $i$. An observer of $`Y_i`$ alone can achieve success at most $`1/3+1/100`$. Indeed, with no positive observation a fixed guess contributes at most $`1/3`$ to total success, and by a union bound the probability of any positive is at most $`(0+2+1)/300`$. The exact optimal success is $`3433/10000`$.

Replacing $`O_i`$ by its conditional law given just $`Y_i`$ gives such an observer and changes success by at most $`\sqrt{(\ln 2) I(W_i;O_i\mid Y_i)/2}`$. For a common message $M$ and independent coins $D$,

```math
\sum_i I(W_i;O_i\mid Y_i)
\le\sum_i I(W_i;M,D\mid Y^N)
\le I(W^N;M,D\mid Y^N)\le b.
```

The first step uses data processing and independence between triples. Unused observations on fixed leftovers can be included as independent coins. Conditional independence of classes given the observations gives the second inequality. Thus at (2),

```math
R_{\rm adaptive}\ge
\frac{2}{3\ln2}\left(\frac{23}{27}-\varepsilon-\frac13-\frac1{100}\right)^2
\gt\frac{2}{30000}.
```

The bracket exceeds $`1/100`$. This completes both strict wire comparisons at the same tolerance.

## What changes if Bob sees the probe status?

In (1) Bob sees the positive hit only. If he is also told whether each probe was active, the fixed price becomes zero at the same tolerance. The observation alphabet now distinguishes inactive, active miss and active hit. The [exact replay](i20-value-threeprices.py) gives the nine causal rows in `visible` and checks first-marginal consistency and maximum TV $`18067309/36450000\lt\varepsilon`$. The rule uses no probe status at Alice, so it also works if the status tag is public. In the other direction, hiding even the positive hit gives the constant observation of `83fcc7d27`. With no observation, a uniform pair has vanishing information from any sublinear message, by the first step of (3), even if both positions are known before answering. The fixed-pair radius $`1/2`$ of that example then exceeds (2). The three prices in (1) all use the original intermediate observation law.

## Verification and scope

The tables were found by finite linear programming. [Python](i20-value-threeprices.py) checks the rational rows, causal constraints, weighted event coefficients, positive tag control, classification probabilities and common-error comparisons with exact arithmetic. [Lean](i20-value-threeprices.lean) proves the weighted causal dual and the strict tolerance inequalities from their scalar premises, using only `propext`, `Classical.choice` and `Quot.sound`. The information bounds and code analysis are handwritten. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-threeprices.py
file="$PWD/metrics/information-dec20/i20-value-threeprices.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The exact values of the two positive rates remain open. Both strict inequalities use slack, so the construction also applies to tolerances in a neighborhood of (2).
