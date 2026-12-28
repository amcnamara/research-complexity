# First counts that cannot be repaired cheaply

Let $`N=B-1`$, $`L=\log_3(1/\eta)`$. Write $`F(k,v)=kD_3(1/2+v/(2k)\Vert3/4)`$ with binary divergence in base three. Use the [two score levels (3)–(4)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/scale.md#two-score-levels). In each row $`x=3/2-w`$, and $`a\gt2x`$ solves $`F(a,x)=1/2`$.

| Ladder after [refinement](refinement.md) | $w$ | $a$ | Information granted in the lower bound |
|---|---:|---:|---|
| Marked | $y$ solving $`F(a,y)=1`$ | $`a_V=8.199307548\ldots`$ | Exact top parity early |
| Unmarked | $`1/10`$ | $`a_I=8.344911539\ldots`$ | Independent early crossover $`p=\eta^{1/10}/2`$ |

Put $`d=a_I-a_V\in(0,0.15)`$. Bound the average horizontal cost in the auxiliary experiment with $`\xi=\eta^2`$ in (1). Take a uniform ladder, then a uniform crossing on that ladder. Let $`k,J`$ be the first and second counts at this crossing, summing both horizontal edges. Define $`\Delta=(aL-k)_+`$ with the relevant row and set

```math
D=\begin{cases}
\Delta &\text{marked},\\[0pt]
\Delta+\min(\Delta,dL)&\text{unmarked}.
\end{cases}
\qquad
\mathbb E J\ge\mathbb E D-o(L). \qquad (9)
```

The second term on the unmarked row is essential. Merely using the independent and visible optima separately would allow the first list to depend on the label. We prove (9) for sufficiently large $n$ at each small slack, with an error divided by $L$ tending to zero as slack tends to zero.

## One error vector and one actual list

Use the uniform word and (8). Write $E$ for the word XOR all potential reader answers determined by the single report and independent protocol tapes, with reader tapes coupled across questions. For report length $b$ the entropy of $E$ is at least $`(m-b)\ln2`$ by conditioning on the report and tapes. Its expected weight is at most $`m(1/3+\eta)`$. Relative to independent Bernoulli $`1/3`$ errors the cross entropy increases by at most $`m\eta\ln2`$ over the reference entropy. The total divergence is thus at most $`2m\eta\ln2`$. Entropy subadditivity and convexity give divergence at most $`4B\eta\ln2=O(1)`$ on the top row of a uniform ladder. Consequently for $`s=\lfloor N/(100L^3)\rfloor`$,

```math
\Pr(\text{some top interval of length at least }s
\text{ has at least half errors})=O(1/s)=O(L^3\eta). \qquad (10)
```

Indeed its reference probability is at most $`B^2\exp(-s/18)`$, and event probability $u$ against reference probability $v$ costs at least $`u\ln(1/v)-\ln2`$ divergence. The interval may be chosen from the records.

Condition on tapes and $W$. The marked parities can be given exactly with the first replies. Simulate their shared flips with independent tapes. Keep all original costs and choices. Unmarked hints have independent errors. A test estimator also gets the anchors and rungs. Top horizontal bits are then independent fair bits, and bottom replies adjust to noisy copies of them. Given the rungs, the two late endpoint parities on the ladder together reveal only the XOR of its top horizontal bits.

At a fixed first history including these revelations, select two ordered groups of crossings on the tested ladder separated by at least $s$ sites. Reveal the remaining crossing truths after selection. Each intervening top answer can vote for the first group's XOR using the anchor and the revealed differences. Its majority failure is covered by (10). The [fixed-record risk identity (14)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/converse.md#conditional-risk-with-the-actual-second-list) applies row by row. Remove the likelihood of that ladder's early parity, leaving its product posterior and fresh second observations under the **unchanged** list. Write $`P_*`$ for this law, $r$ for the lesser outside XOR probability at the first record and $`b_1,b_2`$ for the two groups' lesser XOR probabilities after second replies. Conditional risk for the test is at least

```math
\max(r,e)\ \mathbb E_*\min(b_1,b_2),
\qquad e=0\ \text{on marked ladders},\quad e=p\ \text{elsewhere}.
\qquad (11)
```

For clarity, if the groups have odd probabilities $`u,v`$ under $`P_*`$, the smaller masses in the two exact combined parity cells are $`\min((1-u)(1-v),uv)`$ and $`\min((1-u)v,u(1-v))`$. Their sum is $`\min(b_1,b_2)`$. Averaging over the revealed outside bits gives each cell a likelihood at least $`e+(1-2e)r`$ and normalization at most $`1-e`$. This proves (11) including the exact case. Other ladders cannot further distinguish these two local alternatives given the fixed record. All virtual late data in (8) are simulated from the auxiliary observations and independent coins.

## A deficient class has simultaneous survivors

Fix any $`0\lt\tau\lt1`$. Classify crossings by row of the table and first count $`k\lt aL`$, over the uniform crossing, tape and refinement. These classes are determined before the independent word and noise. There are $`O(L)`$ classes and each $`D\le9L`$. Classes of frequency below $`L^{-2}`$ therefore contribute $`O(1)`$ to $`\mathbb E D`$. In every other class we claim $`\mathbb E[J\mid\text{class}]\ge D-\tau L`$ eventually. This suffices for (9).

Suppose the claim fails for a class of frequency $`f\ge L^{-2}`$. Then $`\Delta\ge\tau L/2`$. Within this class Markov gives $`\Pr(J\le D)\ge\tau/9`$. Call a position a hit if the absolute first score is the attainable magnitude $v$ nearest to $`kx/a`$. For its probability $P$, the [first-count estimates (16)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/converse.md#a-first-count-with-many-inexpensive-survivors) give

```math
P\gtrsim L^{-1/2}\sqrt\eta\,3^{0.055\Delta},
\qquad P3^{-v}\gtrsim L^{-1/2}\eta^{1/2+x}3^{\lambda\Delta},
\quad
\lambda=\begin{cases}
0.213 &\text{marked},\\[0pt]
0.225 &\text{unmarked}.
\end{cases} \qquad (12)
```

These follow from Stirling on the positive score, the identity $`F(k,-v)=F(k,v)+v`$, and homogeneity, with bounded rounding loss. Bounded counts including zero are covered by adjusting constants. The second gain before weakening is $`(1/2+x)/a`$, exceeding $`1.9/8.35\gt0.225`$ on the unmarked row. On marked ladders the analogous probability $Q$ at magnitude nearest $`kw/a`$ is at least a constant times $`L^{-1/2}\eta\,3^{0.10\Delta}`$ by $`F(a,w)=1`$.

Given the design, tapes and refinement, hit indicators are independent before observing the replies. They use disjoint paid noise. The sum of their mutual informations with the selected list is at most its entropy, at most $`m\sqrt\eta\ln2`$. Each second count is a function of that list and the design. Retain only the hit term in mutual information and average within the class. Joint convexity, using that $P$ is constant over members, bounds the binary divergence of the conditional probability of $`J\le D`$ on a hit from its class baseline by $`m\sqrt\eta\ln2/(nNfP)=o(1)`$. Thus at least a $`1/L`$ fraction of hits in probability survive with $`J\le D`$.

For detail on the simultaneous events, the number of survivors on a uniform ladder has mean at least $`NP/L^3`$. Dropping the second filter bounds its second moment by $`(NP)^2+NP`$. Discard designs on this ladder with fewer than $`N/(4L^3)`$ class positions, losing at most $`NP/(4L^3)`$ in mean. Cauchy–Schwarz gives probability $`\gtrsim L^{-6}`$ of at least $`NP/(2L^3)`$ survivors on a remaining ladder. No interval of $s$ crossings holds $`NP/(10L^3)`$ hits except at probability at most $`N\exp(-c NP/L^3)`$ by a binomial tail. On marked ladders reserve one crossing of the magnitude defining $Q$. Its absence on eligible designs has probability at most $`\exp(-NQ/(4L^3))`$. Both losses are $`o(L^{-6})`$ by the linear deficit. Remove the reserve from consideration and take the first and last $`\lfloor NP/(12L^3)\rfloor`$ survivors. These groups have the required separation by the interval estimate. No independence conditional on the selected list was used.

The lesser probability of an independent XOR with lesser bit probabilities $`r_j`$ is $`(1-\prod_j(1-2r_j))/2`$. It dominates each $`r_j`$ and a constant times $`\min(1,\sum_j r_j)`$. The reserve ensures $`r\gtrsim\eta^w`$ on marked ladders. On unmarked ladders $`e=\eta^w/2`$. Thus (11) always supplies a factor at least of order $`\eta^w`$ on these histories.

## Why the extra second reads still leave uncertainty

Work under $`P_*`$ on those records. Individual lesser probabilities at absolute score $z$ are $`1/(1+3^z)`$. All events below concern fresh independent experiments at the already fixed second counts $`j=J`$. Use the nearest attainable score with either tie rule consistent with the stated sign. Constants absorb rounding, including bounded $j$.

**Marked, or unmarked with $`\Delta\ge L`$.** Take absolute second score nearest $`j/10`$. It has probability $`\gtrsim L^{-1/2}3^{-0.09D}`$ by $`F(1,1/10)\lt0.09`$ and every such position has terminal lesser probability $`\gtrsim3^{-v-0.10D}`$. Here $`D=\Delta`$ on marked ladders and $`D\le1.15\Delta`$ on the other row. In each group the mean count is exponentially large because $`L/2+0.055\Delta-0.09D\ge0.09L`$. With probability tending uniformly to one both groups have at least half the lower estimate for this mean. In the sum of terminal lesser probabilities the exponential gain in (12) loses at most $`0.19D`$. What remains is at least $`0.005\Delta`$ in both cases.

**Unmarked with $`\Delta\lt L`$.** Here $`v\ge1.2L`$ eventually, $`D\le1.15L`$ and $`D\le2\Delta`$. Take a second score in the direction **opposite the preferred first bit**, of magnitude nearest $`j/4`$. Conditional on that first bit being true, an event of posterior probability at least half under $`P_*`$, this score has mass $`\gtrsim L^{-1/2}3^{-0.285j}`$ since $`F(1,-1/4)\lt0.285`$. Its terminal lesser probability is $`\gtrsim3^{-v+j/4}`$. Partition each group by $j$ and take a largest part, losing at most a factor $`O(L)`$. This keeps both exponents at the **same** $j$ in each part. The mean count there grows exponentially since $`L/2-0.285D\gt0.17L`$. Again both counts reach half the lower estimate with high probability. The net exponent loss is at most $`0.035j\le0.07\Delta`$, easily leaving $`0.005\Delta`$.

Combining (12) and the group sizes, both sums are therefore at least a constant times

```math
L^{-5}\eta^{x-1/2}3^{0.005\Delta}. \qquad (13)
```

This lower estimate tends uniformly to zero because $`x\gt1.35`$ and $`\Delta\le8.35L`$. Use the XOR bound, (11), and $`x+w=3/2`$. Averaging over the selected first histories, the probability in (10) must be at least of order $`L^{-11}\eta\,3^{0.005\Delta}`$. This contradicts (10) for $`\Delta\ge\tau L/2`$. Hence the claim for frequent classes holds. Sending $`\tau`$ to zero proves (9).
