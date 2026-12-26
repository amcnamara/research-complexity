# Attaining the depth-three scale with clipped answers

Use the [native HC model](restart.md#model) at every sufficiently large order, with $`N=\binom V2`$, $`\ell=\log_2 N`$ and $`q=\lfloor\ell\rfloor`$. Suppose that for some integer $`1\le D\le\ell^c`$ with $c$ fixed, every interval of $D$ input weights has an exact positive answer at one fixed polynomial degree. The answer may depend on the interval. We construct a single finite law, of polynomial worst-case cost, whose signed advantage at **every** middle-third input is at least

```math
\Omega(D\ell^{5/2}/N). \qquad (12)
```

The output for any reached transcript is one clipped answer, possibly constant. The branch table below extends this response to all inputs at that fixed transcript. Thus [the upper bound (8)](transfer.md#shifted-comparison-for-clipped-answers) matches the order. For $`D=1`$ the separate premise of ordinary polynomial size for HC suffices.

## Depth-three tests

Use the [adjustable positive test](../sim-limit-adaptive/depth.md#an-adjustable-positive-test) at `dc9018452b80c90e65647525126fa18dd97fe2f2` with these parameters

```math
k=q,\qquad a=\lfloor\log_2(k^2)\rfloor,\qquad K=2^a-1,\qquad r=q-a .
```

Eventually $`K=\Theta(k^2)`$ and $`r=\Theta(k)`$. Use $k$ slots per bottom OR. Combine $`s=k2^k`$ such gates by AND, and take the OR of $m$ independent such blocks. On independent slots with probability $z$ of one, put

```math
u=(1-z)^k,\qquad B(z)=(1-u)^s,\qquad
m=\lfloor 1/B(1/2)\rfloor,\qquad P(z)=1-(1-B(z))^m.
```

Uniformly for $`|z-1/2|\le C/k^2`$ with any fixed $C$, we have $`u=2^{-k}\exp(O(1/k))`$, so $`su=k+O(1)`$ and $`su^2=o(1)`$. Consequently $`B(z)=\exp(-k+O(1))`$, $`m=\exp(k+o(1))`$ and $`m B(z)=\Theta(1)`$. Both $`P(z)`$ and $`1-P(z)`$ stay bounded away from zero. The slope there satisfies

```math
P'(z)=m B(z)(1-B(z))^{m-1}
       \frac{s k u}{(1-z)(1-u)}=\Theta(k^2). \qquad (13)
```

Within an ordered family, for each slot independently sample a uniform input position with replacement and a uniform integer in $`[1,2(K+1)]`$. For index $`1\le j\le K`$ and sampled integer $`u_0`$, use one for $`u_0\le K+1-j`$, the sampled bit for $`K+1-j\lt u_0\le2(K+1)-j`$, and zero thereafter. Use the same choices at all indices. In each draw the resulting positive tests $`G_j`$ decrease weakly with $j$ on every word. For **each fixed word** of weight $W$, the slot values at one index are independent as functions of the slot samples, even though the positions can repeat. Thus

```math
p_j(W)=\Pr(G_j=1)=P(z_j(W)),\qquad
z_j(W)=\tfrac12(1+W/N-j/(K+1)).
```

## One search and fresh counts

In the first family let $T$ count true tests. Spend $a$ NOTs finding this bucket by [the complemented prefix comparisons (17)](../sim-limit-adaptive/depth.md#one-ordered-family-in-a-single-draw). To specify the actual circuit, let $i$ answers to the search represent $z$ in binary, $`H=2^i-1`$ and $`h=2^{a-i-1}`$ for $`i\lt a`$. The complemented answers represent $`H-z`$. Use the next NOT on

```math
\bigvee_{b=0}^{H}\left([H-z\ge H-b]\land G_{(2b+1)h}\right).
```

By nesting, the OR equals $`G_{(2z+1)h}`$ for each frozen prefix. It tests the midpoint of $`2zh\le T\lt2(z+1)h`$, giving the next bit. Once $T$ is known, take $r$ fresh independent families. Spend one NOT per family on its test at $`j=\min(T+1,K)`$, implemented by

```math
\bigvee_{b=0}^{K}\left([K-T\ge K-b]\land G^{\rm fresh}_{\min(b+1,K)}\right).
```

Again the least qualifying index determines the OR. Thus each frozen guard, even for an unreachable prefix, has a depth-three positive description. The later guards ignore all earlier fresh answers.

For the analysis fix an arbitrary input with $`W/N\in[1/3,2/3]`$ and take $j$ nearest on the grid $`j/(K+1)`$. Eventually $`1\lt j\lt K`$. Throughout the interval from $`z_j(W)`$ to $`z_{j-1}(W)`$ and throughout the synthetic shifts $`z_j(W\pm D)`$ and the points between them, the hypothesis of (13) holds for a fixed $C$. Integrating across spacing $`1/(2(K+1))`$ and across the two steps of length $`D/(2N)`$ gives

```math
\begin{aligned}
\Pr(T=j-1)&=p_{j-1}(W)-p_j(W)=\Omega(1),\\[0pt]
p_j(W+D)-p_j(W),\quad p_j(W)-p_j(W-D)&=\Theta(D k^2/N).
\end{aligned}\qquad (14)
```

The nearest index is used only in this estimate. The circuit makes no external observation of the input density.

## Conditional comparison

Apply the [fresh-count calculation](../sim-limit-advantage/groups.md#compare-at-the-selected-index) at `28671e5f1665534ec0cc6654c357d9a27845a4c8` with [two choices of clip](../sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover) at `cfe522e7296fa4286cb5f4fd6b0f24b4654a279d`. Conditional on the fixed input and bucket $`T=t`$, put $`j=\min(t+1,K)`$. The count $X$ of true fresh answers has distribution $`\mathrm{Bin}(r,p_j(W))`$.

Independently draw $r$ uniform quantiles. For each $j$ store as marks the first integer weights at which $`p_j`$ reaches the respective quantiles, or $`N+1`$ when never reached. Each $`p_j`$ is nondecreasing. A common denominator of all the finitely many rational probabilities allows uniform quantiles on its positive grid through one. No real parameters are needed. All marks for all buckets are drawn before seeing the word. At weight $W$ the number of marks at most $W$ at the selected $j$ is an independent copy of $X$ in this conditioning.

Accept a strict synthetic win, breaking ties fairly. The mean is $`1/2`$ by symmetry in each bucket. With the real count and tie mode fixed, acceptance is a cut $`[W\ge L_0]`$ where $`L_0`$ is the mark of rank $X$ in inclusive mode or $`X+1`$ in strict mode. Use ranks zero and $`r+1`$ at sentinel weights zero and $`N+1`$.

Use a second fair coin to return the clipped HC answer on $`[L_0-D,L_0-1]`$ or $`[L_0,L_0+D-1]`$. A clip returns zero below its interval and one above. Intersect with valid weights and use a containing full band with positive threshold masks, or a constant for an empty intersection. On yes words only the first choice can improve on the cut, and on no words only the second can improve. Thus the signed advantage $`2\Pr(\text{correct})-1`$ in that bucket is respectively

```math
\Pr(W\lt L_0\le W+D),\qquad
\Pr(W-D\lt L_0\le W).
```

Each quantity is nonnegative in every bucket. These are increases in the fair-tie comparator mean when **only the synthetic weight** moves from $W$ to $`W+D`$ or from $`W-D`$ to $W$. The real count and the selected index stay fixed through the step.

Use the bucket $`j-1`$ in (14), and let $`\delta`$ be the corresponding one-slot probability increment. For a specified changing synthetic slot, the two counts on the other $`r-1`$ slots agree at $W$ with probability at least $`1/(6\sqrt r)`$ by [the collision bound (5)](../sim-limit-advantage/groups.md#exact-price-of-ties-and-coincident-switches). The change itself is independent of these other slots. Excluding every additional change costs at most $`(r-1)\delta`$ in their probability. On the remaining equality event the comparator gains half a vote regardless of the corresponding real bit. These events are disjoint across the specified slots. Thus the gain is at least

```math
\frac{r\delta}{2}\left(\frac1{6\sqrt r}-(r-1)\delta\right)
=\Omega(D k^2\sqrt r/N),
```

since $`r^{3/2}\delta=o(1)`$ uniformly. The first line of (14) proves (12).

## Size and scope of the supply hypothesis

Each test has $`m s k=N^{1+\log_2 e+o(1)}`$ slots and costs $`O(m s k)`$ binary gates. The $`r+1`$ families cost $`O((r+1)K m s k)`$ even with no sharing across indices. Prefix comparisons are positive weighted counts with total weight at most $K$, implementable with $`O(K^2)`$ binary gates per comparison by repeated wires and prefix tables. There are $`O(q(K+1))`$ terms across the guard selectors. Exact bucket and count selectors use the two polarities available at each NOT input and output, testing for exactly $b$ fresh answers via at least $b$ true answers and at least $`r-b`$ complements. There are at most $`(K+1)(r+1)`$ branches, each requiring one band circuit and threshold masks. Weight thresholds take $`O(N^2)`$ gates for the full table. The selectors implement the branch table on the reached transcript. To read the table itself, fix each guard answer and its complement in those selectors. Merely fixing the NOT outputs while varying the guard inputs off the reached branch need not simplify these selectors. All actual negations are included in $`a+r=q`$. Even separate auxiliary descriptions at every prefix cost at most $`O(2^q m s k)`$, polynomial because $`2^q\le N`$.

For $`D=1`$ assume one ordinary HC circuit at each order of size at most $`N^A`$ for fixed $A$. At known weight $l$, implement a complemented bit by the positive threshold of $l$ ones outside its position. Computing both polarities of each gate by De Morgan duality now gives a positive answer at that layer, using $`O(N^A+N^3)`$ gates including all omitted-position counts. Clipping is positive by the lower and upper thresholds. This proves the claim at the bounded normalized scale under ordinary size. For larger $D$ the construction uses the additional supply of common answers on bands.

## Integer checks

[depth.py](depth.py) uses exact integer bounds with denominator $`2^{400}`$, outward rounding at each multiplication, and certifies the integer $m$ by equality of reciprocal floors. At $`k=120`$ the initial precision of 320 bits left that floor undecided. It lower bounds both comparator increases by summing lower bounds on the two binomial masses in each winning or tied pair, then subtracting $`1/2`$. It multiplies by a lower bound on the nearest bucket probability, ignoring all other buckets. Comparing the squared result with $`(10^{-6}D k^{5/2}/N)^2`$ passed in 55,636 direction cases for **all** central weights at orders 24 through 64 and $`D=1,3`$. Another 240 cases at eight larger native orders through $`k=120`$ include both sides of grid rounding and widths $`1,k,k^2`$. This is a finite control. The uniform asymptotics, law and implementation are hand arguments.
