# A matching control passes the entire two-bank test at low rank

**Limit of the transfer.** Fix the layout of [(9)](../ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data) at `73ab94fe21d7abd7bf255eb951a7734bb458527d`. At integer radius $`R\ge1`$ a single signed graph reproduces all the scalar answers on that family and the neighborhoods specified below. It retains the full set of winning labels. In a displayed order its number $`G`$ of physical binary maxima and maximum crossing rank $`w_*`$ satisfy

```math
G=O(n^3\log(2nR)),\qquad w_*\le 8,\qquad
\sum_k r_k\le G w_*=O(n^3\log(2nR)).                         \qquad (1)
```

This is $`o(D^2)`$ for $`\log(2R)=o(n)`$, including **every polynomial radius**, with $`D=n(n+1)/2`$. The test therefore cannot on its own prove a quadratic static sum or product for all polynomial budgets. The control is an explicitly tagged **cardinality-one matching on a star**. It has no correctness guarantee on the rest of the integer cube. In particular this is not a counterexample to a lower bound with the full-cube promise.

## What is visible in the prices

There are $`t`$ selectors $`y_i`$, $`q`$ flags $`z_j`$, two banks $`\xi,\eta`$ of $`m`$ bits each and at least one spare bit $`u`$, as in the source. Let $`A,C`$ have binary rows $`a_i^\top,c_j^\top`$. Write

```math
\begin{aligned}
\Psi&=(\mathbf1^\top y-1)^2+(\mathbf1^\top z)(\mathbf1^\top z-1)
       +\|\xi-A^\top y\|_2^2+\|\eta-C^\top z\|_2^2
       +\sum_{\rm spare} x_l,\\[0pt]
W&=P(1-\Psi)+\xi^\top X\eta-y^\top Y z .
\end{aligned}                                                \qquad (2)
```

Take any integer price vector $`w`$ within infinity distance $`\Delta\ge0`$ of the expanded coefficients of (2), with $`\|w\|_\infty\le R`$. Require

```math
P\gt \sum_{ab}[X_{ab}]_++\sum_{ij}[-Y_{ij}]_+ + 2D\Delta.      \qquad (3)
```

Here $`[v]_+=\max(0,v)`$. This includes the original positive $`X`$, $`Y=AXC^\top`$ with $`\Delta=0`$, and allows independent perturbations of **every** singleton and pair within the stated slack. When $`\Psi\ne0`$ the score at $`w`$ is at most the two positive sums in (3) plus $`D\Delta`$. A selector alone with its data scores at least $`P-D\Delta`$. Consequently all possible winners are in the explicit list of $`t(q+1)`$ words

```math
(e_i,0,a_i,0,0),\qquad (e_i,e_j,a_i,c_j,0).
```

Assign one edge of the star to each label in the list. Its binary tag $`b`$ is that word. All its bits are constants or thresholds on the original integer prices. Indeed $`w_{y_i\xi_a}+w_u`$ differs from $`2P A_{ia}-P`$ by at most $`2\Delta`$, and $`w_{z_j\eta_b}+w_u`$ gives the analogous flag test. Thus the threshold at zero is exact. No value of $`P`$, array, list of answers or perturbation is given as advice. The graph uses only the fixed layout and radius. The weight of the edge is the actual score of its tag at $`w`$. Maximizing over one-edge matchings gives exactly the required scalar. All ties are precisely the maximizing edges, including every edge on the unperturbed central family.

## Finite integer edge weights

For clarity, the following calculation works on any such star with $`n`$-bit edge tags whose bits are constants or thresholds of integer raw affine readings. Write $`w_{ii}`$ for singleton $`i`$, keeping $`w_{ij}`$ for $`i\lt j`$. The desired edge weight is $`\sum_{i\le j}b_i b_j w_{ij}`$. The following hinge pairs are exact on their indicated domains.

```math
\begin{aligned}
\beta(v)&=[3v+2]_+-[3v+1]_+=\mathbf1_{\{v\ge0\}}
                          &&(v\in\mathbb Z),\\[0pt]
M_b(v;K)&=[v+K(b-1)]_+-[-v+K(b-1)]_+=bv
                          &&(b\in\{0,1\},\ |v|\le K).
\end{aligned}
```

Use $`U=nR`$, $`L=\lceil\log_2(2U+1)\rceil`$, $`B=2^L`$ for integral $`R`$. Set $`K=B^n`$. Starting with the constant $`\sum_{j=1}^n B^{j-1}U`$, add for each row $`i`$ the single pair $`M_{b_i}(\sum_{j\ge i} B^{j-1}w_{ij};K)`$, regenerating the bit just before the pair. The magnitude of its raw argument is at most $`R(B^n-1)/(B-1)\lt K`$. The resulting scalar is

```math
Z=\sum_{j=1}^n B^{j-1}D_j,\qquad
D_j=U+\sum_{i\le j}b_i w_{ij}\in\{0,\ldots,B-1\}.             \qquad (4)
```

Process this integer from the highest bit to the lowest. At exponent $`h`$ the remainder $`v`$ lies in $`[0,2^{h+1})`$. Subtract $`2^h\beta(v-2^h)`$, leaving an integer in $`[0,2^h)`$. Accumulate the same bits at powers $`2^{h\bmod L}`$ within each successive group of $`L`$ bits. This recovers $`D_j`$ in descending $`j`$. Add $`M_{b_j}(D_j-U;U)`$ to the edge score and clear the digit accumulator, again regenerating the bit of the tag. The score is exactly the claimed quadratic reading, including the singleton terms since $`b_j^2=b_j`$.

The standard bit-extraction idea is already explicit in [Bartlett, Harvey, Liaw and Mehrabian, Lemma 13, JMLR 2019](https://jmlr.org/papers/volume20/17-612/17-612.pdf#page=8). Here the input to extraction is formed from the supplied edge tag and the raw price rows. There is no table of precomputed matchings. Coefficients of $`O(nL)`$ bits suffice in these displayed affine updates. Large magnitudes are allowed by the question.

## Formal cut accounting

This is a fixed acyclic graph. Unroll the prescribed loops and fold the star maximum starting at the first edge, using one positive part of the difference for each subsequent edge. The bound per edge is $`4n`$ hinges for (4), $`2nL`$ for extraction and $`4n`$ for selecting the unshifted digits. Each use of $`\beta`$ or $`M_b`$ pays for both hinges. Recomputing a tag bit is charged afresh. Thus $`G\le t(q+1)(8n+2nL+1)`$.

At all times keep only the preceding maximum, the current packed scalar or remainder, the digit accumulator, the edge score, the current tag bit and the two temporary hinge values of a pair. One further slot suffices for an affine update. Row sums use fresh raw wires. A pair can be processed one hinge at a time with the first value retained. All updates between hinges are affine. Fix the order of this unrolling. At a cut replace **all** hinge outputs by formal independent variables. Each retained slot is affine in the raw inputs and formal past outputs. All suffix gaps are affine in these slots, the raw inputs and the formal future outputs. By substitution the past-to-suffix block of the gap matrix factors through the at most eight slots. This proves the rank claim without counting just the number of realized states. It is enough to give one order to defeat a claim universal in the order.

The first differing bit of two packed integers forces opposite **strict** signs at both threshold hinges for that bit. For example, order the two data banks after selectors and flags. Increase one $`X_{ab}`$ by one at a tied center, updating $`Y=AXC^\top`$ with the same $`P`$. Choose $`A_{ia}=1`$ and take enough slack and radius. For the no-flag label of selector $`i`$ the digit at $`\eta_b`$ increases by one. Compensation changes only flag digits. All output labels still tie, but there is no common formal binary choice for these two evaluations. The digit test is not a real interpolation identity. This is exactly the step lost by passing from a real neighborhood to the integer samples. The [earlier reversal argument](../finite-reversal/records.md) at `11b74064e5f032f3b2fba2c3ecbff8a44a68922c` can charge differing signs. A large number of such sign changes need not mean a large static crossing rank.
