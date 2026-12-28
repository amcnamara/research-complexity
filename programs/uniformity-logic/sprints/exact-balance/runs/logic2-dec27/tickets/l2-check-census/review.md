# CHECK of the three length census assertions

**Confirmed under the decision obligation.** The claim is an equivalence of existence statements. Each procedure has one time constant for all inputs. No estimator is assumed available unconditionally.

| Implication | Verdict | What it uses |
| --- | --- | --- |
| (ii) implies (i) | Confirmed | A fixed table's normalized error is bounded by the supremum at the same length. The procedure and clock are unchanged. |
| (i) implies (iii) | Confirmed | Two legal delayed tables isolate one length exactly. For each fixed source and compact positive interval the set of queried tables is finite. Their mixed scales are bounded multiples of the target scale. |
| (iii) implies (ii) | Confirmed | The exact short-history charge is uniform. On remaining lengths a clipped error has a summable bound in the offset and a vanishing bound in the table length. Pointwise convergence at each fixed offset suffices. |

**Review boundary.** I checked the default nine-file scope of `l2-decide-census` at `89f9e1de27be716996a0f8f5e3fec8776de91c21` with `git show` and matched all recorded digests. In this reused session I had seen the program, the explicit CLOCK layout, prefix work, graph reviews, index leads and related literature. I could not exclude incidental census exposure. I did not recall a prior review of this proof. I froze the test and exposure at 01:12:33 UTC on 28 December 2026 and pinned at 01:12:59 UTC. I tested adjacent lengths, parity, duplicate times and initial and last-tick success, and looked for loss of uniformity through very slow description growth. The [independent controls and replay](checks.md) describe the coverage.

## Observations being compared

Use the [published table grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) in the assignment. The table length $`k=|e|`$ is distinct from the tape count. The input word has length $r$, distinct from the alphabet size. A frame for a string of length $r$ uses $`2r+1`$ bits. The two frames and the all-ones suffix give the exact mixed length $L$. The frames determine the two strings and the suffix uniquely. Invalid encodings add nothing.

Let $`A_e(r,a)`$ count words having any accepting time from zero through $`H=2^a`$ inclusive. A word with multiple accepting histories contributes one. Write

```math
T_e(L)=\sum_{\substack{j,c\ge0\\[0pt]2j+c=L-2k-2}} A_e(j,c),
\qquad S(L)=2^{L/2}/\sqrt L\quad(L\ge1).
```

In (i) and (ii) the absolute error divided by $`S(L)`$ tends to zero with clock $`2^{O(L+1)}`$. In (i) this holds separately for each fixed valid table. In (ii) take the supremum over tables before the limit. In (iii) the absolute error divided by $`2^r`$ tends to zero for each fixed valid table with clock $`2^{O(r+1)}`$. Take the supremum over all $a$ with $`H/(r+1)`$ in any fixed compact subinterval of the positive reals, using zero on empty slices. No interval, rate or advice is provided.

## From a mixed bin to a single deadline

I checked the [delayed table argument](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/isolate.md) by computing the last visible original tick in each bin.

**Physical clock.** With integer $`g\ge3`$ and $`D\ge4`$, the preparation on a word of width $j$ costs $`P=g(j+1)`$. A scan of $j$ bits and the first blank costs $`(g-1)(j+1)`$. The first tick can mark the origin because at least two ticks are available per symbol. A marked symbol retains its value. The return costs $j$ left moves and a final stationary tick restoring the symbol, including at a marked blank on empty input. At this point all original tapes and positions are exactly as at input. A source accepting initially enters the new accepting halt on the restoration tick.

Concurrently a new tape marks its origin and advances once per $`D-1`$ ticks, keeping the residue in the state. Set $`P=(D-1)n+m`$ with $`0\le m\lt D-1`$. Its head is $n$ cells from the marker. Each of the next $n$ source rows takes one tick while this head moves left. At the marker the next row takes $`D-m`$ ticks, then every row takes $D$. The residue survives the unit ticks. This includes $`n=0`$. The waits preserve all scanned symbols and heads, with a chosen source row remembered. Its joint write and move occurs only on the last tick. An original illegal left move still blocks there. The sole accepting halt has no outgoing row. Except for initial acceptance, only the actual row tick can reach it. Projecting away the waits and the extra tape therefore gives exactly the legal accepting histories, allowing duplicates.

This is a finite explicit table. For each wait one needs only the selected row's literal tuple. Preparation sees blanks on other original tapes. Every counter ranges over a polynomial in $`k+g+D+1`$ and their number is fixed. The row choices are bounded by $k$ and the number of original tapes is at most $k$. Listing all triples and all unary indices, including new states, costs polynomial in those numeric parameters. There is no enumeration of arbitrary read tuples across the tapes.

**Inverse timing test.** At a budget $M$ the visible original ticks form an initial segment. Its last element is

```math
J(P,D,M)=
\begin{cases}
-1 & M\lt P,\\[0pt]
M-P & P\le M\le P+n,\\[0pt]
n+\lfloor(M-P-n+m)/D\rfloor & M\gt P+n.
\end{cases}
```

The sentinel means no tick is visible. After the unit ticks, each further row consumes $D$ ticks except that the first receives a discount of $m$. Substituting the decomposition of $P$ reduces the last expression to $`\lfloor M/D\rfloor`$. In the middle range $`(D-1)(M-P)\le P`$. Hence for $`M\ge P`$ the cutoff is the lesser of $`M-P`$ and $`\lfloor M/D\rfloor`$. This derives the comparison on entire sets of times without matching histories across words.

**Scale choice.** Put $`R=r+1`$, $`p=\lceil\log_2 R\rceil`$ and $`U=2^p`$. Reading the parent's signed index as $`a-p`$ gives the integer choices

```math
b=2+\max(0,p-a),\quad D=2^b,\quad q=2^{\max(0,a-p)},\quad
B=DH=4qU,\quad 4qR\le B\lt8qR .
```

The delays use $`g=3q`$ and $`g=8q`$. Denote the resulting tables by $`e_-`$ and $`e_+`$, with actual lengths $`k_-`$ and $`k_+`$. At $`L_\pm=2k_\pm+2+2r+a+b`$ both sums run over the same widths. The deadline $`M_j`$ is $B$ at $r$, multiplied by four for each step to a shorter width and divided by four for each step to a longer active width.

* For $`j\lt r`$ both preparations cost at most $`8qR\le2B\le M_j/2`$. Both cutoffs equal $`M_j/D`$.
* At $`j=r`$ the shorter preparation costs at most $`3B/4`$, leaving at least $`B/4\ge H`$. Its cutoff is $H$. The longer preparation exceeds $B$.
* For $`j\gt r`$ even the shorter preparation exceeds $`B/4\ge M_j`$. Both cutoffs are negative.

This checks both parities, including a last active deadline of one or two. Intersect each initial segment with the word's set of accepting times and take the nonemptiness bit before summing. Therefore

```math
T_{e_-}(L_-)-T_{e_+}(L_+)=A_e(r,a).
```

**Uniformity on a compact interval.** For the proof only, take an integer $`C\ge1`$ with $`R\le CH`$ and $`H\le CR`$ throughout the interval. If $`a\le p`$ then $`q=1`$ and $`DH=4U\lt8R\le8CH`$. Otherwise $`D=4`$ and $`qU=H\le CR\le CU`$. Thus $`D\lt8C`$ and $`q\le C`$ in both cases. The descriptions depend just on $e$, the choice of delay and these bounded parameters. [Bands.lean](Bands.lean) verifies this finite range and the scale inequalities. The actual code must use a fixed construction for each such tuple, independent of the input length. The table prescription admits that choice.

Both query lengths grow at least as $`2r`$ and are $`2r+O_{e,C}(\log(r+2))`$. In particular

```math
\frac{S(L_\pm)}{2^r}=2^{k_\pm+1}\sqrt{B/L_\pm}
```

is bounded for the fixed source and interval. The maximum of the normalized errors over the resulting finite set of codes tends to zero, even at different growing argument lengths. The triangle inequality now gives (iii) after subtraction and clipping to $`[0,2^r]`$. Opposite signed errors cause no difficulty.

**Common time constant.** Read $r$ first. Use bounded scans to return zero if $`a\gt r`$ or $`k\gt r`$. For the remaining cases $`D\lt8R`$ and $`q\le2^a\le2^r`$, so even the full unary construction fits $`2^{O(r+1)}`$ with absolute exponent. Return zero if either query length exceeds $`4R`$. Otherwise both calls fit the required clock. Even a signed binary output as long as that clock permits has polynomial processing cost in its bit length, still within a single exponential. All guards eventually pass for the given fixed table and compact interval. In particular the possibly very large constants in the accuracy argument never become coefficients of $r$ in the time exponent.

## From individual deadlines to the uniform mixed estimate

For the [reverse implication](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/uniform.md), read $L$ first. As soon as $`2k+2\gt L`$ is forced by a partial scan the bin is empty. Otherwise all table and numeric fields used in this direction are bounded by $`L+1`$.

I checked the [short-history charge](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) directly. When $`(k+1)2^c\le L`$, there are at most $k$ rows plus a possible stop, so the number of padded histories per word is at most $`2^{(k+1)2^c}\le2^L`$. The syntax, number of tapes, visited lengths and time cap here all admit polynomial verification cost per specified history in $`L+1`$. Initial success is included, and each word is charged once for nonemptiness. Multiplying the cost by at most $`2^j`$ words and at most $`L+1`$ pairs still gives $`2^{O(L+1)}`$. This is the only part of the short-history dependency needed here.

All other pairs use the same procedure from (iii). Its time bound holds even off the accuracy window. Each output is clipped to $`[0,2^j]`$. The raw output processing fits the clock, while the sum after clipping uses $`O(L+1)`$ bits. This proves the common time claim. The [uniform limit proof](limits.md) treats every remaining offset and bounds even arbitrarily slow growth in $k$. It gives (ii) without choosing a window size or knowing a convergence rate. Finally, restricting (ii) to one valid table gives (i) directly.

## What follows

The cycle proves exactly the three-way equivalence for the inner word counts. The comparison is additive and asymptotic. Its normalized mixed supremum ranges over one table at a time. It does not permit adding the errors over all descriptions. The single-deadline assertion leaves the table fixed and the ratio inside each chosen compact interval. Neither growing descriptions in that assertion nor escaping ratios are required.

The earlier [prefix observations](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md) and [exact history correspondence](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/census.md) concern different observables. Neither is a premise. This review gives no verdict on separate examples outside the quantifiers, aggregate prefixes, existence of the procedures, individual decisions or a graph compiler. An allowed error may exceed a single word. [Verification limits and source comparisons](checks.md) are separate from the verdict.
