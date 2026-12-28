# Coupling the observations in the order they arrive

The hidden matching changes the joint law appreciably. At two ladders it is the known matching. At every even size the flip count is even, while independent flips of probability $p$ give odd count with probability $`(1-(1-2p)^n)/2`$. Already at $`n=4`$ and $`p=1/4`$ this is $`15/32`$. The total variation distance stays bounded away from zero at each fixed positive crossover. Even knowing every other flip would determine the last one.

Here we bound a different quantity, the expected number of ladders on which **either** the first record **or** the later disclosed flip must differ. Crucially the two first records can be coupled before seeing any true flip. All logarithms in this argument are natural.

## The cost of hiding the matching in relative entropy

Let $`n=2N`$ and take $`0\lt p\lt1`$. Write $P$ for the law of the flip vector $F$ after summing over the uniform perfect matching, and $Q$ for the product of $n$ Bernoulli laws of parameter $p$. The number $K$ of flipped pairs is binomial with parameters $`N,p`$. Conditional on $`K=k`$, $F$ is uniform on the words of weight $`2k`$ by permutation invariance. The product law is also uniform at each weight. With $`b_j(h;p)=\binom jh p^h(1-p)^{j-h}`$, this gives

```math
d=D(P\Vert Q)=\mathbb E\ln\frac{b_N(K;p)}{b_{2N}(2K;p)}
\le 1+\frac98-\ln 2\lt\frac32. \qquad (1)
```

Here is a finite proof of the bound. Set $`u=k/N`$. The log ratio at $k$ is $`N D(\mathrm{Bern}(u)\Vert\mathrm{Bern}(p))`$ plus the log ratio evaluated at parameter $u$ instead of $p$. The expectation of the first term is at most one by $`\ln t\le t-1`$, which bounds binary divergence by $`(u-p)^2/(p(1-p))`$, and by the binomial variance. Endpoints follow by continuity.

For integers $`j\ge0`$ put

```math
c_j=\sum_{i=1}^j\ln(i-1/2)-\int_0^j\ln t\,dt,\qquad
\ln\frac{b_N(k;u)}{b_{2N}(2k;u)}=c_k+c_{N-k}-c_N . \qquad (2)
```

The identity follows by splitting even and odd factors of the factorials, with $`0^0=1`$. Concavity of the logarithm on each unit interval gives $`c_{j+1}-c_j\ge0`$ by the midpoint rule. The first increment is $`1-\ln 2`$. For $`j\ge1`$ the integral is at least the trapezoidal area, so the increment is at most $`\tfrac12\ln(1+1/(4j(j+1)))\le1/(8j(j+1))`$. Summation gives $`0\le c_j\le9/8-\ln2`$. Monotonicity cancels one of the two positive terms in (2) against $`c_N`$. This proves (1).

This is the divergence of the **unlabelled errors at selection**. Conditioning on the matching first would give $`N(-p\ln p-(1-p)\ln(1-p))`$ by subtracting the entropy of one bit per pair from the product cross entropy. That quantity is linear in $n$.

## A coupling with the right conditional marginals

Fix a public tape, including a first list. For this argument let each ladder carry an independent fair word. Write $`A_i`$ for all first paid replies on ladder $i$ in their given order and its hint. Conditional on $F$, these records have a common channel in both experiments that factors over ladders. Its factors may vary with the ladder. Extend the notation $`P,Q`$ to the joint laws of $`(A,F)`$. In particular under $Q$ the pairs $`(A_i,F_i)`$ are independent. With subscripts denoting marginals or conditional laws, the chain rule gives

```math
D(P_A\Vert Q_A)
+\mathbb E_{a\sim P_A}D(P_{F\mid a}\Vert Q_{F\mid a})=d. \qquad (3)
```

The channel cancels because it is identical on both sides. Only the direction $`P\Vert Q`$ is needed, even to simulate in reverse.

Use superscripts $`P,Q`$ for coupled draws. Order the coordinates by **all first records, then all flips**.

1. At step $i$ couple the next record under $`P(A_i\mid A_{\lt i}=a_{\lt i})`$ and $`Q(A_i)`$ with minimum disagreement. On finite alphabets this pairs the pointwise minimum masses and draws the disjoint remainders. It has disagreement probability equal to total variation. Write $`a,b`$ for the complete first vectors on the two sides.
2. At fixed $`a,b`$ couple the flips in order. Use $`P(F_i\mid A=a,F_{\lt i}=f_{\lt i})`$ on the first side and $`Q(F_i\mid A_i=b_i)`$ on the second, again minimizing disagreement at the step.

Each step uses the correct one-sided marginal given both pasts. Thus **given both first records**, the conditional flip marginals are exactly $`P_{F\mid a}`$ and $`Q_{F\mid b}`$. This is the property needed to sample either first vector from the other and wait for the actual flips. It would be lost in general by coupling flips first and then simulating their observations.

Charge a ladder once if its first records differ, otherwise once if its flips differ. On a matched first record $`a_i=b_i`$ the second comparison law is $`Q(F_i\mid A_i=a_i)`$. On a mismatch no further charge is needed. Bound the expected second charges by dropping this agreement indicator **after** writing the comparison with $`a_i`$. If $U$ is the number charged, the product structure on the $Q$ side and the chain rule give

```math
\begin{aligned}
\mathbb E U
&\le
\sum_i\mathbb E_P\,\mathrm{TV}(P_{A_i\mid A_{\lt i}},Q_{A_i})
+\sum_i\mathbb E_P\,\mathrm{TV}(P_{F_i\mid A,F_{\lt i}},Q_{F_i\mid A_i})\\[0pt]
&\le \sqrt{2n\cdot d/2}=\sqrt{nd}.
\end{aligned}
\qquad (4)
```

Indeed squared total variation is at most half the corresponding divergence by Pinsker. The sum of expected divergences is (3), so Cauchy–Schwarz yields (4). This is the sequential product transportation argument applied twice. It places no restriction on how many other records a selector can use. No independence given the selected action is assumed.

In particular the argument tolerates any exchangeable flip law with the same local channel and sublinear divergence to the product reference, provided the actual flips can be recovered after commitment. The coupling step itself only needs the divergence hypothesis, not exchangeability. Applying it to a protocol also requires a way to deal with the remaining private data and unknown words.
