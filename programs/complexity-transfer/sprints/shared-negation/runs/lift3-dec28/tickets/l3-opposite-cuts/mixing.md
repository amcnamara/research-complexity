# The bypass must mix the two sides or change often

Use [the cube hidden from the queries](cuts.md#a-cube-on-which-every-answer-passes). Choose $d$ with $`Q\lt 2^d`$ and $`d\le m/2`$. Put $`n=m-d=\Theta(P)`$. After the reserved positions have been fixed at any unhit orientation, hold the hard product at bottom. The remaining $n$ pairs give the **whole** set intersection decision
```math
                       D(x,y)=\bigvee_{i=1}^n(x_i\land y_i).
```
One side controls each site's two repeated ports and the other its leaf port. Even the choice of which side gets which endpoint can be made separately at each site, after inspecting the decision. No promise on $x,y$ remains. The protected signals are fixed.

## Tradeoff with an interactive computation

Let $F(x)$ consist of any part of the [ordered unprotected cut](cuts.md#the-physical-cut) that depends only on the first side on this cube. It can include **all** such coordinates, with arbitrary dependence, orientation and common producers. More generally any function of the cut independent of $y$ suffices. Give this vector to both parties for free. Let a deterministic binary protocol compute the decision from the two local inputs with $b$ more bits, including the answer if needed so each transcript leaf gives a common answer. It suffices to make the second party compute the decision privately. In the latter convention the leaf answer can depend on $y$ as well as the transcript and free vector. In particular all second-side observations are free and the continuation after the physical cut can be simulated locally once its inputs are known. The protocol and all these choices may be different for every placement and reserved orientation.

For $`0\lt p\lt1`$ take independent first-side bits $`X_i`$ of bias $p$. Denote binary entropy by $`h_2(p)`$ and Shannon entropy in bits by $`\mathcal H`$. On input $`(X,\overline X)`$ let $`\Pi`$ be the extra transcript. Write
```math
 b(p)=\mathcal H(\Pi\mid F(X)),\qquad
 B=\int_0^1\frac{b(p)}{h_2(p)}\,dp .
```

Let $`H_x`$ be the **mean** number of changes of $F$ on a uniform increasing maximal chain of the first side. Each step turns on a logical permission, changing at most two raw ports. Both sides and the common background are chosen once, with the second side held fixed throughout the chain. Then
```math
 \begin{aligned}
 H&\ge H_x\ge n-B\\[0pt]
 &\ge\int_0^1\max\left(0,n-\frac{b}{h_2(p)}\right)\,dp.
 \end{aligned}
 \qquad (5)
```
Here $H$ is the maximum number of joint changes on a single comparable chain from the cut test. Taking $y=0$ keeps the answer negative throughout. Taking $y$ all ones keeps it positive except at the start, losing at most one change if one requires a positive chain. In particular a large mean is a lower bound on **one actual chain**. If $B=o(n)$ then a random chain has $n-o(n)$ changes with probability tending to one, by Markov's inequality applied to the deficit.

### Cost of a fiber

Within each $F$ value the distinct first-side inputs must have different transcripts on $`(x,\bar x)`$. Otherwise consider two different inputs $x,x'$ giving the same transcript. Each cross input with the second component from the other diagonal yields that transcript by induction on messages. Both cross answers must be zero, even if the final answer is private to the second side. At least one cross pair intersects. This is the [disjointness fooling set](https://arxiv.org/pdf/1509.06257v1#page=68) applied **within** the fiber. Hence
```math
 \mathcal H(X\mid F(X))=b(p)
         \le\min(b,n h_2(p)).
 \qquad (6)
```
Indeed the transcript is deterministic there and a binary protocol of depth $b$ has at most $`2^b`$ leaves for fixed $F$. The same bound with $b$ replaced pointwise by the expected length on these diagonal inputs follows by the binary tree entropy bound, or by summing the entropy of the next bit at each visited internal node. In particular the inequality can use actual communication with repeated values and correlated wires.

### Counting edges

Write $`I_i(p)`$ for the probability over all other first-side bits that toggling position $i$ changes $F$. Conditional on those bits, observing $F$ either determines $`X_i`$ or leaves its law unchanged. By the chain rule and conditioning on all remaining positions,
```math
 b(p)=\mathcal H(X\mid F(X))
 \ \ge\ \sum_i\mathcal H(X_i\mid F(X),X_{-i})
 \ =\ h_2(p)\left(n-\sum_i I_i(p)\right).
 \qquad (7)
```
For a second derivation, encode a word sequentially given its fiber. At each coordinate use the ratio of the remaining compatible probability mass after seeing that bit to the mass before. The negative log costs telescope to the log of the fiber mass divided by the word mass. On an edge whose endpoints have the same label the two true next-bit probabilities sum to one, since the preceding bits agree. Their expected log cost at bias $p$ is at least $`h_2(p)`$ by the two-term log inequality. The other edges have nonnegative cost. This is the calculation of [Price.lean](Price.lean) with a change of log base.

No independence of the signals, injectivity on one layer, or monotonicity of the individual decoder functions is used. The integral of $`p^t(1-p)^{n-1-t}`$ is $t!(n-1-t)!/n!$ by integration by parts. This is exactly the probability that a given set of $t$ positions precedes $i$ in a uniform permutation, with all others following it. Thus $`H_x=\int_0^1\sum_i I_i(p)\,dp`$. Equations (6) and (7) give (5), including convergence near the endpoints. The integral measures the input information supplied on a family of diagonal laws, with a different normalization at each bias.

The additive form $`H_x+B\ge n`$ is sharp for the local decision experiment. Export any $j$ first-side bits directly and transmit the remaining $n-j$ bits. With the second party holding its own input this gives equality for every $p$ in (7). If one wants a cut with joint height exactly $j$ on $y=0$, export also the second-side bits and the OR of the remaining pair products. A first-side message of $n-j$ bits suffices to supply the latter. On that chain it is identically zero. This is a control on the restricted interface. Global optimization is a separate question.

## Count physical gates that mix the sides

After the protected values and other constants are substituted, stop at all unprotected marks and their ancestor taps. Keep the entire upstream calculation of this cut, including every paid raw path, and discard unused nodes. Classify gates by which of the two sides can reach them syntactically. Both sides reaching a gate makes it mixed. Let $g$ be the number of **distinct binary mixed gates** in this union of cones. Unary NOTs and arbitrary pure calculations may also be present.

Take all ordered coordinates with first-side-only cones for $F$. To supply any first-side-only tap its last digit suffices. Have the first party transmit the distinct values of first-side-only producers entering mixed gates. Each mixed binary gate has at most one such input, since two such inputs leave the gate pure. A mixed unary gate has none. Thus $`b\le g`$. One value can be sent once for all uses. The second party evaluates the mixed circuit, knows all its own signals and can now compute the decision locally, regardless of decoder size. This is one possible physical upper bound on the extra message. Any better interactive protocol works too. The same proof permits an arbitrarily complex shared library ahead of the marks if its needed joint output can be supplied at the stated cost. It does not suffice to count just the final wires of that library.

## Quantitative consequences

Write $`\epsilon=(1-b/n)_+`$. An explicit consequence of (5) is
```math
 H\ \ge\ \frac{n\epsilon^{3/2}}{4}.
 \qquad (8)
```
Indeed $`1-h_2(p)`$ is the relative entropy from a fair bit. Applying $`\ln t\le t-1`$ to its two terms gives $`1-h_2(p)\le4(p-1/2)^2/\ln 2\le8(p-1/2)^2`$. For $`|p-1/2|\le\sqrt\epsilon/4`$ the entropy is at least $`1-\epsilon/2`$, so the integrand in (5) is at least $`n\epsilon/2`$ there. If $b=o(n)$ the integral in (5) gives $n-o(n)$ by first keeping any fixed compact subinterval of $(0,1)$.

Combining with [the ancestor bound](cuts.md#the-physical-cut), a single ancestor-closed group of $r$ ordinary taps with $u$ ancestor NOTs in a decision with $k$ total NOTs satisfies
```math
 2(r+1)2^k \ \ge\ 2(r+1)2^u
 \ \ge\ \max\{h,n-B,n\epsilon^{3/2}/4\}.
 \qquad (9)
```
These are separate lower bounds on the maximum. The two chains need not coincide. For several interleaved groups replace $`(r+1)2^u`$ by the sum of their bounds. All conclusions use actual paths of a single separator, including the tests where the role of a pair can be exchanged after seeing the whole network.

* With $r=O(1)$ any fixed fractional deficit in $b$ from $n$ forces $`k\ge\ell-O(1)`$. A deficit of order at least $`n/\ell^{1/3}`$ suffices for $`k\ge\ell-L/2-O(1)`$. A deficit $`n(L/\ell)^{2/3}`$ gives $`k\ge\ell-L+\log_2 L-O(1)`$. Use $b=g$ for the physical version. For general $r$ these bounds lose at most $`\log_2(r+1)`$ in the conversion.
* In terms of actual transmitted information, a deficit of order $`P/\sqrt\ell`$ in $B$ suffices for the midpoint at bounded $r$, and any $`\omega(P/\ell)`$ deficit gives an unbounded lower gain over the baseline. At height $`O(P/\ell)`$ the necessary costs are $`B\ge n-O(P/\ell)`$ and $`g\ge b_{\min}\ge n-O(P/\ell^{2/3})`$, where $`b_{\min}`$ uses all the free pure coordinates just described.
* Merely paying for gates at degree eight leaves this much mixing available. Even a single conjunction per pair and a binary OR tree give the exact pair decision at $2n-1$ gates on its own cube. They keep the export constant on each fixed-sign chain. The [full decision](branches.md) extends low variation to the joint tests on all the indicated placements, with no layout data and no failed sign elsewhere. The lower result does not force a deficit for general cheap raw computations.

The first two bullets are conditional bounds on every sufficiently large order meeting the hypotheses, at any fixed polynomial degree. They hold along any qualifying subsequence. They are independent of how the decoder is redesigned.
