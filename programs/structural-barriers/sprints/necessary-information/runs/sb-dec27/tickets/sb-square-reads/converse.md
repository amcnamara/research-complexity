# The cost of a common answer and of one reference per square

Let $`0\lt\eta\le1/20`$, $`L=\log_3(1/\eta)`$, $`B=\lceil1/\eta\rceil`$ and $`m=nB^2`$. An arbitrary binary word fills $n$ disjoint open square grids of side $B$. All horizontal and vertical neighbor parities and just the upper left bit of each grid are readable. Each unit read has independent accuracy $3/4$. The observer can repeat, adapt and use free work and coins before disclosure of the question. The reader receives public coins, a single fixed report of at most $`q=\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and one late index. Error is at most $1/3$ for every word and index fixed before coins and noise.

Let $T$ be the maximum reads over paths. Write $N$ for the number of singleton reads and $M$ for the number of edge reads. For a uniform input the following two bounds hold simultaneously, with absolute constants.

```math
T\ \ge\ \mathbb E(M+N)\ \ge\ m(L-O(1))+\tfrac12\mathbb E N,\qquad
\mathbb E N\ \ge\ n(2L-O(1)). \qquad (1)
```

The first follows from specializing the [reviewed pair argument](https://github.com/amcnamara/research-complexity/blob/6e69ab489b01c6b5da2140875fac32b3af37e198/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-reads/review.md#what-one-transcript-can-certify) to the checkerboard. The second prices the global ambiguity of edge data even after compression. Both bounds allow arbitrary interleaving across grids. Logarithms in entropy and divergence are natural unless marked.

## Two colors suffice

Sample all random tapes other than measurement noise independently of the uniform word $X$. Couple the reader tapes for all possible indices with correct marginals. Include these tapes, the public and observer coins and the terminal transcript in $Z$. For fixed tapes there are at most $`2^q`$ possible reader answer words $Y$, each obtained from a single report. The induced deterministic strategies can be taken finite in number, since there are only finitely many paths and outputs under a finite read cap.

Write $`F=X\oplus Y`$, $`d=|F|`$ and $`K_z=\ln\mathbb E[2^{-d}\mid Z=z]+(\ln2)\mathbb E[d\mid Z=z]`$. At fixed tapes bound $`2^{-d}`$ by summing the corresponding quantity over the possible answer words. Each fixed word contributes $`(3/4)^m`$ in expectation under uniform input. Jensen and $`\mathbb E d\le m/3`$ give

```math
0\le\mathbb E K_Z\le q\ln2+m\ln(3/4)+(m/3)\ln2\le m\eta\ln2 . \qquad (2)
```

Let $`V_i`$ sum the correctness signs, $+1$ or $-1$, of the replies incident to site $i$. Choose one checkerboard color $S$ over all grids. Given a leaf and the truths off $S$, the posterior on $S$ factors. The chosen queries, stopping and report are determined by the tapes and the replies. Every measurement likelihood involves at most one remaining unknown bit and the prior is uniform. Flipping just bit $i$ changes the likelihood of the observed path by a factor $`3^{V_i}`$ in favor of the actual truth. Thus for $`i\in S`$ the conditional probability $`p_i`$ of a wrong answer satisfies

```math
p_i(1-p_i)=r_i/(1+r_i)^2\ge r_i/4,\qquad r_i=3^{-|V_i|}.
```

The absolute score is determined given the leaf and the outside truths. By concavity, taking the average conditional logarithm after revealing the outside truths gives a lower bound on $`K_z`$. The loss on the outside cancels, leaving the conditional sum of $`\ln(1-p_i/2)+p_i\ln 2`$. Each summand is at least $`p_i(1-p_i)/8`$, since subtracting that quadratic leaves a concave function vanishing at zero and one. Hence

```math
32 K_z\ge\mathbb E\left[\sum_{i\in S}3^{-|V_i|}\ \middle|\ Z=z\right].
```

Apply the bound **separately** to each color and add. The total budget is twice (2), allowing adjacent answers to be dependent. For a uniform independent site $I$ this yields

```math
\mathbb E\,3^{-|V_I|}\le64\eta\ln2,\qquad
\mathbb E|V_I|\ge L-\log_3(64\ln2).
```

Conditioning on the leaf and all other bits gives $`\mathbb E[|V_i|-V_i\mid Z,X_{-i}]=2|V_i|/(1+3^{|V_i|})\le1`$. Every reached read has conditional mean sign $1/2$ given the word, tapes and past. Sum with zeros after stopping up to the cap. Pair replies contribute twice and singletons once. Therefore $`\mathbb E(M+N/2)=m\mathbb E V_I\ge m(L-1-\log_3(64\ln2))`$, proving the first part of (1).

## What even perfect edge data cannot tell

A full grid flip leaves every edge invariant. To quantify how well the report must distinguish this change, first bound the probability of getting half a grid wrong. Let $W$ denote the tapes and $C$ the common report. Then $`H(F)\ge H(F\mid W,C)=H(X\mid W,C)\ge(m-q)\ln2`$. Against independent Bernoulli errors of parameter $1/3$, cross entropy is at most $`m H_2(1/3)\ln2`$ by the expected loss. It follows that

```math
D(P_F\Vert{\rm Bernoulli}(1/3)^{\otimes m})\le m\eta\ln2 .
```

Sample a uniform independent grid. Write $P$ for the law of its $`b=B^2`$ errors and $`\mu={\rm Bernoulli}(1/3)^{\otimes b}`$. Subadditivity of entropy across grids and convexity under mixing give $`D(P\Vert\mu)\le b\eta\ln2`$. For the event $A$ of at least $b/2$ errors, Hoeffding gives $`\mu(A)\le e^{-b/18}`$. Data processing to the indicator of $A$ therefore gives

```math
P(A)\,b/18-\ln2\le b\eta\ln2,\qquad P(A)\le18(\eta+1/b)\ln2\le14\eta. \qquad (3)
```

In the joint experiment including the word, grid choice, tapes and transcript, complement that grid of the word while keeping everything else fixed. Call the original and transformed laws $`\mathcal P`$ and $`\mathcal Q`$. This involution complements the selected errors because the reader sees the same report and tapes. Thus $`\mathcal Q(A)\ge1-14\eta`$. The uniform prior cancels. At each fixed path only singleton likelihoods on the selected grid change. Evaluating the transformed likelihood ratio on the transformed outcome gives the original signed score on those reads times $`\ln3`$. Averaging over the grid and fresh noise gives

```math
\frac{\ln3}{2n}\mathbb E N
=D(\mathcal Q\Vert\mathcal P)
\ge (1-14\eta)\ln(1/(14\eta))-\ln2
\ge \ln(1/\eta)-O(1).
\qquad (4)
```

This proves the second part of (1). The argument charges the **average across grids** on a uniform word and hence lower bounds every worst-path cap on total singletons. It does not require any particular realization to visit every grid. The [construction](construction.md) attains this singleton cost simultaneously with the leading total cost.

## If the index is known in advance

The worst early question has optimal cap $`4B\log_3 B+O(B)`$, provided a report bit fits. The geometry of the lower bound differs from the late case.

Use the opposite corner in a fixed grid. Index rows and columns from zero. Test only words constant on each diagonal $`i+j=k`$ of this grid, with all other grids zero. Take the first bit and the successive differences of the diagonal values to be $`s=2B-1`$ independent fair bits. Each legal read inside the grid is one of these bits with fresh noise, since every grid edge joins consecutive diagonals. The requested answer is their XOR. Distinct choices of the edge across a diagonal cut provide only repeats in this experiment.

For completeness, apply the [early parity argument](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/construction.md#when-the-observer-knows-the-index-first). Give the reader the transcript and tapes. The posterior on these $s$ bits factors at every leaf. Write $`V_j`$ for their signed scores and $`v_j=|V_j|`$. The absolute bias of the requested sign is

```math
A=\prod_{j=1}^s\frac{1-3^{-v_j}}{1+3^{-v_j}}.
```

Success at least $2/3$ requires $`\mathbb E A\ge1/3`$, hence $`\Pr(A\ge1/6)\ge1/5`$. On that event $`\sum_j3^{-v_j}\le\ln6`$ by $`1-u\le e^{-u}`$. Jensen gives $`\sum_j v_j\ge s\log_3(s/\ln6)`$. The expected correction $`\sum_j(v_j-V_j)`$ is at most $s$ by posterior odds, so the correction exceeds $20s$ with probability at most $1/20$. For $R$ reads of these bits out of a cap $t$, the centered sum $`\sum_j V_j-R/2`$ has second moment at most $t$ by fresh signs and predictable inclusion. It exceeds $`\sqrt{20t}`$ with probability at most $1/20$. All three good events intersect, so

```math
t/2+\sqrt{20t}+20s\ge s\log_3(s/\ln6).
```

For $`t\le4s\log_3 s`$ the square root is $O(s)$, and otherwise the desired lower bound already holds.

For any earlier question, take the anchor and a shortest path to the site, at most $s$ votes. Use the [stopped votes](construction.md#stopped-votes) with margin $`u=\lceil\log_3(12s)\rceil`$. The combined error is at most $1/12$. Independent durations have total mean at most $2su$ and variance $`O(su^2)`$. Stop at $`2su+s`$ reads, giving timeout probability $`O(u^2/s)`$, small enough for large $B$. Send one answer bit or a fixed default. This proves the matching upper bound.
