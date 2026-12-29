# Paying for adaptive batches by their realized counts

**PRODUCT · circuit · candidate.** A trial can choose the next collection of components after reading the complete signed replies of earlier collections. One positive cut can follow the choices without enumerating possible histories. The sufficient budget below depends on the **conditional probabilities of the counts**, even though all the identities inside a batch are recovered. It also charges a signed drift of a single bounded scalar. In particular the drift vanishes under a conditional agreement test. Equal single-site marginals alone need care.

## The trial

Use the [experiment and full price](counts.md#experiment). Fix any laws on $`X,Y`$, $`1\le h=O(\ell)`$, and an integer $`1\le M\le P`$. After seeing the laws choose **one** following trial, used on both signs. It has no random inputs.

1. A batch produces a vector of $n$ positive bits of the word. The producer may also use an arbitrary Boolean computation of the full signed records of previous batches. Equivalently, with the earlier record fixed it is given by a positive circuit in the raw inputs, with the choice of circuit implemented and charged. The record includes the complete vectors. Stopping can be padded with empty batches.
2. Start with $`(0,1]`$. On the earlier record divide the current interval in order into subintervals indexed by possible counts $`k=0,\ldots,n`$ of the next vector. Use each interval open on the left and closed on the right. Zero lengths are allowed. Choose the subinterval of the **actual count**, carrying it and the entire new vector forward. Denote the final endpoints, midpoint and length by $`l,r,m=(l+r)/2,\pi=r-l`$. Even an empty interval has these numerical data.
3. The remaining computation uses the whole signed record and the raw bits positively. It may depend on an integer threshold $b$ supplied in both signs. Its answer at $b$ must be one for $`|z|\ge b`$ and zero for $`|z|\lt b-h`$. On the intervening $h$ weights it can give arbitrary bits. Call $`F_0(z)`$ and $`F_1(z)`$ their minimum and maximum over these weights' thresholds $`|z|+1,\ldots,|z|+h`$ at **this word**. It suffices to know $`F_0=1`$ on covered positives and $`F_1=0`$ on every negative. Errors will also be priced. The endpoint guards can always be added. No such guards are needed for signing the record.

There is a size condition below, including the divisions. The trial is an auxiliary description of actual **positive** circuits, without an extra sign supplier.

Set $`b_*(z)=\min(h,M\pi(z)/2)`$. Then

```math
 \begin{aligned}
 D+Mt\ \ge\ &
 M(\mathbb E_\mu m-\mathbb E_\nu m)\\[0pt]
 &+\mathbb E_\mu[b_* F_0]-\mathbb E_\nu[b_* F_1] .
 \end{aligned}\qquad (8)
```

There is a second inequality with the **same** midpoint term and the last line replaced by

```math
 \mathbb E_\nu[b_*(1-F_1)]-\mathbb E_\mu[b_*(1-F_0)]. \qquad (9)
```

Thus one can use either sign's length distribution. No conditioning of $t$ on even one record is assumed. No shared coupling has to survive two incompatible protocols.

## One positive circuit

Fix a phase $`0\le\theta\lt1`$ for the analysis and write $`[u]=\lfloor Mu+\theta\rfloor`$ in this proof only. For a cut $`1\le j\le P+M`$ abbreviate $`a=j-|z|`$. The desired path is the one for which

```math
                   [l]\lt a\le [r] . \qquad (10)
```

At any **true** record we must output one for $`a\le [l]`$ and zero for $`a\gt [r]`$. At the root handle these cases by raw count guards. At an internal node with corresponding subinterval endpoints $`l_k,r_k`$, compute

```math
 \begin{aligned}
 U &= \bigvee_{k=0}^n
       \big([K\ge k]\land[\,|z|\ge j-[l_k]\,]\big),\\[0pt]
 V_k &= [K\ge k]\land[\,|z|\ge j-[r_k]\,],
 \end{aligned} \qquad (11)
```

where $K$ is the actual batch count and comparison brackets denote bits. Return $`U\lor((\bigvee_k V_k)\land G)`$ with a **single** continuation $G$.

In fact $U$ tests $`a\le [l_K]`$ and the OR of the $`V_k`$ tests $`a\le [r_K]`$. If neither has decided the answer, $`V_K`$ alone is high. For $`k\lt K`$ the right endpoint is at most $`l_K`$ and for $`k\gt K`$ the count test fails. Therefore the actual count is known in both signs, and the opposite of batch member $i$ is the OR over $k$ of $`V_k`$ AND the test that the other members total at least $k$. The original member is its positive rail. At a decided node even arbitrary erroneous descendants have no effect. At an undecided node every newly signed wire is correct. This proves the forward computation inductively and justifies the final backward combination. It works for empty batches and repeated endpoints.

At the last node satisfying (10), use the terminal with $`b=j-[m]`$. For fixed $z$, all cuts through $`|z|+[m]`$ are high, and all above $`|z|+\min([r],[m]+h)`$ are low. On the remaining cuts the bit lies between $`F_0`$ and $`F_1`$. Hence the summed number of ones lies between

```math
 |z|+[m]+\min(h,[r]-[m])F_i(z),\qquad i=0,1 .
```

For (9) instead use $`b=j-[m]+h`$. The respective bounds are $`|z|+[m]-\min(h,[m]-[l])(1-F_i(z))`$. Although thresholds can be out of the raw range, the guards are well defined. Each cut has advantage at most $t$. Sum and average over the same uniform phase on both signs. The mean of $`[m]`$ is $`Mm`$ and either endpoint difference has the two adjacent integer roundings of $`M\pi/2`$ with that mean. Truncation at integer $h$ therefore has mean $`b_*`$. This proves (8) and (9). The integration is only an inequality between ordinary deterministic tests. It does not place a real-valued gate in a circuit.

### Physical budget

For every cut and phase count the cost of the positive producers, all targeting and routing, all signed history and endpoint computations translated into positive gates by De Morgan, and one terminal with the threshold selected from its signed history. A sufficient bound on this cost is $`o(P^5)`$, with $`\sum_i(n_i+1)^2=o(P^5)`$ for the allocated batch lengths. Indeed one global raw count table costs $`O(P^2)`$. Per batch a triangular table gives all thresholds. To form every opposite rail, append to the batch a unary list for $`n-K`$ decoded from $V$ and take threshold $n$ with each member omitted. The [fixed-threshold prefix and suffix calculation](counts.md#a-positive-computation-for-one-cut) costs $`O((n+1)^2)`$. A threshold selected by a signed number routed into the raw count table costs $`O(P+1)`$ more gates per endpoint. Require also $`P\sum_i(n_i+1)=o(P^5)`$, or charge a sharper implementation. Clip the terminal with the same table.

One concrete allowance is $`O(P)`$ allocated stages with $`O(P)`$ signals each and $`O(P^4)`$ gates in aggregate for the signed-record rules, producers and terminal. If every conditional split is given by rationals with common denominator for that stage of $`O(\ell)`$ bits calculated by the rule, the accumulated interval numerators and common denominator have $`O(P\ell)`$ bits. Schoolbook multiplication by the next short factor and addition at all endpoints fit $`O(P^3\ell^2)`$ gates here. To implement rounding for an arbitrary phase, all endpoint denominators after scaling are at most $`2^B`$ for known $`B=O(P\ell)`$, including midpoints. Distinct phase breakpoints have separation at least $`2^{-2B}`$. Every possible floor pattern is attained by some dyadic phase of $`2B+2`$ bits, by right continuity. Instead of long division per endpoint, comparing $`Mu+\theta`$ to all $`0,\ldots,M+1`$ by scaled integers and a shared dyadic denominator costs at most $`O(P^4\ell^2)`$ overall. Explicitly use $`u=N/D`$, compare $`MN`$ to $`sD-\theta D`$ after scaling, and compute the product with the phase **once per stage** for the common denominator, and once more at the end if doubled. All omitted signs in the raw input are implemented by (11). This example pays for arithmetic even when the history changes every model parameter.

Adaptive terminal examples include projecting by the span of observed enabled columns, simplifying on either side using any implication certified by the record, and solving the remaining small components as in [the projection test](components.md). There is also a version with components of $`O_C(\ell)`$ **positions** for any fixed $C$, including a large leading constant. With actual signed metadata, route the raw positive positions of each such component into slots, disable unused slots, and compute each component span bit on the band by [the shifted local test](universal.md#a-positive-escape-on-the-whole-native-family). Subtracting the local count is done by routing the outside positions to an outside count table using the metadata. Each selected raw position occurs once locally. The cleared-set construction can use metadata in both signs as fixed parameters during the local edits. There are at most $P$ components, and even one outside triangular table per component and the $`P^{1/4}`$ local states with polynomial in $`\ell`$ work each fit this allowance. The component split, bases and routing may depend on the earlier observations. A different rule can instead choose a polynomial positive circuit combining many such local predicates. Its selection must likewise be implemented.

## When the midpoint is free

At any history of positive length $p$ let $`w_k`$ be the fraction of the interval assigned to count $k$, and let

```math
 c_k=\sum_{a\lt k} w_a+w_k/2 .
```

The midpoint increment is exactly $`p(c_K-1/2)`$. It is zero at zero length as well. The following hypotheses are alternatives.

* If under each law the conditional mean of $`c_K`$ given the **full past** is $`1/2`$, summing conditional expectations gives $`\mathbb E_\mu m=\mathbb E_\nu m=1/2`$. This includes $`w_k`$ equal to the conditional probabilities of $K$ under both laws wherever the history occurs, since $`\sum_k w_k c_k=1/2`$ by expanding the square. At histories having mass on only one side just that law needs to satisfy the condition. The rule to compute the lengths still has to be small. No agreement on the identities given the count is needed. We call this the centered case.
* If only the conditional **means of the counts** agree on a history, equal length slots for consecutive supported counts can be centered by padding. For example with common integer mean $a$ and support in $`[a-d,a+d]`$, use $`2d+1`$ equal slots centered at $a$. Slots outside the possible range can be avoided by instead including fixed extra zeros and ones in the batch and shifting the counts. For nonintegral means one may split a padding slot fractionally at each end, assigning unused lengths to impossible counts. Explicitly use two extra signals, constant zero and constant one, and count only $`1,\ldots,n+1`$ as possible. Give these consecutive counts width $`1/(2n+2)`$ each and place their centers at $`1/2+(k-1-a)/(2n+2)`$. The two outside lengths are nonnegative and the conditional midpoint is centered. This needs a priced rule computing $a$ with adequate precision.
* More generally sum the **actual** conditional increments on each law separately. If $`d_m=\mathbb E_\nu m-\mathbb E_\mu m`$, the payment in (8) is $`Md_m`$. In particular, using predicted count laws $w$, an upper bound on $`d_m`$ is the sum over both laws and all steps of the expected parent length times the total variation between predicted and actual conditional count law. This follows from $`0\le c_k\le 1`$. Drift with the favorable sign can be kept. A coarser sufficient condition is equality of the two **unconditional** midpoint means, even with conditional bias.

The first failed inference in replacing these checks by single-coordinate agreement occurs already with two bits. Put equal mass on $`00,11`$ in one law and on $`10,01`$ in the other. Every bit agrees in law. Widths $`(1/2,1/2,0)`$ have centers $`(1/4,3/4,1)`$ with means $`5/8,3/4`$. Such a step could charge $`M/8`$. Uniform widths would avoid this particular error. In multiple steps even equality of the separate unconditional **count** laws does not ensure equality of the path lengths multiplying their increments. This diagnostic is about the coding rule, without a claim of small positive advantage for the two-bit example.

## Implication at growing scales

Take $`M=P`$. From (8), $`D\ge vt`$ and $`P=16v`$ give

```math
 D\ge \frac1{17}\left(
 \mathbb E_\mu[b_* F_0]-\mathbb E_\nu[b_* F_1]-P d_m\right) .\qquad (12)
```

The analogous assertion holds for (9). For example suppose the test is sound throughout each negative band on the laws, and there is a set of positive mass $`\rho`$ with $`F_0=1`$ and

```math
 I=-\log_2\pi
   =\sum_{\text{steps}}-\log_2 w_K
   \ \le\ \log_2(P/(2h)).\qquad (13)
```

Use infinity for zero length. If $`P d_m\le h\rho/2`$, then $`D\ge h\rho/34`$. In the centered case $`D\ge h\rho/17`$. For negative coverage interchange the roles by (9). These conditions can depend on both laws, including the order of the batches, the choice to target one side, and the terminal. They concern the actual distributions, and need not give sound tests off those distributions. A uniform application to every pair of laws, or just every putative violation, would imply [the mean inequality (1)](counts.md#experiment) with width $`\lfloor h\rho/34\rfloor`$. On a specific pair the bound already rules it out as a violation at that width.

With $`h=\Theta(\ell)`$, the allowance (13) is $`\ell-L-O(1)`$ **bits about counts**. A mass of order $`1/\sqrt{\ell}`$ would reach the upper midpoint, constant mass the endpoint, and even order $`L/\ell`$ would save $`\log_2 L-O(1)`$ NOTs. One can also take $`h=\Theta(\sqrt\ell)`$ with constant mass and allowance $`\ell-L/2-O(1)`$. For calibrated predictions the expected sum in (13) is the sum of conditional count entropies under the sign in question. So an upper bound of $`(1-\rho)\log_2(P/(2h))`$ on this expectation suffices for mass $`\rho`$ by Markov when all terminals succeed. Conditional count entropies can be zero through arbitrarily many stages within the gate budget regardless of how many different choices the identity vectors encode.

There is also a direct estimate without summing entropies. If the possible count at step $i$ lies in a predictable set of at most $`a_i`$ values, the predicted distribution uniform on this set has path length at least $`1/\prod_i a_i`$, **subject to checking the midpoint charge**. With actual conditional probabilities instead, the probability of reaching a positive-probability leaf with $`\pi\lt\eta/\prod_i a_i`$ is at most $`\eta`$, for either law. Indeed the expectation of $`1/\pi`$ grows by the conditional support size at each step. The observation records used for later conditional probabilities need not be recoverable from earlier counts alone.

For example consider $`s=\lfloor\ell/3\rfloor`$ successive batches with a distinguished predictable count of probability $`1-1/\ell'`$ and up to $P$ other possible counts sharing the rest, $`\ell'=\lceil\ell\rceil`$. Use the common conditional law, assuming the arithmetic is implemented as above. The probability that every count is the predicted one is $`(1-1/\ell')^s=\Omega(1)`$, and its path length is the same constant order. All the identities inside even these high probability batches can vary, and the next collection and its likely count can depend on them. Enumeration of all potential count sequences would charge up to $`(P+1)^s`$. Equation (12) accounts for the rare histories without ignoring them. A second example with $s$ two-count stages allows both counts at every stage with arbitrary shared conditional probabilities, including highly biased ones. The preceding inverse-length estimate applies with $`\prod_i a_i=2^s`$.

**Precise limitation.** Signing every raw input at once, using its actual common count law if available, does not always meet (13). For nearly uniform counts at $`\Theta(P)`$ consecutive levels each bonus in (12) is just $`O(1)`$. Even using a different fixed reallocation of lengths, the mean of $`M\pi/2`$ for a uniform count on that many levels is $`O(1)`$. This concerns that strategy in the centered case, and says nothing against choosing different observations or using drift in the favorable direction. A useful test must stop signing before the remaining subproblem becomes this expensive, or obtain broad agreement with a less dispersed count. The [two arrays](universal.md) show why merely asking for exact feasibility on the whole remaining cube after the previous exterior decoding is too stringent.
